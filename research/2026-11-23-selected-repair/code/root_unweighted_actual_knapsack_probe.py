"""Same-prior scalar raw knapsack after adverse paired-receiver selection.

This is a finite quadrature diagnostic of KHG/PHR/SPS. Each source's
receiving cap field is fixed FIRST using the adverse-row scalar probe.
Then its full RAW coefficient, including passive base, is optimized
under one common scalar curvature constraint for that source. The
Gaussian prior is not evolved and no native-history claim is made.
Small-core and far-tail estimates remain floating-point asymptotics.
They are kept in the constant background and the full J estimate,
whereas the controlled annulus contains only the logarithmic grid.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gammaln

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('unweighted',HERE/'root_unweighted_gaussian_current_probe.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)


def knapsack(raw, curvature, weights, upper, capacity):
    """Exact fractional knapsack for this finite grid, with either sign d."""
    r=np.where(raw>0,upper,0.)
    used=float(np.dot(weights,r*curvature))
    deficit=used-capacity
    dual=0.
    if deficit>0:
        eligible=((curvature>0)&(raw>0))|((curvature<0)&(raw<=0))
        indices=np.flatnonzero(eligible)
        ratios=np.abs(raw[indices]/curvature[indices])
        order=indices[np.argsort(ratios)]
        for j in order:
            available=upper*weights[j]*abs(curvature[j])
            take=min(deficit,available)
            if available>0:
                change=take/(weights[j]*abs(curvature[j]))
                r[j]+=change if curvature[j]<0 else -change
            deficit-=take
            dual=abs(raw[j]/curvature[j])
            if deficit<=1e-12*max(1.,abs(capacity)):
                break
        if deficit>1e-9*max(1.,abs(capacity)):
            raise ValueError('infeasible finite-grid capacity')
    value=float(np.dot(weights,r*raw))
    used=float(np.dot(weights,r*curvature))
    dualvalue=dual*capacity+upper*np.dot(weights,np.maximum(raw-dual*curvature,0.))
    return dict(value=value,used=used,slack=capacity-used,dual=float(dual),
                duality_error=float(abs(value-dualvalue))),r


def source_grid(model, source, delta, adverse_upper, mark_order):
    nodes,weights=leggauss(mark_order)
    spread=max(1.,np.ptp(model.x));w0=2e-4/spread
    w1=3e3*max(1.,model.k/spread);l0,l1=np.log(w0),np.log(w1)
    lw=(l0+l1)/2+(l1-l0)*nodes/2;w=np.exp(lw)
    a=model.base_one(model.x[source],source)
    bb=model.colored_one(model.x[source],source);b0=float(np.exp(bb[0]));price=model.k*b0
    core=model.rho**2*(a[2]+b0*bb[2]-model.k/(model.k-1)*b0*bb[1]**2)
    means=model.x[source]+np.array([1.,-1.])[:,None]*model.rho*w
    ar,br=model.test_many(means,source)
    far=model.x[source]+np.array([1.,-1.])[:,None]*model.rho*w1*1000
    at,bt=model.test_many(far,source)
    candidates=[];tail_candidates=[]
    for q in sorted(set([1.,adverse_upper])):
        v,d,s=model.paired(ar[...,0],br[...,0],a[0],b0,1/model.u[source],delta/q)
        vt,dt,st=model.paired(at[...,0],bt[...,0],a[0],b0,1/model.u[source],delta/q)
        # v=raw-price*drift+(delta/q)*price*abs(drift).
        raw=v+price*d-(delta/q)*price*np.abs(d)
        rawt=vt+price*dt-(delta/q)*price*np.abs(dt)
        candidates.append((q*v,raw,-d,q))
        tail_candidates.append((float(q*vt[0]),float(rawt[0]),float(-dt[0]),q))
    chosen=np.argmin(np.array([v[0] for v in candidates]),axis=0)
    raw=np.array([v[1] for v in candidates])[chosen,np.arange(len(w))]
    curv=np.array([v[2] for v in candidates])[chosen,np.arange(len(w))]
    adverse_q=np.array([v[3] for v in candidates])[chosen]
    tail=min(tail_candidates,key=lambda z:z[0])
    return dict(raw=raw,curvature=curv,adverse_q=adverse_q,price=price,
                core=core,tail_raw=tail[1],tail_curvature=tail[2],
                lw=lw,weights=(l1-l0)*weights/2,w0=w0,w1=w1)


def run(model,sigmas,delta=.1,kappa_h=.025,reference_excess=3.,extra=0.,mark_order=480):
    grids=[source_grid(model,j,delta,1+reference_excess,mark_order) for j in range(len(model.x))]
    rows=[];N,fisher=model.entropy()
    for sigma in sigmas:
        cs=np.exp(gammaln(1+sigma))*np.sin(np.pi*sigma/2)/np.pi
        total=0.;adverse_total=0.;parts=[]
        upper=reference_excess+2*kappa_h+extra
        for j,g in enumerate(grids):
            weights=cs*g['weights']*np.exp(-sigma*g['lw'])
            tail_weight=cs*g['w1']**(-sigma)/sigma
            core=cs*g['core']*g['w0']**(2-sigma)/(2-sigma)
            raw=g['raw'];d=g['curvature'];pi=g['price']
            J=float(np.dot(weights,abs(d))+tail_weight*abs(g['tail_curvature']))
            nminus=float(np.dot(weights,np.maximum(-d,0.)))
            capacity=-reference_excess*nminus+2*kappa_h*J
            opt,r=knapsack(raw,d,weights,upper,capacity)
            background=(core+np.dot(weights,raw+pi*d)
                        +tail_weight*(g['tail_raw']+pi*g['tail_curvature']))
            source_reserve=delta*pi*J
            selected=float(background+source_reserve+pi*capacity+opt['value'])
            adverse=float(core+np.dot(weights,g['adverse_q']*(raw+pi*d))
                        +tail_weight*(g['tail_raw']+pi*g['tail_curvature'])+source_reserve)
            selected_up=float(np.dot(weights,np.where(d>=0,r*(raw+pi*d),0.)))
            selected_down=float(np.dot(weights,np.where(d<0,r*(raw+pi*d),0.)))
            exact_slack=pi*opt['slack']
            alternate=float(background+source_reserve+selected_up+selected_down+exact_slack)
            total+=selected;adverse_total+=adverse
            parts.append(dict(source=j,price=pi,J_full_estimate=J,negative_capacity=nminus,
                source_level=capacity,optimizer=opt,background_completed=float(background),
                source_curvature_reserve=float(source_reserve),material_capacity_price=float(pi*capacity),
                selected_up_excess=selected_up,selected_down_excess=selected_down,
                material_slack=float(exact_slack),complete_selected=selected,
                current_identity_error=abs(selected-alternate),adverse_row_current=adverse))
        rows.append(dict(p=model.p,c=model.c,k=model.k,sigma=sigma,
            centers=list(model.x),heights=list(model.u),masses=list(model.mu),colors=list(map(int,model.colors)),
            delta=delta,kappa_headroom=kappa_h,reference_excess=reference_excess,selected_excess_upper=upper,
            N_over_Uc=N,fisher_over_Uc_kappa_squared=fisher,
            complete_selected_over_Uc_kappa_sigma=total,adverse_row_over_Uc_kappa_sigma=adverse_total,
            selected_negative_over_pN=max(0.,-total)/(model.p*N),
            selected_over_power_fisher=total/max(model.p**(sigma/2)*fisher,1e-300),sources=parts))
    return rows


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True,type=Path)
    ap.add_argument('--order',type=int,default=48);ap.add_argument('--marks',type=int,default=480)
    ap.add_argument('--extra',type=float,default=0.)
    args=ap.parse_args();rows=[]
    for p in [.02,.002,.0002,.00002]:
        model=mod.Model(p,[-1.,0.,1.],[.25,.5,.25],[.999]*3,[0,1,0],order=args.order)
        new=run(model,[.6,1.,1.4,1.8],extra=args.extra,mark_order=args.marks)
        rows+=new
        print(json.dumps({'p':p,'rows':len(rows),'selected_negative_over_pN':{r['sigma']:r['selected_negative_over_pN'] for r in new}}),flush=True)
    source=(HERE/'root_unweighted_gaussian_current_probe.py').read_bytes()
    sha=hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest()
    result=dict(status='floating_point_same_prior_knapsack_diagnostic_not_history_or_proof',model_source_git_blob=sha,
        quadrature=dict(split_gauss_legendre=args.order,logarithmic_marks=args.marks,gaussian_radius=12.),rows=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
