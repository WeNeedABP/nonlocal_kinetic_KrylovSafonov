#!/usr/bin/env python3
"""Full 2x+2v monotone common-row screening experiment, sigma=1.

Independent paired receiving-cell controls; exact square-cell masses and
central second moment inherited from the frozen 1x+2v implementation.
This is a finite-grid attraction-basin probe, not a continuum certificate.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.linalg import expm
import challenge_two_velocity_screen as tv

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
assert tv.CODE_SHA256=="02ab69f53bb95401623b3a0e9d07f61b30fce9ea2bcb02dee8c0cd8ad1176315"

class Probe(tv.Probe):
    def __init__(self,nspace=16,nside=8,**kw):
        self.nspace=int(nspace)
        super().__init__(nx=nspace*nspace,nside=nside,**kw)
        self.dx=self.xperiod/nspace
        self.x=(np.arange(nspace)-nspace//2)*self.dx
        self.x1,self.x2=np.meshgrid(self.x,self.x,indexing="ij")
        self.x1=self.x1.ravel(); self.x2=self.x2.ravel()
        inner=min(1.25,self.radius*.625)
        z=np.clip((np.abs(self.v2)-inner)/(self.radius-inner),0.,1.)
        aa=np.zeros_like(z); bb=np.zeros_like(z)
        np.exp(-1/np.maximum(z,1.e-300),out=aa,where=z>0)
        np.exp(-1/np.maximum(1-z,1.e-300),out=bb,where=z<1)
        cutoff=np.divide(bb,aa+bb,out=np.zeros_like(z),where=aa+bb>0)
        self.speed2=self.v2*cutoff
        xi=2*np.pi*np.fft.fftfreq(nspace,d=self.dx)
        g1=np.abs(self.speed)[None,:]/self.dx*(np.exp(
            -1j*xi[:,None]*self.dx*np.sign(self.speed)[None,:])-1)
        g2=np.abs(self.speed2)[None,:]/self.dx*(np.exp(
            -1j*xi[:,None]*self.dx*np.sign(self.speed2)[None,:])-1)
        self.transport_generator=g1[:,None,:]+g2[None,:,:]
        self.transport_symbol=np.exp(.5*self.dt*self.transport_generator)
        self.separation=self.dx
        self.terminal=np.zeros((self.nx,self.nv))
        zero=(nside//2)*nside+nside//2
        xzero=(nspace//2)*nspace+nspace//2
        self.terminal[xzero+nspace,zero]=1
        self.terminal[xzero,zero]=-1

    def transport(self,f,adjoint=False):
        z=np.asarray(f).reshape(self.nspace,self.nspace,self.nv)
        symbol=self.transport_symbol.conj() if adjoint else self.transport_symbol
        ans=np.fft.ifft2(np.fft.fft2(z,axes=(0,1))*symbol,axes=(0,1))
        assert np.max(np.abs(ans.imag))<1.e-10
        return np.ascontiguousarray(ans.real.reshape(self.nx,self.nv))

    def metadata(self):
        ans=super().metadata()
        ans.update(nx_per_coordinate=self.nspace,total_spatial_cells=self.nx,
            spatial_dimensions_varied=2,dx=self.dx,separation=self.separation,
            velocity_drift="componentwise vi on |vi|<=1.25, smooth periodic taper outside",
            transport="exact semigroup of tensor sum of two positive upwind generators",
            code_sha256=CODE_SHA256,two_velocity_code_sha256=tv.CODE_SHA256)
        return ans

PATTERNS=("vertical","spatial_checker","crossed_forecast","phase_checker")

def pattern(p,name):
    x1=2*np.pi*p.x1[:,None]/p.xperiod; x2=2*np.pi*p.x2[:,None]/p.xperiod
    v1=2*np.pi*p.v1[None,:]/(2*p.radius); v2=2*np.pi*p.v2[None,:]/(2*p.radius)
    if name=="vertical": f=np.sin(x1+.17)+0*v1
    elif name=="spatial_checker": f=np.sin(2*x1+.17)*np.sin(2*x2+.37)+0*v1
    elif name=="crossed_forecast": f=np.sin(x1+v2+.31)*np.cos(x2-v1+.23)
    else: f=np.sin(x1+v1+.19)+.9*np.sin(3*x1+2*x2+v1-2*v2+.41)+.7*np.sin(2*x1-3*x2-2*v1+3*v2-.23)
    return (f>0).astype(float)

def seed(p,seedno):
    rng=np.random.default_rng(seedno)
    x1=2*np.pi*p.x1[None,None,:,None]/p.xperiod
    x2=2*np.pi*p.x2[None,None,:,None]/p.xperiod
    v1=2*np.pi*p.v1[None,None,None,:]/(2*p.radius)
    v2=2*np.pi*p.v2[None,None,None,:]/(2*p.radius)
    phase=rng.uniform(0,2*np.pi,size=(p.blocks,p.nb,1,1))
    return np.ascontiguousarray(1+(p.contrast-1)*(np.sin(2*x1+3*x2+v1+2*v2+phase)>0))

def geometry(p,rho,f0):
    rr=rho.reshape(p.nspace,p.nspace,p.nside,p.nside)
    free=float(np.maximum(rr,0).sum())
    primary=float(np.maximum(rr.sum(axis=(1,3)),0).sum())
    x1=float(np.maximum(rr.sum(axis=(1,2,3)),0).sum())
    no_v=float(np.maximum(rr.sum(axis=(2,3)),0).sum())
    ff=f0.reshape(rr.shape); primary_ff=(ff.mean(axis=(1,3))>.5)
    return dict(free_objective=free,best_x2_v2_independent_initial=primary,
        best_velocity_independent_initial=no_v,best_x1_only_initial=x1,
        transverse_pair_gain=free-primary,
        transverse_pair_dependence_fraction=float(np.mean(ff!=primary_ff[:,None,:,None])),
        full_velocity_gain=free-no_v)

def optimize(p,q,fixed,path,seconds,iterations):
    p.fixed_initial=fixed; start=time.monotonic(); history=[]; path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True); last_save=0.
    def save(final):
        doc=dict(metadata=p.metadata(),history=history,final=final,
            elapsed_seconds=time.monotonic()-start,geometry=geometry(p,rho0,f0),
            fixed_initial=fixed is not None,code_sha256=CODE_SHA256,
            q_sha256=hashlib.sha256(q.tobytes()).hexdigest(),
            control_min=float(q.min()),control_max=float(q.max()),
            maximum_principle=dict(minimum=float(fT.min()),maximum=float(fT.max())))
        path.write_text(json.dumps(doc,indent=2)+"\n")
        np.savez_compressed(path.with_suffix(".npz"),q=q,f0=f0,fT=fT,rho0=rho0,x=p.x,v=p.v)
    with path.with_suffix(".jsonl").open("w") as out:
        for it in range(iterations+1):
            value,grad,metrics,f0,fT,rho0=p.value_gradient(q)
            direction=np.where(grad>0,p.contrast,1.)-q
            gap=float(np.sum(grad*direction))
            item=dict(iteration=it,objective=value,frank_wolfe_gap=gap,
                elapsed_seconds=time.monotonic()-start,**metrics);history.append(item)
            if it%5==0: print(json.dumps(dict(file=path.name,**item)),flush=True)
            if time.monotonic()-last_save>90: save(False);last_save=time.monotonic()
            if it==iterations or gap<1.e-8 or time.monotonic()-start>seconds:
                item["stop_reason"]="iterations" if it==iterations else "small_gap" if gap<1.e-8 else "runtime_budget"
                out.write(json.dumps(item)+"\n");out.flush();break
            step=min(.5,2/(it+2));accepted=False
            for attempt in range(14):
                trial=q+step*direction;trial_value=p.objective(trial)
                if trial_value>=value+1.e-4*step*gap-1.e-13:
                    q=trial;accepted=True;break
                step*=.5
            item["accepted_step"]=step if accepted else 0.
            item["line_search_attempts"]=attempt+1
            out.write(json.dumps(item)+"\n");out.flush()
            if not accepted:item["stop_reason"]="line_search_failed";break
        save(True)
    return q,json.loads(path.read_text())

def verify(path):
    p=Probe(nspace=6,nside=8,contrast=3.,steps=8,blocks=2,horizon=.15,aliases=16)
    rng=np.random.default_rng(91287); q=p.control("random",91288)
    f=rng.uniform(size=(p.nx,p.nv));rho=rng.normal(size=f.shape)
    tf=p.transport(f);tr=p.transport(rho,True)
    terr=abs(float(np.sum(tf*rho)-np.sum(f*tr)))
    assert terr<1.e-10
    cone=p.transport(np.ones_like(f));positive=p.transport(np.abs(rho),True)
    mass_error=abs(float(positive.sum()-np.abs(rho).sum()))
    assert np.max(np.abs(cone-1))<1.e-12 and positive.min()>-1.e-12 and mass_error<1.e-10
    p.fixed_initial=pattern(p,"crossed_forecast")
    value,grad,metrics,*_=p.value_gradient(q)
    direction=rng.normal(size=q.shape);direction/=np.max(np.abs(direction))
    pred=float(np.sum(grad*direction));fd=[]
    for eps in (1.e-3,1.e-4,1.e-5):
        obs=(p.objective(q+eps*direction)-p.objective(q-eps*direction))/(2*eps)
        fd.append(dict(epsilon=eps,predicted=pred,observed=obs,error=abs(pred-obs)))
    assert min(t["error"] for t in fd)<1.e-8
    # Independent dense exponential of the same full two-spatial Fourier block.
    mat=np.zeros((p.nv,p.nv));ids=np.arange(p.nv)
    for j,w in enumerate(p.pair_weight):
        np.add.at(mat,(ids,p.data["plus"][j]),w)
        np.add.at(mat,(ids,p.data["minus"][j]),w)
        mat[ids,ids]-=2*w
    mode=np.exp(2j*np.pi*(p.v1+p.v2)/(2*p.radius))
    xmode=np.exp(2j*np.pi*(p.x1+2*p.x2)/p.xperiod)
    initial=np.real(xmode[:,None]*mode[None,:])
    exact_v=expm(p.horizon*(mat+np.diag(p.transport_generator[1,2])))@mode
    exact=np.real(xmode[:,None]*exact_v[None,:]);ref=[]
    for steps in (8,16,32):
        pp=Probe(nspace=6,nside=8,contrast=3.,steps=steps,blocks=2,horizon=.15,aliases=16)
        actual,_=pp.forward(pp.control(),initial)
        ref.append(dict(steps=steps,collision_dt=pp.ds,max_error=float(np.max(np.abs(actual-exact)))))
    assert ref[-1]["max_error"]<ref[0]["max_error"]
    # x2-invariant f and rows reduce exactly to the independently implemented 1x+2v code.
    one=tv.Probe(nx=6,nside=8,contrast=3.,steps=8,blocks=2,horizon=.15,aliases=16)
    qone=one.control("random",91289); fone=rng.uniform(size=(one.nx,one.nv))
    qfull=np.repeat(qone[:,:, :,None,:],p.nspace,axis=3).reshape(q.shape)
    ffull=np.repeat(fone[:,None,:],p.nspace,axis=1).reshape(f.shape)
    a,_=p.forward(qfull,ffull); b,_=one.forward(qone,fone)
    invariant_error=float(np.max(np.abs(a.reshape(p.nspace,p.nspace,p.nv)-b[:,None,:])))
    assert invariant_error<1.e-11
    result=dict(metadata=p.metadata(),transport_adjoint_error=terr,
        transport_mass_error=mass_error,transport_positive_min=float(positive.min()),
        gradient_checks=fd,metrics=metrics,coupled_fourier_time_refinement=ref,
        x2_invariant_reduction_error=invariant_error,code_sha256=CODE_SHA256,
        inherited_velocity_verification="two_velocity/verification_v2.json",
        scope="same finite-grid operators only; no continuum certificate")
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result),flush=True)

def main(args):
    if args.verify:return verify(args.output)
    start=time.monotonic();batch=[]
    names=PATTERNS if args.pattern=="all" else (args.pattern,)
    for j,name in enumerate(names):
        p=Probe(nspace=args.nx,nside=args.nv,contrast=args.contrast,steps=args.steps,
            blocks=args.blocks,aliases=args.aliases)
        q=seed(p,args.seed+j); f0=pattern(p,name);p.fixed_initial=f0
        if p.objective(q)<0:f0=1-f0
        pre=Path(args.output); fixed=pre.with_name(pre.name+"_"+name+"_fixed.json")
        released=pre.with_name(pre.name+"_"+name+"_released.json")
        q,a=optimize(p,q,f0,fixed,args.phase_seconds,args.iterations)
        q,b=optimize(p,q,None,released,args.phase_seconds,args.iterations)
        batch.append(dict(pattern=name,fixed=str(fixed),released=str(released),
            fixed_value=a["history"][-1]["objective"],released_value=b["history"][-1]["objective"],
            released_geometry=b["geometry"]))
        pre.with_name(pre.name+"_batch.json").write_text(json.dumps(dict(runs=batch,
            arguments=vars(args),elapsed_seconds=time.monotonic()-start,
            code_sha256=CODE_SHA256,final=j==len(names)-1),indent=2)+"\n")

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--verify",action="store_true")
    ap.add_argument("--nx",type=int,default=16);ap.add_argument("--nv",type=int,default=8)
    ap.add_argument("--steps",type=int,default=128);ap.add_argument("--blocks",type=int,default=8)
    ap.add_argument("--contrast",type=float,default=10.);ap.add_argument("--aliases",type=int,default=32)
    ap.add_argument("--pattern",choices=("all",)+PATTERNS,default="all")
    ap.add_argument("--seed",type=int,default=91300);ap.add_argument("--phase-seconds",type=float,default=240)
    ap.add_argument("--iterations",type=int,default=120);ap.add_argument("--output",required=True)
    main(ap.parse_args())
