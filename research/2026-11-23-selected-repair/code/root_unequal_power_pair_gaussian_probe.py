"""Unequal-height/mass and variable-row stress test of GPD37; numerical only.

Imports the frozen equal-sheet scalar dual implementation. All output is a
floating-point instantaneous diagnostic, with no native history or rigorous
quadrature bound. The adverse row can choose either declared box endpoint
at each even mark; this is a stronger test than the actual maximizing law.
"""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.special import expit, gammaln

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('equal_probe',HERE/'root_power_pair_gaussian_probe.py')
eq=importlib.util.module_from_spec(spec);spec.loader.exec_module(eq)


def weighted_power(x,p,ratio):
    z0,z1=expit(-x),expit(x)
    f0=np.exp(-p*np.logaddexp(0.,x))
    f1=ratio*np.exp(-p*np.logaddexp(0.,-x))
    f=f0+f1
    fp=p*(z0*f1-z1*f0)
    fpp=p*((p*z0*z0-z0*z1)*f1+(p*z1*z1-z0*z1)*f0)
    return f,fp,fpp


def tests(means,a,p,ratio,quad):
    _,lb,_,_,bp,bpp=eq.tests(means,a,p,quad)
    hx,hw=quad[:2]
    x=np.asarray(means)[...,None]+np.sqrt(a)*hx
    f,fp,fpp=weighted_power(x,p,ratio)
    return (1-p)*np.sum(f*hw,axis=-1),lb,(1-p)*np.sum(fp*hw,axis=-1),(1-p)*np.sum(fpp*hw,axis=-1),bp,bpp


def entropy(a,p,masses,heights,quad,r=2.,c=4.):
    a=np.asarray(a);hx,hw=quad[:2]
    uc=sum(masses[i]*heights[i]**c for i in (0,1))
    ell=np.log(masses[1]*heights[1]**r/(masses[0]*heights[0]**r))
    nn=np.zeros_like(a);dn=np.zeros_like(a)
    for i in (0,1):
        ratio=(heights[1-i]/heights[i])**(c-r)
        mean=(1 if i==0 else -1)*ell-a/2
        xx=mean[...,None]+np.sqrt(a[...,None])*hx
        f,fp,fpp=weighted_power(xx,p,ratio)
        wt=masses[i]*heights[i]**c/uc
        nn+=wt*np.sum(f*hw,axis=-1)
        dn+=wt*.5*np.sum((fpp-fp)*hw,axis=-1)
    return nn,dn,uc


def case(p,ad,masses,heights,b,m,sigmas,quad,delta=.1,rho=.8):
    r,c=2.,4.;k=r+(c-r)/p;a=ad/p if ad else 1.
    nn,np0,uc=entropy(a,p,masses,heights,quad)
    ell=np.log(masses[1]*heights[1]**r/(masses[0]*heights[0]**r))
    scale=rho*np.sqrt(a);w0=2e-3/max(1.,scale);w1=2e3*max(1.,k/max(scale,1e-12))
    gx,gw=quad[-2:];l0,l1=np.log(w0),np.log(w1)
    lw=(l0+l1)/2+(l1-l0)*gx/2;w=np.exp(lw)
    total_phi=np.zeros_like(w);total_core=0.;total_tail=0.;fractions=[]
    for i in (0,1):
        ratio=(heights[1-i]/heights[i])**(c-r);cap=1/heights[i]
        mu=(1 if i==0 else -1)*ell-a/2
        a0,lb0,ap0,app0,bp0,bpp0=tests(np.array(mu),a,p,ratio,quad);b0=float(np.exp(lb0))
        core=scale**2*(app0+bpp0-(r*ap0+k*bp0)**2/(r*(r-1)*a0+k*(k-1)*b0+m*c*(c-1)))
        means=mu+np.array([1.,-1.])[:,None]*scale*w[None,:]
        ar,lbr,*_=tests(means,a,p,ratio,quad)
        mt=mu+np.array([1.,-1.])[:,None]*scale*(w1*1e3)
        at,bt,*_=tests(mt,a,p,ratio,quad)
        allphi=[];alltail=[]
        for q in sorted(set([1.,b])):
            phi,central,_=eq.paired_min(ar,lbr,a0,b0,p,delta/q,cap,m)
            tail=float(eq.paired_min(at,bt,a0,b0,p,delta/q,cap,m)[0][0])
            allphi.append(q*phi);alltail.append(q*tail);fractions.append(float(np.mean(central)))
        wt=masses[i]*heights[i]**c/uc
        total_phi+=wt*np.min(allphi,axis=0)
        total_tail+=wt*min(alltail)
        total_core+=wt*min(core,b*core)
    v0,v1=1e-6,1e7;lv=(np.log(v0)+np.log(v1))/2+(np.log(v1)-np.log(v0))*gx/2;v=np.exp(lv)
    av=a*(1-rho*rho+rho*rho/(1+v))
    nv,_,_=entropy(av,p,masses,heights,quad)
    ninf,_,_=entropy(a*(1-rho*rho),p,masses,heights,quad)
    rows=[]
    for sigma in sigmas:
        beta=sigma/2
        phys=float(total_core*w0**(2-sigma)/(2-sigma)+(l1-l0)/2*np.dot(gw,total_phi*np.exp(-sigma*lw))+total_tail*w1**(-sigma)/sigma)
        coeff=np.sqrt(np.pi)*np.exp(-beta*np.log(2)-gammaln(beta+.5))
        copy=float(coeff*((-a*rho*rho*np0)*v0**(1-beta)/(1-beta)+(np.log(v1)-np.log(v0))/2*np.dot(gw,(nv-nn)*np.exp(-beta*lv))+(ninf-nn)*v1**(-beta)/beta))
        intensity=.02*(1-2**(sigma-2))
        rows.append(dict(p=p,k=k,a=a,scaled_a=ad,masses=list(masses),heights=list(heights),row_upper=b,delta=delta,M=m,sigma=sigma,rho=rho,
                         baseline_mass=uc,N_over_Uc=float(nn),Z_over_Uc=float(nn-1),physical_min_over_Uc_kappa_sigma=phys,literal_copy_over_Uc_kappa_sigma=copy,
                         copy_intensity=intensity,adverse_over_pN=max(0.,intensity*copy-phys)/(p*float(nn)),central_fractions=fractions,
                         w_core=w0,w_tail=w1,core_coefficient=float(total_core),tail_pair_limit=float(total_tail)))
    return rows


def main():
    pa=argparse.ArgumentParser();pa.add_argument('--output',type=Path,required=True);pa.add_argument('--refine',action='store_true');args=pa.parse_args()
    quad=eq.quadratures(240 if args.refine else 160,96 if args.refine else 64,600 if args.refine else 360)
    rows=[];n=0
    for p in [.1,.01,.001]:
        for ad in [0.,1.]:
            for masses,heights in [((.5,.5),(.999,.5)),((.5,.5),(.75,.25)),((1-p,p),(.999,.5))]:
                for b in [1.,4.]:
                    for m in [0.,math.sqrt(2+2/p)]:
                        rows+=case(p,ad,masses,heights,b,m,[1.,1.8],quad)
                        n+=1
                        if n%4==0:print(json.dumps({'completed_parameter_cases':n,'rows':len(rows)}),flush=True)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps({'status':'floating_point_diagnostic_not_proof','quadrature':{'hermite':len(quad[0]),'truncated_normal':len(quad[2]),'log_mark':len(quad[4])},'rows':rows},indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'rows':len(rows),'max_adverse_over_pN':max(x['adverse_over_pN'] for x in rows)}),flush=True)


if __name__=='__main__':main()
