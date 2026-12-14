"""Maximum paired receiving mean at zero full raw value, with actual caps.

This is a stronger same-prior raw-level diagnostic than assigning a
separate level to each receiver. It uses boundary-layer resolved Gaussian
quadrature, retains both clipping signs and solves the same raw knapsack.
It is a static finite-grid test, not a native history or a proof.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import logsumexp

HERE=Path(__file__).resolve().parent
def module(name,filename):
    spec=importlib.util.spec_from_file_location(name,HERE/filename)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
mod=module('resolved','root_unweighted_gaussian_current_resolved.py')
level=module('level','root_unweighted_level_receiver_probe.py')


def paired_level(ar,logbr,target,k,cap):
    budget=2*target-np.sum(ar,axis=0)
    s=np.zeros_like(logbr);raw=np.sum(ar,axis=0)-2*target
    logcap=np.log(cap)
    for j,D in enumerate(budget):
        if D<=0:continue
        logD=np.log(D);lb=logbr[:,j];logmax=logsumexp(lb+k*logcap)
        if logD>=logmax:
            s[:,j]=cap;raw[j]=np.exp(logmax)-D;continue
        lz=-lb/(k-1);lt=(logD-logsumexp(lz))/k;ls=lt+lz
        which=np.argmax(ls)
        if ls[which]>logcap:
            other=1-which;spent=np.exp(lb[which]+k*logcap)
            remaining=max(D-spent,np.finfo(float).tiny)
            ls[which]=logcap;ls[other]=(np.log(remaining)-lb[other])/k
        s[:,j]=np.exp(ls);raw[j]=0.
    return raw,2-np.sum(s,axis=0),s


def source_grid(model,source,delta,adverse_upper,mark_order):
    nodes,weights=leggauss(mark_order)
    spread=max(1.,np.ptp(model.x));w0=2e-4/spread
    w1=3e3*max(1.,model.k/spread);l0,l1=np.log(w0),np.log(w1)
    lw=(l0+l1)/2+(l1-l0)*nodes/2;w=np.exp(lw)
    a=model.base_one(model.x[source],source)
    bb=model.colored_one(model.x[source],source);b0=float(np.exp(bb[0]));price=model.k*b0
    means=model.x[source]+np.array([1.,-1.])[:,None]*model.rho*w
    ar,br=model.test_many(means,source)
    far=model.x[source]+np.array([1.,-1.])[:,None]*model.rho*w1*1000
    at,bt=model.test_many(far,source)
    raw,d,s=paired_level(ar[...,0],br[...,0],a[0]+b0,model.k,1/model.u[source])
    rt,dt,st=paired_level(at[...,0],bt[...,0],a[0]+b0,model.k,1/model.u[source])
    dcore=model.rho**2*(a[2]+b0*bb[2]-model.k/(model.k-1)*b0*bb[1]**2)/price
    return dict(raw=raw,curvature=d,adverse_q=np.ones_like(w),price=price,
                core=0.,tail_raw=float(rt[0]),tail_curvature=float(dt[0]),lw=lw,
                weights=(l1-l0)*weights/2,w0=w0,w1=w1,dcore=dcore,
                level_interior_fraction=float(np.mean(raw==0.)))

level.source_grid=source_grid

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--order',type=int,default=32);ap.add_argument('--marks',type=int,default=600)
    ap.add_argument('--rare',action='store_true');ap.add_argument('--extra',type=float,default=0.)
    args=ap.parse_args();rows=[];ids=[]
    for p in [.02,.0002,.00002]:
        for critical in [False,True]:
            D=1/np.sqrt(p) if critical else 1.
            masses=[.4995,.001,.4995] if args.rare else [.25,.5,.25]
            heights=[np.exp(-.001/4),np.exp(-1/4),np.exp(-.001/4)] if args.rare else [.999]*3
            model=mod.Model(p,[-D,0.,D],masses,heights,[0,1,0],order=args.order)
            n,fisher=model.entropy();bs=sum(np.exp(model.colored_one(model.x[j],j)[0]) for j in range(3))
            ids.append(dict(p=p,D=D,N=n,colored_sum=float(bs),relative_error=float(abs(bs-p*n)/(p*n))))
            new=level.run(model,[.6,1.,1.4,1.8],extra=args.extra,mark_order=args.marks)
            for r in new:r['receivers']='paired_full_Euler_level_maximum_mean_with_true_caps'
            rows+=new
            print(json.dumps({'p':p,'critical':critical,'rows':len(rows),'euler_error':ids[-1]['relative_error'],
                    'negative_over_pN':{r['sigma']:r['selected_negative_over_pN'] for r in new}}),flush=True)
    result=dict(status='floating_point_paired_level_same_prior_diagnostic_not_history_or_proof',
                quadrature=dict(boundary_layer_gaussian_order=args.order,marks=args.marks),identities=ids,rows=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':main()
