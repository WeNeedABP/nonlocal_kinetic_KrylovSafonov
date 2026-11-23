"""Independent scalar/LP checks and targeted quadrature refinement.

These floating-point checks address numerical implementation risks. They
are not mathematical certificates of the universal current inequality.
"""
import argparse
import importlib.util
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize

HERE=Path(__file__).resolve().parent
def module(name,file):
    spec=importlib.util.spec_from_file_location(name,HERE/file)
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
mod=module('unweighted','root_unweighted_gaussian_current_probe.py')
knap=module('knap','root_unweighted_actual_knapsack_probe.py')
level=module('level','root_unweighted_level_receiver_probe.py')


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--refine',action='store_true');args=ap.parse_args()
    dual=[]
    for p in [.02,.002]:
        D=1/np.sqrt(p)
        model=mod.Model(p,[-D,0.,D],[.25,.5,.25],[.999,.4,.999],[0,1,0],order=64)
        j=1;a=model.base_one(model.x[j],j);bb=model.colored_one(model.x[j],j)
        b0=float(np.exp(bb[0]));price=model.k*b0;cap=1/model.u[j]
        for w in [.03,.3,3.,30.]:
            ar,br=model.test_many(np.array([1.,-1.])[:,None]*model.rho*w,j)
            eta=.025
            val,drift,s=model.paired(ar[...,0],br[...,0],a[0],b0,cap,eta)
            def obj(x):
                with np.errstate(divide='ignore'):
                    cost=np.exp(np.minimum(700.,br[:,0,0]+model.k*np.log(x)))
                d=sum(x)-2
                return float(np.sum(ar[:,0,0]+cost)-2*(a[0]+b0)-price*d+eta*price*abs(d))
            sols=[minimize(obj,x,method='Nelder-Mead',bounds=[(0.,cap)]*2,
                           options=dict(maxiter=5000,xatol=1e-12,fatol=1e-13))
                  for x in [list(s[:,0]),[1.,1.],[.2,.8]]]
            best=min(sols,key=lambda z:z.fun)
            dual.append(dict(p=p,w=w,dual=float(val[0]),direct=float(best.fun),
                             absolute_error=abs(float(val[0])-float(best.fun)),success=bool(best.success)))
    rng=np.random.default_rng(2371123);lp=[]
    for case in range(16):
        raw=rng.normal(size=80);d=rng.normal(size=80);weights=np.exp(rng.uniform(-3,1,size=80))
        if case%2==0:raw[::3]=0.
        upper=3.05
        minimum=upper*np.dot(weights,np.minimum(d,0.))
        maximum=upper*np.dot(weights,np.maximum(d,0.))
        capacity=minimum+(maximum-minimum)*(.05+.9*rng.random())
        out,r=knap.knapsack(raw,d,weights,upper,capacity)
        direct=linprog(-weights*raw,A_ub=[weights*d],b_ub=[capacity],bounds=[(0,upper)]*len(raw),
                       method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        lp.append(dict(case=case,success=bool(direct.success),greedy=out['value'],linear_program=float(-direct.fun),
                       absolute_error=abs(out['value']+direct.fun),duality_error=out['duality_error']))
    refinements=[]
    if args.refine:
        for critical in [False,True]:
            p=.00002;D=1/np.sqrt(p) if critical else 1.
            model=mod.Model(p,[-D,0.,D],[.25,.5,.25],[.999]*3,[0,1,0],order=96)
            rows=level.run(model,[.6,1.,1.4,1.8],extra=0.,mark_order=960)
            refinements+=rows
            print(json.dumps({'refined_critical':critical,'rows':len(refinements)}),flush=True)
    result=dict(status='floating_point_independent_checks_and_refinement_not_proof',
                scalar_dual=dual,linear_program=lp,refined_level_rows=refinements,
                max_scalar_difference=max(r['absolute_error'] for r in dual),
                max_lp_difference=max(r['absolute_error'] for r in lp))
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if not isinstance(v,list)}),flush=True)


if __name__=='__main__':main()
