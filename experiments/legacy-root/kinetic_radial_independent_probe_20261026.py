#!/usr/bin/env python3
"""Local search restricted to coefficients independent of increment radius."""
import argparse
import json
import time
import numpy as np
from kinetic_spacetime_milp_20261026 import Model
from kinetic_spacetime_temporal_policy_20261026 import save


def optimize(model,policy,stationary,iterations):
    policy=policy.copy();per_time=model.n_rows//model.nt
    current=model.fixed_policy_solution(policy)
    history=[dict(iteration=0,objective=-current.fun,step=0.)]
    for iteration in range(1,iterations+1):
        gradient=(current.adjoint[:,None]*model.weights[None,:]*model.diff_values(current.x)).sum(axis=1)
        if stationary:gradient=np.tile(gradient.reshape(model.nt,per_time).sum(axis=0),model.nt)
        target=np.broadcast_to(np.where(gradient<0,model.upper,model.lam)[:,None],policy.shape)
        accepted=None
        for step in [1.,.5,.25,.125,.0625,.03125,.015625]:
            proposed=policy+step*(target-policy);candidate=model.fixed_policy_solution(proposed)
            if candidate.fun<current.fun-1e-10:
                accepted=step,proposed,candidate;break
        if accepted is None:break
        step,policy,current=accepted
        history.append(dict(iteration=iteration,objective=-current.fun,step=step))
    return current,history


def main():
    parser=argparse.ArgumentParser()
    for name in ('nx','vm','nt'):parser.add_argument('--'+name,type=int,required=True)
    parser.add_argument('--upper',type=float,default=4.)
    parser.add_argument('--lam',type=float,default=.25)
    parser.add_argument('--sigma',type=float,default=1.)
    parser.add_argument('--width',type=float,default=.25)
    parser.add_argument('--center',type=float,default=0.)
    parser.add_argument('--iterations',type=int,default=40)
    parser.add_argument('--output',required=True)
    args=parser.parse_args();start=time.monotonic()
    model=Model(args.nx,args.vm,args.nt,args.sigma,args.lam,args.upper,.75,0.,
                'smooth','smooth',args.width,'smooth')
    fixed=np.flatnonzero(model.base_lower==model.base_upper)
    ii=np.where(fixed<model.n_f,(fixed//model.nv)%model.nx,(fixed-model.n_f)%model.nx)
    values=.5+.5*np.tanh((model.x[ii]-args.center)/args.width)
    model.base_lower[fixed]=values;model.base_upper[fixed]=values
    initial=np.full((model.n_rows,model.n_rad),args.lam)
    static,sh=optimize(model,initial,True,args.iterations)
    save(model,args,args.output+'_static',static,sh,'time-independent and radius-independent coefficient',
         dict(elapsed_seconds=time.monotonic()-start))
    dynamic,dh=optimize(model,static.coefficient,False,args.iterations)
    report=save(model,args,args.output+'_dynamic',dynamic,dh,'time-dependent radius-independent coefficient',
                dict(elapsed_seconds=time.monotonic()-start,static_objective=-static.fun))
    print(json.dumps(dict(prefix=args.output,static_J=-static.fun,dynamic_J=-dynamic.fun,
                          amplification=report['amplification'],
                          radius_spread=float(np.max(np.ptp(dynamic.coefficient,axis=1))),
                          residual=report['validation']['max_pucci_violation'],
                          elapsed_seconds=time.monotonic()-start)),flush=True)


if __name__=='__main__':main()
