#!/usr/bin/env python3
"""Floating continuous source-peak probe for the explicit C1 candidates.

The full absolute Cauchy integral is evaluated from roots of its finite
cosine polynomial and exact-form antiderivatives, in FLOATING arithmetic.
This locates witnesses and certifier refinement hints; it is neither a
continuum upper bound nor a rigorous lower certificate. The independent
outward-interval certifier must validate any claimed exact bound.
"""
from __future__ import annotations
import argparse
from pathlib import Path
from types import SimpleNamespace
import hashlib
import json
import time
import numpy as np
from scipy.optimize import minimize
import piecewise_c1_full_band_inverse_search as search


class Profile:
    def __init__(self,path):
        self.raw=path.read_bytes();self.saved=json.loads(self.raw)
        self.args=SimpleNamespace(**self.saved['parameters'])
        self.space=search.Space(self.args)
        self.knot_count=self.args.pieces;self.radius=self.args.radius
        self.modes=np.array(self.saved['basis'],dtype=int)
        assert [tuple(row) for row in self.modes.tolist()]==self.space.modes
        u=np.array(self.saved['node_values']);v=np.array(self.saved['node_slopes'])
        k=self.knot_count
        self.controls=np.stack([u[:-1],u[:-1]+v[:-1]/(3*k),
                                u[1:]-v[1:]/(3*k),u[1:]],axis=1)
        fields=np.empty((2*(k+1),len(self.modes)))
        fields[::2]=u;fields[1::2]=v/(3*k);self.coefficients=fields.ravel()
        self.n=self.modes[:,0];self.m=self.modes[:,1];self.am=np.abs(self.m)
        self.mv=int(self.am.max());self.k=2*np.pi*self.args.frequency
        self.c=(self.args.lower+self.args.upper)/2
        self.d=(self.args.upper-self.args.lower)/2
        self.polynomial_map=np.zeros((self.mv,self.mv+1))
        if self.mv:
            self.polynomial_map[0]=np.arange(self.mv+1)
            for l in range(1,self.mv):
                self.polynomial_map[l]=2*np.maximum(np.arange(self.mv+1)-l,0)

    def time_fields(self,t):
        j=min(int(t*self.knot_count),self.knot_count-1)
        q=t*self.knot_count-j;c=self.controls[j];k=self.knot_count
        val=(1-q)**3*c[0]+3*q*(1-q)**2*c[1]+3*q*q*(1-q)*c[2]+q**3*c[3]
        dt=3*k*((1-q)**2*(c[1]-c[0])+2*q*(1-q)*(c[2]-c[1])+q*q*(c[3]-c[2]))
        dtt=6*k*k*((1-q)*(c[2]-2*c[1]+c[0])+q*(c[3]-2*c[2]+c[1]))
        return val,dt,dtt

    @staticmethod
    def absolute_cosine_integral(p):
        if not len(p) or np.max(np.abs(p))<1e-25:
            return 0.,np.zeros_like(p),[]
        scaled=p/np.max(np.abs(p))
        roots=np.polynomial.chebyshev.chebroots(scaled)
        real=[float(z.real) for z in roots if abs(z.imag)<1e-7 and -1-1e-10<z.real<1+1e-10]
        points=sorted([0.,np.pi]+[float(np.arccos(np.clip(x,-1,1))) for x in real])
        cuts=[]
        for x in points:
            if not cuts or x-cuts[-1]>1e-10:cuts.append(x)
        moments=np.zeros(len(p));l=np.arange(1,len(p))
        for left,right in zip(cuts[:-1],cuts[1:]):
            mid=(left+right)/2
            sign=np.sign(np.polynomial.chebyshev.chebval(np.cos(mid),p))
            moments[0]+=sign*(right-left)
            if len(l):moments[1:]+=sign*(np.sin(l*right)-np.sin(l*left))/l
        return float(p@moments),moments,cuts

    def terms(self,point,details=False):
        t,phase,v=map(float,point);a,at,att=self.time_fields(t)
        angle=self.n*phase+np.pi*self.m*v/self.radius;cs=np.cos(angle);sn=np.sin(angle)
        kv=np.pi*self.m/self.radius
        values=a*cs
        cv=np.zeros((4,self.mv+1))
        raw=[values,at*cs,-a*self.n*sn,-a*kv*sn]
        for m in range(self.mv+1):
            ix=self.am==m
            for j in range(4):cv[j,m]=raw[j][ix].sum()
        p=self.polynomial_map@cv[0]
        integral,moments,cuts=self.absolute_cosine_integral(p)
        absolute=integral/self.radius
        dabs=np.array([moments@(self.polynomial_map@cv[j])/self.radius for j in range(1,4)])
        ft=float((at*cs).sum());fphase=float((-a*self.n*sn).sum())
        l0=-np.pi/self.radius*float(np.arange(self.mv+1)@cv[0])
        defect=ft+v*self.k*fphase-self.c*l0
        derivative=np.array([
            float((att*cs-v*self.k*at*self.n*sn).sum()),
            float((-at*self.n*sn-v*self.k*a*self.n**2*cs).sum()),
            float((-at*kv*sn-self.k*a*self.n*sn-v*self.k*a*self.n*kv*cs).sum())
        ])
        derivative+=self.c*np.pi/self.radius*(cv[1:]@np.arange(self.mv+1))
        signed=abs(defect)-self.d*absolute
        gradient=np.sign(defect)*derivative-self.d*dabs
        if details:
            return {'signed_source':signed,'source':max(signed,0.),'B':defect,
                    'A':absolute,'L0':l0,'gradient':gradient.tolist(),
                    'cosine_polynomial':p.tolist(),'root_partition':cuts}
        return signed,gradient


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('profile',type=Path);ap.add_argument('output',type=Path)
    ap.add_argument('--samples',type=int,default=30000);ap.add_argument('--starts',type=int,default=48)
    ap.add_argument('--seed',type=int,default=811)
    args=ap.parse_args();started=time.monotonic();p=Profile(args.profile)
    rng=np.random.default_rng(args.seed)
    points=rng.random((args.samples,3));points[:,1]*=2*np.pi;points[:,2]=2*points[:,2]-1
    # Include real velocity faces and exact C1 time knots in the diagnostic.
    faces=points[:max(1,args.samples//5)].copy();faces[:,2]=rng.choice([-1.,1.],len(faces))
    knots=points[:max(1,args.samples//5)].copy();knots[:,0]=rng.integers(0,p.knot_count+1,len(knots))/p.knot_count
    points=np.vstack([points,faces,knots])
    symbols,checks=search.band_symbols(p.mv,max(256,32*p.mv),p.radius)
    approximate,_=search.evaluate(p.space,p.coefficients,points,symbols)
    ranked=np.argsort(approximate)[::-1];starts=[]
    for j in ranked:
        point=points[j]
        if not starts or all(np.linalg.norm((point-x)*np.array([p.knot_count,1.,2.]))>.1 for x in starts):
            starts.append(point)
        if len(starts)>=args.starts:break
    witnesses=[];best=None;gradient_checks=[]
    for j,initial in enumerate(starts):
        piece=min(int(initial[0]*p.knot_count),p.knot_count-1)
        bounds=[(piece/p.knot_count,(piece+1)/p.knot_count),(0.,2*np.pi),(-1.,1.)]
        def objective(point):
            value,gradient=p.terms(point);return -value,-gradient
        result=minimize(objective,initial,jac=True,bounds=bounds,method='L-BFGS-B',
                        options={'maxiter':160,'ftol':1e-12,'gtol':1e-8,'maxls':30})
        candidates=[initial,np.array(result.x)]
        for point in candidates:
            terms=p.terms(point,details=True)
            witness={'point_t_phase_v':point.tolist(),**terms}
            witnesses.append(witness)
            if best is None or witness['signed_source']>best['signed_source']:best=witness
        if j<6:
            test=initial.copy();test[0]=(piece+.37)/p.knot_count
            value,g=p.terms(test);numerical=[]
            for k in range(3):
                step=1e-6 if k else 1e-7
                plus=test.copy();minus=test.copy();plus[k]+=step;minus[k]-=step
                numerical.append((p.terms(plus)[0]-p.terms(minus)[0])/(2*step))
            gradient_checks.append({'point':test.tolist(),'analytic':g.tolist(),'finite_difference':numerical,
                                    'maximum_absolute_error':float(np.max(np.abs(g-numerical)))})
        if j%8==0:print(json.dumps({'start':j,'best_full_source_float':best['source'],'elapsed_seconds':time.monotonic()-started}),flush=True)
    nodes,weights=np.polynomial.legendre.leggauss(1024);angles=(nodes+1)*np.pi/2
    q=np.polynomial.chebyshev.chebval(np.cos(angles),best['cosine_polynomial'])
    gauss=float(weights@np.abs(q))*np.pi/(2*p.radius)
    witnesses.sort(key=lambda w:w['signed_source'],reverse=True)
    output={'status':'FLOATING_CONTINUOUS_PEAK_DIAGNOSTIC_NOT_A_CERTIFICATE',
            'profile':str(args.profile),'profile_sha256':hashlib.sha256(p.raw).hexdigest(),
            'probe_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'seed':args.seed,'random_and_face_points':len(points),'starts':len(starts),
            'full_A_method':'Chebyshev roots and signed exact-form cosine antiderivatives in floating arithmetic',
            'best':best,'best_physical_point':[best['point_t_phase_v'][0],best['point_t_phase_v'][1]/p.k,best['point_t_phase_v'][2]],
            'independent_1024_point_gauss_A':gauss,'root_minus_gauss_A':best['A']-gauss,
            'gradient_checks':gradient_checks,'leading_witnesses':witnesses[:12],
            'band_symbol_checks':checks,'elapsed_seconds':time.monotonic()-started,
            'scope':'No rigorous upper/lower source bound; exact interval point verification is required'}
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'best':best['source'],'point':output['best_physical_point'],'elapsed_seconds':output['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
