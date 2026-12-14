"""Log-stable exponential-rarity stress test; floating-point diagnostic only.

The two source masses have log ratio -L/p, including values below IEEE's
smallest positive float. All colored Euler coefficients are weighted by
their source mass BEFORE exponentiation. The exact paired capped dual and
literal changed-decision covariance copy are those in the frozen GPD code.
No native history or rigorous quadrature bound is asserted.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.special import expit, gammaln, log_ndtr, logsumexp, ndtri_exp

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('unequal_probe',HERE/'root_unequal_power_pair_gaussian_probe.py')
uq=importlib.util.module_from_spec(spec);spec.loader.exec_module(uq)
eq=uq.eq


def tests(means,a,p,ratio,logwt,quad,derivatives=False):
    hx,hw,qt,qw,_,_=quad
    means=np.asarray(means)
    x=means[...,None]+np.sqrt(a)*hx
    f,fp,fpp=uq.weighted_power(x,p,ratio)
    wt=np.exp(logwt)
    aa=wt*(1-p)*np.sum(f*hw,axis=-1)
    ap=wt*(1-p)*np.sum(fp*hw,axis=-1)
    app=wt*(1-p)*np.sum(fpp*hw,axis=-1)
    power=1-p; logs=[];logd1=[];logd2=[]
    for mean,tilt,reflected in [(means,np.zeros_like(means),False),
                                (-(means+power*a),power*means+power**2*a/2,True)]:
        lp=log_ndtr(-mean/np.sqrt(a))
        xx=mean[...,None]+np.sqrt(a)*ndtri_exp(lp[...,None]+np.log(qt))
        logg=power*np.logaddexp(0.,xx)
        logs.append(logwt+tilt+lp+logsumexp(logg+np.log(qw),axis=-1))
        if derivatives:
            zz=expit(-xx) if reflected else expit(xx)
            logd1.append(logwt+tilt+lp+logsumexp(logg+np.log(np.maximum(zz,1e-300))+np.log(qw),axis=-1))
            fac=zz*(1-zz)+power*zz*zz
            logd2.append(logwt+tilt+lp+logsumexp(logg+np.log(np.maximum(fac,1e-300))+np.log(qw),axis=-1))
    lb=np.log(p)+np.logaddexp(*logs)
    if not derivatives:return aa,lb
    bp=p*power*np.exp(np.logaddexp(*logd1))
    bpp=p*power*np.exp(np.logaddexp(*logd2))
    return aa,lb,ap,app,bp,bpp


def entropy(a,p,logmasses,heights,quad,r=2.,c=4.):
    a=np.asarray(a);hx,hw=quad[:2]
    loguc=logsumexp(logmasses+c*np.log(heights))
    ell=logmasses[1]-logmasses[0]+r*np.log(heights[1]/heights[0])
    nn=np.zeros_like(a);dn=np.zeros_like(a)
    for i in (0,1):
        ratio=(heights[1-i]/heights[i])**(c-r)
        mean=(1 if i==0 else -1)*ell-a/2
        xx=mean[...,None]+np.sqrt(a[...,None])*hx
        f,fp,fpp=uq.weighted_power(xx,p,ratio)
        wt=np.exp(logmasses[i]+c*np.log(heights[i])-loguc)
        nn+=wt*np.sum(f*hw,axis=-1)
        dn+=wt*.5*np.sum((fpp-fp)*hw,axis=-1)
    return nn,dn,loguc


def case(p,L,ad,heights,b,sigmas,quad,delta=.1,rho=.8,base_floor=0.):
    r,c=2.,4.;k=r+(c-r)/p;a=ad/p
    logmasses=np.array([0.,-L/p]);logmasses-=logsumexp(logmasses)
    heights=np.array(heights)
    nn,np0,loguc=entropy(a,p,logmasses,heights,quad)
    ell=logmasses[1]-logmasses[0]+r*np.log(heights[1]/heights[0])
    scale=rho*np.sqrt(a);w0=2e-3/max(1.,scale)
    w1=2e3*max(1.,k/scale,abs(ell)/scale)
    gx,gw=quad[-2:];l0,l1=np.log(w0),np.log(w1)
    lw=(l0+l1)/2+(l1-l0)*gx/2;w=np.exp(lw)
    total=np.zeros_like(w);core=0.;tail=0.;fractions=[];source_euler=[]
    for i in (0,1):
        ratio=(heights[1-i]/heights[i])**(c-r);cap=1/heights[i]
        mu=(1 if i==0 else -1)*ell-a/2
        lwti=logmasses[i]+c*np.log(heights[i])-loguc
        a0,lb0,ap0,app0,bp0,bpp0=tests(np.array(mu),a,p,ratio,lwti,quad,True)
        floor=base_floor*np.exp(lwti)/heights[i]**(c-r)
        a0+=floor
        b0=float(np.exp(lb0))
        denominator=r*(r-1)*a0+k*(k-1)*b0
        ci=scale**2*(app0+bpp0-(r*ap0+k*bp0)**2/denominator)
        ar,lbr=tests(mu+np.array([1.,-1.])[:,None]*scale*w[None,:],a,p,ratio,lwti,quad)
        at,bt=tests(mu+np.array([1.,-1.])[:,None]*scale*(w1*1e3),a,p,ratio,lwti,quad)
        ar+=floor;at+=floor
        phis=[];tails=[]
        for q in sorted(set([1.,b])):
            ph,central,_=eq.paired_min(ar,lbr,a0,b0,p,delta/q,cap,0.)
            phis.append(q*ph)
            tails.append(q*float(eq.paired_min(at,bt,a0,b0,p,delta/q,cap,0.)[0][0]))
            fractions.append(float(np.mean(central)))
        total+=np.min(phis,axis=0);tail+=min(tails);core+=min(ci,b*ci)
        source_euler.append(dict(base=float(a0),colored=b0,log_prior_mass=float(logmasses[i])))
    v0,v1=1e-6,1e7
    lv=(np.log(v0)+np.log(v1))/2+(np.log(v1)-np.log(v0))*gx/2;v=np.exp(lv)
    av=a*(1-rho*rho+rho*rho/(1+v))
    nv,_,_=entropy(av,p,logmasses,heights,quad)
    ninf,_,_=entropy(a*(1-rho*rho),p,logmasses,heights,quad)
    rows=[]
    for sigma in sigmas:
        beta=sigma/2
        phys=float(core*w0**(2-sigma)/(2-sigma)+(l1-l0)/2*np.dot(gw,total*np.exp(-sigma*lw))+tail*w1**(-sigma)/sigma)
        coeff=np.sqrt(np.pi)*np.exp(-beta*np.log(2)-gammaln(beta+.5))
        copy=float(coeff*((-a*rho*rho*np0)*v0**(1-beta)/(1-beta)+(np.log(v1)-np.log(v0))/2*np.dot(gw,(nv-nn)*np.exp(-beta*lv))+(ninf-nn)*v1**(-beta)/beta))
        intensity=.1*p**beta
        rows.append(dict(p=p,k=k,L=L,a=a,scaled_a=ad,heights=list(heights),row_upper=b,delta=delta,sigma=sigma,rho=rho,
            log_masses=list(logmasses),log_baseline_mass=float(loguc),N_over_Uc=float(nn),Z_over_Uc=float(nn-1),
            physical_min_over_Uc_kappa_sigma=phys,literal_copy_over_Uc_kappa_sigma=copy,
            copy_intensity=intensity,adverse_over_pN=max(0.,intensity*copy-phys)/(p*float(nn)),
            core_coefficient=float(core),tail_pair_limit=float(tail),central_fractions=fractions,
            base_floor=base_floor,source_euler=source_euler,w_core=w0,w_tail=w1))
    return rows


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--refine',action='store_true')
    parser.add_argument('--low-heights',action='store_true')
    parser.add_argument('--base-floor',type=float,default=0.);args=parser.parse_args()
    quad=eq.quadratures(240 if args.refine else 160,96 if args.refine else 64,600 if args.refine else 360)
    rows=[];count=0
    for p in [.02,.005,.001]:
        for L in [.5,2.,8.]:
            for ad in [1.,4.]:
                for heights in ([ (.999,.1),(.2,.2)] if args.low_heights else [(.999,.999),(.999,.5)]):
                    for b in [1.,4.]:
                        rows+=case(p,L,ad,heights,b,[1.,1.8],quad,base_floor=args.base_floor)
                        count+=1
                        if count%4==0:print(json.dumps({'completed_cases':count,'rows':len(rows)}),flush=True)
    out=dict(status='floating_point_diagnostic_not_proof',quadrature=dict(hermite=len(quad[0]),truncated_normal=len(quad[2]),log_mark=len(quad[4])),rows=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'rows':len(rows),'max_adverse_over_pN':max(x['adverse_over_pN'] for x in rows)}),flush=True)


if __name__=='__main__':main()
