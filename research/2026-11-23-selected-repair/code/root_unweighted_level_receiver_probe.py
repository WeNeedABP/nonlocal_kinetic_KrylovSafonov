"""Full-Euler level receiver with true cap, followed by the raw knapsack.

The off-prior receiving feature is chosen to keep its own sheet's FULL
backprojected test constant whenever its true cap permits. Both clipping
remainders are retained. This tests a potential low-dual obstruction to
the scalar selected-current estimate; it is not a native history.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('knapsack',HERE/'root_unweighted_actual_knapsack_probe.py')
knap=importlib.util.module_from_spec(spec);spec.loader.exec_module(knap)
mod=knap.mod


def level_receivers(ar,logbr,target,k,cap):
    need=target-ar
    with np.errstate(divide='ignore',invalid='ignore'):
        logneed=np.where(need>0,np.log(np.maximum(need,1e-300)),-np.inf)
    ls=np.minimum(np.log(cap),(logneed-logbr)/k)
    s=np.exp(ls)
    interior=(need>0)&(ls<np.log(cap))
    # Exact algebra on the level avoids subtracting enormous exponential logs.
    brs=np.where(interior,np.maximum(need,0.),
                 np.exp(np.minimum(700.,logbr+k*ls)))
    brs=np.where(need<=0,0.,brs)
    return np.sum(ar+brs-target,axis=0),2-np.sum(s,axis=0),s


def source_grid(model,source,delta,adverse_upper,mark_order):
    nodes,weights=leggauss(mark_order)
    spread=max(1.,np.ptp(model.x));w0=2e-4/spread
    w1=3e3*max(1.,model.k/spread);l0,l1=np.log(w0),np.log(w1)
    lw=(l0+l1)/2+(l1-l0)*nodes/2;w=np.exp(lw)
    a=model.base_one(model.x[source],source)
    bb=model.colored_one(model.x[source],source);b0=float(np.exp(bb[0]));price=model.k*b0
    target=a[0]+b0
    means=model.x[source]+np.array([1.,-1.])[:,None]*model.rho*w
    ar,br=model.test_many(means,source)
    far=model.x[source]+np.array([1.,-1.])[:,None]*model.rho*w1*1000
    at,bt=model.test_many(far,source)
    raw,d,s=level_receivers(ar[...,0],br[...,0],target,model.k,1/model.u[source])
    rawt,dt,st=level_receivers(at[...,0],bt[...,0],target,model.k,1/model.u[source])
    # At the sending point the level is interior because 0<u<1. Raw
    # curvature is identically zero locally. The height curvature is its
    # analytic second derivative, not the paired-current-minimum coefficient.
    logneed1=-a[1]/b0
    logneed2=-a[2]/b0-(a[1]/b0)**2
    logb1=bb[1];logb2=bb[2]-bb[1]**2
    logs1=(logneed1-logb1)/model.k
    logs2=(logneed2-logb2)/model.k
    dcore=-model.rho**2*(logs2+logs1**2)
    # The parent run includes a core with zero d; represent the nonzero
    # level-height core as a very small extra quadrature mark, with the
    # exact quadratic coefficient. Its weight is sigma dependent and is
    # inserted by the wrapper below rather than silently dropping J.
    return dict(raw=raw,curvature=d,adverse_q=np.ones_like(w),price=price,
                core=0.,tail_raw=float(rawt[0]),tail_curvature=float(dt[0]),
                lw=lw,weights=(l1-l0)*weights/2,w0=w0,w1=w1,dcore=dcore,
                level_interior_fraction=float(np.mean(abs(raw)<1e-13)))


def run(model,sigmas,extra,mark_order):
    # The core estimate is small at w0 but must be part of the source J
    # and source level. Run each sigma with its own aggregate core node.
    original=knap.source_grid
    grids=[source_grid(model,j,.1,4.,mark_order) for j in range(len(model.x))]
    allrows=[]
    for sigma in sigmas:
        def supplied(model,source,delta,adverse_upper,mark_order):
            g=grids[source].copy()
            wc=g['w0']/2
            # Choose node weight so dcore*w^2 integrates exactly on (0,w0).
            extra_weight=g['w0']**(2-sigma)/(2-sigma)/wc**(2-sigma)
            g['raw']=np.r_[g['raw'],0.]
            g['curvature']=np.r_[g['curvature'],g['dcore']*wc*wc]
            g['adverse_q']=np.r_[g['adverse_q'],1.]
            g['lw']=np.r_[g['lw'],np.log(wc)]
            g['weights']=np.r_[g['weights'],extra_weight]
            return g
        knap.source_grid=supplied
        rr=knap.run(model,[sigma],extra=extra,mark_order=mark_order)
        for r in rr:
            r['receivers']='full_Euler_level_with_true_cap_clipping'
            r['core_control_scope']='aggregate_quadratic_core_node_included_in_finite_knapsack'
            r['level_interior_fractions']=[g['level_interior_fraction'] for g in grids]
        allrows+=rr
    knap.source_grid=original
    return allrows


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--order',type=int,default=48);ap.add_argument('--marks',type=int,default=480)
    ap.add_argument('--extra',type=float,default=0.)
    args=ap.parse_args();rows=[]
    for p in [.02,.002,.0002,.00002]:
        for scaled in [False,True]:
            D=1/np.sqrt(p) if scaled else 1.
            model=mod.Model(p,[-D,0.,D],[.25,.5,.25],[.999]*3,[0,1,0],order=args.order)
            new=run(model,[.6,1.,1.4,1.8],extra=args.extra,mark_order=args.marks)
            rows+=new
            print(json.dumps({'p':p,'critical_separation':scaled,'rows':len(rows),
                              'selected_negative_over_pN':{r['sigma']:r['selected_negative_over_pN'] for r in new}}),flush=True)
    src=(HERE/'root_unweighted_gaussian_current_probe.py').read_bytes()
    sha=hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()
    out=dict(status='floating_point_static_same_prior_diagnostic_not_native_history_or_proof',
             model_source_git_blob=sha,quadrature=dict(split_gauss_legendre=args.order,marks=args.marks),rows=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
