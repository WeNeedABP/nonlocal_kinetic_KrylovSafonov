#!/usr/bin/env python3
"""Compare stationary-in-time and time-dependent kernels with fixed smooth data.

This imports the audited finite-grid model without changing it. Every initial,
spatial and velocity-exterior datum is the same fixed-width smooth profile.
Only the kernel is optimized. All results are floating-point finite-grid
observations, never continuum certificates or certified global extrema.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
from types import SimpleNamespace
import numpy as np
import scipy
from kinetic_spacetime_milp_20261026 import Model


def optimize(model,initial,stationary,iterations):
    policy=np.array(initial,copy=True)
    per_time=model.n_rows//model.nt
    if stationary:
        policy[:]=np.tile(policy.reshape(model.nt,per_time,model.n_rad).mean(axis=0),(model.nt,1))
    current=model.fixed_policy_solution(policy)
    history=[dict(iteration=0,objective=-current.fun,step=0.)]
    for iteration in range(1,iterations+1):
        grad=current.adjoint[:,None]*model.weights[None,:]*model.diff_values(current.x)
        if stationary:
            grad=np.tile(grad.reshape(model.nt,per_time,model.n_rad).sum(axis=0),(model.nt,1))
        target=np.where(grad<0,model.upper,model.lam)
        accepted=None
        for step in [1.,.5,.25,.125,.0625,.03125,.015625]:
            proposal=policy+step*(target-policy)
            candidate=model.fixed_policy_solution(proposal)
            if candidate.fun<current.fun-1e-10:
                accepted=step,proposal,candidate
                break
        if accepted is None:break
        step,policy,current=accepted
        history.append(dict(iteration=iteration,objective=-current.fun,step=step,
                            linear_residual=current.linear_residual))
    return current,history


def save(model,args,prefix,result,history,label,extra):
    validation,f,far,kernel=model.validate(result.x)
    cfg=vars(args).copy();cfg.update(exterior_mode='smooth',initial_mode='smooth',spatial_mode='smooth',
                                   horizon=.75,forcing=0,control_width=args.width,output=str(prefix))
    center=(model.nx-1)//2;j0=2*model.vm
    jumps=f[:,center+1,j0]-f[:,center,j0]
    per_time=model.n_rows//model.nt
    controls=result.coefficient.reshape(model.nt,per_time,model.n_rad)
    report={'configuration':cfg,'scipy_version':scipy.__version__,
            'model_sha1':hashlib.sha1(Path('kinetic_spacetime_milp_20261026.py').read_bytes()).hexdigest(),
            'grid':dict(dx=model.dx,dv=model.dv,dt=model.dt,interior_pde_rows=model.n_rows),
            'candidate_kind':label,'policy_history':history,'validation':validation,
            'initial_adjacent_jump':float(jumps[0]),'amplification':float(jumps[-1]/jumps[0]),
            'time_series_adjacent_jump':jumps.tolist(),
            'fraction_coefficient_entries_changed_over_time':float(np.mean(np.ptp(controls,axis=0)>1e-10)),
            **extra}
    duration=1.-model.horizon;steps=max(1,math.ceil(duration/model.dt))
    follow=Model(args.nx,args.vm,steps,args.sigma,args.lam,args.upper,duration,0)
    for n in range(steps+1):
        for i in range(args.nx):
            for j,v in enumerate(follow.v):
                if n==0 or i in (0,args.nx-1) or abs(v)>=1-1e-12:
                    idx=follow.fid(n,i,j);follow.base_lower[idx]=follow.base_upper[idx]=f[-1,i,j]
            idx=follow.eid(n,i);follow.base_lower[idx]=follow.base_upper[idx]=far[-1,i]
    continuation=follow.fixed_policy_solution(args.lam)
    cval,cf,ce,_=follow.validate(continuation.x)
    report['continuation']=dict(end_time=1.,steps=steps,kernel_coefficient=args.lam,validation=cval)
    prefix=Path(prefix);prefix.parent.mkdir(parents=True,exist_ok=True)
    prefix.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    np.savez_compressed(prefix.with_suffix('.npz'),f=f,far=far,kernel=kernel,
                        selected_kernel=result.coefficient,x=model.x,v=model.v,
                        time=np.linspace(0,.75,model.nt+1),weights=model.weights,
                        pde_bases=np.array(model.bases,dtype=int),f_continuation=cf,
                        far_continuation=ce,time_continuation=np.linspace(.75,1.,steps+1))
    return report


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--nx',type=int,required=True);p.add_argument('--vm',type=int,required=True)
    p.add_argument('--nt',type=int,required=True);p.add_argument('--lam',type=float,default=.25)
    p.add_argument('--upper',type=float,default=1);p.add_argument('--sigma',type=float,default=1)
    p.add_argument('--width',type=float,default=.25);p.add_argument('--iterations',type=int,default=40)
    p.add_argument('--center',type=float,default=0.,help='Fixed physical center of the smooth profile across all meshes')
    p.add_argument('--seed',type=int,default=0);p.add_argument('--output',required=True)
    p.add_argument('--milp-seconds',type=float,default=0.)
    p.add_argument('--mip-gap',type=float,default=.01)
    args=p.parse_args();start=time.monotonic()
    model=Model(args.nx,args.vm,args.nt,args.sigma,args.lam,args.upper,.75,0,
                'smooth','smooth',args.width,'smooth')
    # The base model centers its profile between the objective points. Override
    # fixed boundary values here so every refinement uses EXACTLY the same
    # physical function g(x), with center independent of the mesh.
    fixed=np.flatnonzero(model.base_lower==model.base_upper)
    spatial_index=np.where(fixed<model.n_f,(fixed//model.nv)%model.nx,(fixed-model.n_f)%model.nx)
    profile=.5+.5*np.tanh((model.x[spatial_index]-args.center)/args.width)
    model.base_lower[fixed]=profile;model.base_upper[fixed]=profile
    rng=np.random.default_rng(args.seed)
    per_time=model.n_rows//model.nt
    initial=(np.full((per_time,model.n_rad),args.lam) if args.seed==0 else
             rng.uniform(args.lam,args.upper,(per_time,model.n_rad)))
    initial=np.tile(initial,(model.nt,1))
    static,static_history=optimize(model,initial,True,args.iterations)
    static_report=save(model,args,args.output+'_static',static,static_history,'time-independent kernel',
                       dict(elapsed_seconds=time.monotonic()-start))
    free,free_history=optimize(model,static.coefficient,False,args.iterations)
    free_report=save(model,args,args.output+'_dynamic',free,free_history,'time-dependent kernel',
                     dict(static_objective=-static.fun,improvement_over_static=static.fun-free.fun,
                          elapsed_seconds=time.monotonic()-start))
    if args.milp_seconds>0:
        cost,integer,bounds,constraint=model.build_milp()
        mip=model.solve_highs_with_start(cost,integer,bounds,constraint,model.warm_start(free.x),
                                        args.milp_seconds,args.mip_gap,args.output+'_milp.log')
        if mip.x is not None:
            _,_,_,realizing=model.validate(mip.x[:model.n_base])
            candidate=SimpleNamespace(x=mip.x[:model.n_base],fun=mip.fun,coefficient=realizing)
            save(model,args,args.output+'_milp',candidate,[],
                 'time-dependent MILP, floating-point bounds at requested tolerance',
                 dict(milp_status=mip.message,milp_relative_gap=mip.mip_gap,
                      milp_dual_upper_bound=-mip.mip_dual_bound,
                      requested_gap=args.mip_gap,elapsed_seconds=time.monotonic()-start))
    print(json.dumps(dict(prefix=args.output,static_J=-static.fun,dynamic_J=-free.fun,
                           dynamic_improvement=static.fun-free.fun,
                           initial_J=free_report['initial_adjacent_jump'],
                           amplification=free_report['amplification'],
                           time_varying_fraction=free_report['fraction_coefficient_entries_changed_over_time'],
                           static_residual=static_report['validation']['max_pucci_violation'],
                           dynamic_residual=free_report['validation']['max_pucci_violation'],
                           elapsed_seconds=time.monotonic()-start)),flush=True)


if __name__=='__main__':main()
