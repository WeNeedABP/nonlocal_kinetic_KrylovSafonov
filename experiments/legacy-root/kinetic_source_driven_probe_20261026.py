#!/usr/bin/env python3
"""Zero-data finite kinetic equation with optimized bounded interior source.

For each fixed coefficient policy, the adjoint gives the exact linear source
optimum h=-sign(p), |h|<=1. The M-matrix maximum principle gives |f_n|<=t_n.
Kernel policy optimization is local; no continuum/global optimum is claimed.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np
import scipy
from kinetic_spacetime_milp_20261026 import Model


def solve(model,policy):
    result=model.fixed_policy_solution(policy)
    result.source=-np.sign(result.adjoint)
    return result


def optimize(model,policy,stationary,iterations):
    policy=policy.copy();per_time=model.n_rows//model.nt
    current=solve(model,policy)
    history=[dict(iteration=0,objective=-current.fun,step=0.)]
    for iteration in range(1,iterations+1):
        grad=current.adjoint[:,None]*model.weights[None,:]*model.diff_values(current.x)
        if stationary:grad=np.tile(grad.reshape(model.nt,per_time,model.n_rad).sum(axis=0),(model.nt,1))
        target=np.where(grad<0,model.upper,model.lam)
        accepted=None
        for step in [1.,.5,.25,.125,.0625,.03125,.015625]:
            proposed=policy+step*(target-policy);candidate=solve(model,proposed)
            if candidate.fun<current.fun-1e-10:
                accepted=step,proposed,candidate;break
        if accepted is None:break
        step,policy,current=accepted
        history.append(dict(iteration=iteration,objective=-current.fun,step=step))
    return current,history


def validate(model,result):
    f=result.x[:model.n_f].reshape(model.nt+1,model.nx,model.nv)
    far=result.x[model.n_f:].reshape(model.nt+1,model.nx)
    source=np.zeros_like(f);residual=[];pucci_violation=[]
    for row,(n,i,j) in enumerate(model.bases):
        base=f[n,i,j];v=model.v[j]
        transport=(base-f[n-1,i,j])/model.dt
        if v>0:transport+=v*(base-f[n,i-1,j])/model.dx
        elif v<0:transport+=v*(f[n,i+1,j]-base)/model.dx
        differences=[]
        for k in model.ks:
            left=f[n,i,j-k] if j-k>=0 else far[n,i]
            right=f[n,i,j+k] if j+k<model.nv else far[n,i]
            differences.append(left+right-2*base)
        differences.append(2*(far[n,i]-base));d=np.array(differences)
        h=result.source[row];source[n,i,j]=h
        residual.append(transport-np.dot(model.weights,result.coefficient[row]*d)-h)
        lo=np.dot(model.weights,model.lam*np.maximum(d,0)+model.upper*np.minimum(d,0))
        hi=np.dot(model.weights,model.upper*np.maximum(d,0)+model.lam*np.minimum(d,0))
        pucci_violation.extend([transport-hi-1,lo-transport-1])
    center=(model.nx-1)//2;j0=2*model.vm
    times=np.linspace(0,model.horizon,model.nt+1)
    prescribed=np.ones(model.n_base,dtype=bool)
    prescribed[[model.fid(*base) for base in model.bases]]=False
    validation=dict(objective=float(f[-1,center+1,j0]-f[-1,center,j0]),
                     selected_equation_residual=float(np.max(np.abs(residual))),
                     max_pucci_with_source_violation=float(max(0,max(pucci_violation))),
                     source_max_abs=float(np.max(abs(result.source))),
                     zero_data_error=float(np.max(abs(result.x[prescribed]))),
                     time_barrier_violation=float(max(0,np.max(abs(f)-times[:,None,None]))),
                     value_min=float(f.min()),value_max=float(f.max()),
                     max_abs_value=float(np.max(abs(f))),
                     kernel_min=float(result.coefficient.min()),kernel_max=float(result.coefficient.max()))
    validation['normalized_objective']=validation['objective']/(1+validation['max_abs_value'])
    return validation,f,far,source


def save(model,args,prefix,result,history,label,extra):
    validation,f,far,source=validate(model,result)
    times=np.linspace(0,.75,model.nt+1);center=(model.nx-1)//2;j0=2*model.vm
    per_time=model.n_rows//model.nt
    report=dict(configuration=vars(args),candidate_kind=label,scipy_version=scipy.__version__,
                model_sha1=hashlib.sha1(Path('kinetic_spacetime_milp_20261026.py').read_bytes()).hexdigest(),
                grid=dict(dx=model.dx,dv=model.dv,dt=model.dt,interior_pde_rows=model.n_rows),
                validation=validation,history=history,
                time_series_adjacent_jump=(f[:,center+1,j0]-f[:,center,j0]).tolist(),
                fraction_kernel_entries_varying_in_time=float(np.mean(np.ptp(result.coefficient.reshape(model.nt,per_time,model.n_rad),axis=0)>1e-10)),
                **extra)
    steps=max(1,math.ceil(.25/model.dt))
    follow=Model(args.nx,args.vm,steps,args.sigma,args.lam,args.upper,.25,0)
    follow.base_lower[:]=follow.base_upper[:]=0
    for i in range(args.nx):
        for j in range(follow.nv):
            idx=follow.fid(0,i,j);follow.base_lower[idx]=follow.base_upper[idx]=f[-1,i,j]
    final=follow.fixed_policy_solution(args.lam)
    final.source=np.zeros(follow.n_rows)
    cval,cf,ce,cs=validate(follow,final)
    # The generic validation's t-barrier starts at zero; continuation starts
    # from nonzero data and instead obeys |f|<=.75 by the maximum principle.
    cval.pop('time_barrier_violation');cval.pop('zero_data_error')
    cval['maximum_principle_excess']=float(max(0,np.max(abs(cf))-np.max(abs(f[-1]))))
    report['continuation']=dict(end_time=1.,steps=steps,source=0.,coefficient=args.lam,validation=cval)
    prefix=Path(prefix)
    prefix.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    np.savez_compressed(prefix.with_suffix('.npz'),f=f,far=far,source=source,
                        source_by_row=result.source,selected_kernel=result.coefficient,
                        x=model.x,v=model.v,time=times,weights=model.weights,
                        pde_bases=np.array(model.bases,dtype=int),f_continuation=cf,
                        far_continuation=ce,time_continuation=np.linspace(.75,1.,steps+1))
    return report


def main():
    parser=argparse.ArgumentParser()
    for name in ('nx','vm','nt'):parser.add_argument('--'+name,type=int,required=True)
    parser.add_argument('--lam',type=float,default=.25);parser.add_argument('--upper',type=float,default=4.)
    parser.add_argument('--sigma',type=float,default=1.);parser.add_argument('--iterations',type=int,default=40)
    parser.add_argument('--seed',type=int,default=0);parser.add_argument('--output',required=True)
    args=parser.parse_args();start=time.monotonic()
    model=Model(args.nx,args.vm,args.nt,args.sigma,args.lam,args.upper,.75,1.)
    # Fixed-policy optimization reads these bounds only at prescribed nodes.
    # Interior values may be negative; the proven bound is |f_n|<=t_n.
    model.base_lower[:]=model.base_upper[:]=0.
    per_time=model.n_rows//model.nt
    rng=np.random.default_rng(args.seed)
    initial=(np.full((per_time,model.n_rad),args.lam) if args.seed==0 else
             rng.uniform(args.lam,args.upper,(per_time,model.n_rad)))
    initial=np.tile(initial,(model.nt,1))
    baseline=solve(model,model.lam)
    static,sh=optimize(model,initial,True,args.iterations)
    static_report=save(model,args,args.output+'_static',static,sh,'time-independent kernel; optimized time-dependent source',
                       dict(elapsed_seconds=time.monotonic()-start,constant_lambda_objective=-baseline.fun))
    dynamic,dh=optimize(model,static.coefficient,False,args.iterations)
    report=save(model,args,args.output+'_dynamic',dynamic,dh,'time-dependent kernel and source',
                dict(elapsed_seconds=time.monotonic()-start,constant_lambda_objective=-baseline.fun,
                     static_objective=-static.fun,dynamic_improvement=static.fun-dynamic.fun))
    print(json.dumps(dict(prefix=args.output,constant_lambda_J=-baseline.fun,static_J=-static.fun,
                          dynamic_J=-dynamic.fun,dynamic_improvement=static.fun-dynamic.fun,
                          validation=report['validation'],
                          elapsed_seconds=time.monotonic()-start)),flush=True)


if __name__=='__main__':main()
