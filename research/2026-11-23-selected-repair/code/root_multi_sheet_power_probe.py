"""Actual finite Gaussian-prior paired-current diagnostics, not proofs.

All sources are on distinct spatial sheets at velocity zero. One scalar
Gaussian sufficient statistic has source centers x_j. Receiver velocity
shifts move its mean by rho*w. The same feature-weighted prior determines
all three Euler tests. A Gaussian-mixture importance quadrature captures
rare colored reciprocal-posterior tails before the exact capped dual.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.special import logsumexp, gammaln

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('equal_probe',HERE/'root_power_pair_gaussian_probe.py')
eq=importlib.util.module_from_spec(spec);spec.loader.exec_module(eq)


class Model:
    def __init__(self,p,centers,masses,heights,colors,quad,rho=.8):
        self.p=p;self.r=2.;self.c=4.;self.k=2+2/p
        self.x=np.asarray(centers);self.mu=np.asarray(masses);self.u=np.asarray(heights)
        self.colors=np.asarray(colors);self.quad=quad;self.rho=rho
        self.logbase=np.log(self.mu)+self.r*np.log(self.u)
        self.logcolor=np.log(self.mu)+self.k*np.log(self.u)
        self.uc=float(np.dot(self.mu,self.u**self.c))

    def arrays(self,y,centers=None):
        x=self.x if centers is None else np.asarray(centers)
        v=y[...,None]*x-.5*x*x
        lb=v+self.logbase
        lp=logsumexp(lb,axis=-1)
        wp=np.exp(lb-lp[...,None])
        mp=np.sum(wp*x,axis=-1);vp=np.sum(wp*(x-mp[...,None])**2,axis=-1)
        vals=[]
        for color in (0,1):
            mask=self.colors==color
            lc=v[...,mask]+self.logcolor[mask]
            la=logsumexp(lc,axis=-1)
            wa=np.exp(lc-la[...,None])
            ma=np.sum(wa*x[mask],axis=-1)
            va=np.sum(wa*(x[mask]-ma[...,None])**2,axis=-1)
            vals.append((la-lp,ma-mp,va-vp))
        return vals

    def base(self,means,source,derivatives=False):
        hx,hw=self.quad[:2];means=np.asarray(means)
        vals=self.arrays(means[...,None]+hx)
        aa=np.zeros_like(means);ap=np.zeros_like(means);app=np.zeros_like(means)
        for ell,d,d2 in vals:
            f=(1-self.p)*np.exp(self.p*ell)
            aa+=np.sum(f*hw,axis=-1)
            if derivatives:
                ap+=np.sum(f*self.p*d*hw,axis=-1)
                app+=np.sum(f*(self.p*d2+self.p**2*d*d)*hw,axis=-1)
        factor=self.mu[source]*self.u[source]**self.r/self.uc
        return factor*aa,factor*ap,factor*app

    def colored(self,means,source,derivatives=False):
        means=np.asarray(means);hx,hw=self.quad[:2]
        own=self.colors[source]
        # Every possible asymptotic log-ratio slope is represented.
        slopes=np.unique(((1-self.p)*(self.x[:,None]-self.x[self.colors==own][None,:])).ravel())
        ys=means[...,None,None]+slopes[:,None]+hx[None,:]
        ell,d,d2=self.arrays(ys)[own]
        z=ys-means[...,None,None]
        logg=logsumexp(-.5*(z[...,None]-slopes)**2,axis=-1)-np.log(len(slopes))
        logf=-(1-self.p)*ell-.5*z*z-logg
        logs=logf+np.log(hw)-np.log(len(slopes))
        logweight=np.log(self.mu[source])+self.k*np.log(self.u[source])+np.log(self.p)-np.log(self.uc)
        logb=logweight+logsumexp(logs,axis=(-2,-1))
        if not derivatives:return logb
        normalized=np.exp(logweight+logs)
        ld=-(1-self.p)*d;ld2=-(1-self.p)*d2
        bp=np.sum(normalized*ld,axis=(-2,-1))
        bpp=np.sum(normalized*(ld*ld+ld2),axis=(-2,-1))
        return logb,bp,bpp

    def entropy(self,variance):
        variance=np.asarray(variance);hx,hw=self.quad[:2]
        factor=1-self.rho**2+self.rho**2/(1+variance)
        scaled=self.x*np.sqrt(factor[...,None])
        out=np.zeros_like(variance);fisher=np.zeros_like(variance)
        # arrays uses a one-dimensional common centers vector, so flatten
        # the modest variance quadrature here instead of hidden broadcasting.
        for ind in np.ndindex(variance.shape):
            xx=scaled[ind]
            for j in range(len(self.x)):
                vals=self.arrays(xx[j]+hx,xx)
                wt=self.mu[j]*self.u[j]**self.r/self.uc
                for ell,d,_ in vals:
                    f=np.exp(self.p*ell)
                    out[ind]+=wt*np.dot(hw,f)
                    fisher[ind]+=wt*np.dot(hw,f*d*d)
        return out,.5*self.rho**2*self.p*(1-self.p)*fisher

    def run(self,b,sigmas,delta=.1,base_floor=0.):
        p=self.p;k=self.k;r=self.r;c=self.c;rho=self.rho
        gx,gw=self.quad[-2:]
        w0=1e-3/max(1.,np.ptp(self.x))
        w1=2e3*max(1.,k/max(1.,np.ptp(self.x)))
        l0,l1=np.log(w0),np.log(w1);lw=(l0+l1)/2+(l1-l0)*gx/2;w=np.exp(lw)
        phis=np.zeros_like(w);core=0.;tail=0.;stats=[]
        for j in range(len(self.x)):
            a0,ap,app=self.base(np.array(self.x[j]),j,True)
            floor=base_floor*self.mu[j]*self.u[j]**r/self.uc
            a0+=floor
            lb0,bp,bpp=self.colored(np.array(self.x[j]),j,True);b0=float(np.exp(lb0))
            cj=rho*rho*(app+bpp-(r*ap+k*bp)**2/(r*(r-1)*a0+k*(k-1)*b0))
            means=self.x[j]+np.array([1.,-1.])[:,None]*rho*w
            ar,_,_=self.base(means,j);ar+=floor;lbr=self.colored(means,j)
            means_tail=self.x[j]+np.array([1.,-1.])[:,None]*rho*w1*1000
            at,_,_=self.base(means_tail,j);at+=floor;bt=self.colored(means_tail,j)
            pp=[];tt=[];cc=[]
            for q in sorted(set([1.,b])):
                val,central,_=eq.paired_min(ar,lbr,a0,b0,p,delta/q,1/self.u[j],0.)
                pp.append(q*val);cc.append(float(np.mean(central)))
                tt.append(q*float(eq.paired_min(at,bt,a0,b0,p,delta/q,1/self.u[j],0.)[0][0]))
            phis+=np.min(pp,axis=0);core+=min(cj,b*cj);tail+=min(tt)
            stats.append(dict(base=float(a0),colored=b0,central=cc))
        v0,v1=1e-6,1e7
        lv=(np.log(v0)+np.log(v1))/2+(np.log(v1)-np.log(v0))*gx/2;v=np.exp(lv)
        nn,np0=self.entropy(np.array(0.));nv,_=self.entropy(v);ninf,_=self.entropy(np.array(1e30))
        out=[]
        for sigma in sigmas:
            beta=sigma/2
            physical=float(core*w0**(2-sigma)/(2-sigma)+(l1-l0)/2*np.dot(gw,phis*np.exp(-sigma*lw))+tail*w1**(-sigma)/sigma)
            cc=np.sqrt(np.pi)*np.exp(-beta*np.log(2)-gammaln(beta+.5))
            copy=float(cc*(np0*v0**(1-beta)/(1-beta)+(np.log(v1)-np.log(v0))/2*np.dot(gw,(nv-nn)*np.exp(-beta*lv))+(ninf-nn)*v1**(-beta)/beta))
            ci=.1*p**beta
            out.append(dict(p=p,k=k,centers=list(self.x),masses=list(self.mu),heights=list(self.u),colors=list(map(int,self.colors)),sigma=sigma,row_upper=b,delta=delta,rho=rho,
                N_over_Uc=float(nn),Z_over_Uc=float(nn-1),physical_min_over_Uc_kappa_sigma=physical,literal_copy_over_Uc_kappa_sigma=copy,
                chosen_copy_intensity=ci,adverse_over_pN=max(0.,ci*copy-physical)/(p*float(nn)),
                base_floor=base_floor,source_tests=stats,core=float(core),tail=float(tail),w_core=w0,w_tail=w1))
        return out


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--refine',action='store_true')
    parser.add_argument('--base-floor',type=float,default=0.);args=parser.parse_args()
    quad=eq.quadratures(200 if args.refine else 120,64,500 if args.refine else 280)
    rows=[];count=0
    for p in [.1,.02,.004]:
        for ad in [1.,1/p]:
            centers=np.sqrt(ad)*np.array([-1.,0.,1.])
            for heights in [[.999,.999,.999],[.999,.4,.999],[.999,.999,.1]]:
                model=Model(p,centers,[.25,.5,.25],heights,[0,1,0],quad)
                for b in [1.,4.]:
                    rows+=model.run(b,[1.,1.8],base_floor=args.base_floor);count+=1
                    print(json.dumps({'completed_cases':count,'rows':len(rows)}),flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(dict(status='floating_point_diagnostic_not_proof',quadrature=dict(hermite=len(quad[0]),log_mark=len(quad[4])),rows=rows),indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'max_adverse_over_pN':max(x['adverse_over_pN'] for x in rows)}),flush=True)


if __name__=='__main__':main()
