#!/usr/bin/env python3
"""Long, checkpointed global MILP for the fixed-smooth-data finite model.

Every raw improving incumbent is independently checked and reconstructed as
an exact fixed-policy floating-point solution before being saved as a witness.
Create OUTPUT.stop to request a graceful interrupt. This is a finite-grid
floating-point search, never a continuum or rational certificate.
"""
import argparse
from datetime import datetime,timezone
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np
import scipy
import scipy.optimize._highspy._core as h
from kinetic_spacetime_milp_20261026 import Model


def utc():return datetime.now(timezone.utc).isoformat()
def finite(x):return float(x) if math.isfinite(float(x)) else None
def atomic_json(path,data):
    tmp=Path(str(path)+'.tmp');tmp.write_text(json.dumps(data,indent=2)+'\n');tmp.replace(path)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--warm-prefix',required=True)
    parser.add_argument('--output',required=True)
    parser.add_argument('--time-limit',type=float,default=7200)
    parser.add_argument('--gap',type=float,default=.01)
    parser.add_argument('--resume-checkpoint')
    args=parser.parse_args();start=time.monotonic();start_utc=utc()
    warm_prefix=Path(args.warm_prefix)
    config=json.loads(warm_prefix.with_suffix('.json').read_text())['configuration']
    model=Model(config['nx'],config['vm'],config['nt'],config['sigma'],config['lam'],config['upper'],
                .75,0,'smooth','smooth',config.get('width',.25),'smooth')
    fixed=np.flatnonzero(model.base_lower==model.base_upper)
    ii=np.where(fixed<model.n_f,(fixed//model.nv)%model.nx,(fixed-model.n_f)%model.nx)
    profile=.5+.5*np.tanh((model.x[ii]-config.get('center',0))/config.get('width',.25))
    model.base_lower[fixed]=profile;model.base_upper[fixed]=profile
    data=np.load(warm_prefix.with_suffix('.npz'))
    values=np.r_[data['f'].ravel(),data['far'].ravel()]
    if args.resume_checkpoint:
        data=np.load(args.resume_checkpoint);values=np.r_[data['f'].ravel(),data['far'].ravel()]
    cost,integer,bounds,constraint=model.build_milp()
    lp=h.HighsLp();lp.num_col_=len(cost);lp.num_row_=constraint.A.shape[0]
    lp.col_cost_=cost;lp.col_lower_=bounds.lb;lp.col_upper_=bounds.ub
    lp.row_lower_=constraint.lb;lp.row_upper_=constraint.ub
    lp.integrality_=[h.HighsVarType.kInteger if i else h.HighsVarType.kContinuous for i in integer]
    matrix=constraint.A.tocsc();lp.a_matrix_.format_=h.MatrixFormat.kColwise
    lp.a_matrix_.num_col_=matrix.shape[1];lp.a_matrix_.num_row_=matrix.shape[0]
    lp.a_matrix_.start_=matrix.indptr.astype(np.int32);lp.a_matrix_.index_=matrix.indices.astype(np.int32)
    lp.a_matrix_.value_=matrix.data
    prefix=Path(args.output);prefix.parent.mkdir(parents=True,exist_ok=True)
    solver=h._Highs()
    options=dict(time_limit=float(args.time_limit),mip_rel_gap=float(args.gap),threads=1,
                 parallel='off',random_seed=0,mip_feasibility_tolerance=1e-8,
                 primal_feasibility_tolerance=1e-8,log_file=str(prefix)+'.log')
    for name,value in options.items():
        status=solver.setOptionValue(name,value)
        if status!=h.HighsStatus.kOk:raise RuntimeError(f'Invalid option {name}: {status}')
    solver.passModel(lp);solver.writeModel(str(prefix)+'.mps');solver.writeOptions(str(prefix)+'.options')
    solution=h.HighsSolution();solution.col_value=model.warm_start(values);solution.value_valid=True
    solver.setSolution(solution)
    state=dict(started_utc=start_utc,status='running',solver_options=options,
               configuration=config,scipy_version=scipy.__version__,
               model_sha1=hashlib.sha1(Path('kinetic_spacetime_milp_20261026.py').read_bytes()).hexdigest(),
               driver_sha1=hashlib.sha1(Path(__file__).read_bytes()).hexdigest(),
               number_of_incumbents=0,best_saved_objective=-1.,last_progress_seconds=-60.,
               solver_seconds=0.,dual_upper_bound=None,primal_lower_bound=None)
    checkpoint=Path(str(prefix)+'_checkpoint.json');ledger=Path(str(prefix)+'_progress.jsonl')

    def progress(event,out=None):
        entry=dict(event=event,utc=utc(),wall_seconds=time.monotonic()-start)
        if out is not None:
            entry.update(solver_seconds=float(out.running_time),nodes=int(out.mip_node_count),
                         primal_lower_bound=finite(-out.mip_primal_bound),
                         dual_upper_bound=finite(-out.mip_dual_bound),relative_gap=finite(out.mip_gap))
            state.update({k:v for k,v in entry.items() if k not in ('event','utc')})
        state['updated_utc']=entry['utc']
        atomic_json(checkpoint,state)
        with ledger.open('a') as stream:stream.write(json.dumps(entry)+'\n')
        return entry

    def save_witness(raw,event,out=None):
        raw=np.asarray(raw)[:model.n_base]
        raw_validation,_,_,realizing=model.validate(raw)
        # With all controls fixed, the realizing kernel defines a unique
        # M-matrix solve. This gives a high-accuracy feasible finite witness.
        repaired=model.fixed_policy_solution(realizing)
        validation,f,far,canonical=model.validate(repaired.x)
        objective=validation['objective']
        if objective<=state['best_saved_objective']+1e-9:return
        state['number_of_incumbents']+=1
        name=Path(str(prefix)+f"_incumbent_{state['number_of_incumbents']:04d}")
        record=dict(event=event,utc=utc(),wall_seconds=time.monotonic()-start,
                    configuration=config,raw_validation=raw_validation,validation=validation,
                    objective_change_by_reconstruction=objective-raw_validation['objective'])
        if out is not None:
            record.update(solver_seconds=float(out.running_time),nodes=int(out.mip_node_count),
                          dual_upper_bound=finite(-out.mip_dual_bound),relative_gap=finite(out.mip_gap))
        np.savez_compressed(name.with_suffix('.npz'),f=f,far=far,kernel=canonical,
                            selected_kernel=realizing,raw_values=raw,x=model.x,v=model.v,
                            time=np.linspace(0,.75,model.nt+1),weights=model.weights,
                            pde_bases=np.array(model.bases,dtype=int))
        atomic_json(name.with_suffix('.json'),record)
        state.update(best_saved_objective=objective,best_saved_prefix=str(name))
        progress('saved_incumbent',out)
        print(json.dumps(dict(event='saved_incumbent',prefix=str(name),objective=objective,
                              residual=validation['max_abs_source_residual'])),flush=True)

    save_witness(values,'initial_warm_start')
    errors=[]
    def callback(kind,message,out,inside,user):
        try:
            if kind==int(h.cb.kCallbackMipImprovingSolution):
                point=np.fromiter((out.mip_solution[i] for i in range(model.n_base)),
                                  dtype=float,count=model.n_base)
                save_witness(point,'mip_improvement',out)
            elif kind==int(h.cb.kCallbackMipLogging):
                if out.running_time-state['last_progress_seconds']>=30:
                    state['last_progress_seconds']=float(out.running_time)
                    print(json.dumps(progress('solver_progress',out)),flush=True)
            elif kind==int(h.cb.kCallbackMipInterrupt):
                if Path(str(prefix)+'.stop').exists():inside.user_interrupt=True
        except Exception as exc:
            errors.append(repr(exc));state['callback_errors']=errors;inside.user_interrupt=True
            atomic_json(checkpoint,state)
    solver.setCallback(callback,None)
    for kind in (h.cb.kCallbackMipImprovingSolution,h.cb.kCallbackMipLogging,h.cb.kCallbackMipInterrupt):
        solver.startCallback(kind)
    progress('solver_start');solver.run()
    final=solver.getSolution();info=solver.getInfo()
    if final.value_valid:
        save_witness(np.array(final.col_value),'final_solver_solution')
        solver.writeSolution(str(prefix)+'.sol',0)
    state.update(status=str(solver.getModelStatus()),finished_utc=utc(),wall_seconds=time.monotonic()-start,
                 primal_lower_bound=finite(-info.objective_function_value),
                 dual_upper_bound=finite(-info.mip_dual_bound),relative_gap=finite(info.mip_gap),
                 nodes=int(info.mip_node_count),callback_errors=errors)
    progress('solver_finished');atomic_json(Path(str(prefix)+'_final.json'),state)
    print(json.dumps(state),flush=True)


if __name__=='__main__':main()
