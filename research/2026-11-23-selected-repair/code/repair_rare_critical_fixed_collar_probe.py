"""RCS/FCS diagnostic with a fixed physical exterior after scaling Gamma=pΣ.

This is an exact finite-grid common-dual receiver relaxation using the
existing resolved Gaussian reader. It is not a native history, and its
core/tail asymptotics and quadratures are not certified error bounds.
The old prior, old tests, true caps, full exterior J, and raw knapsack
identity are retained. The upper source contrast is chosen explicitly.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location(
    "rme_rare_fixed_collar",HERE/"repair_selected_receiving_mean_envelope_probe.py")
rme=importlib.util.module_from_spec(spec);spec.loader.exec_module(rme)


def git_blob(path):
    data=path.read_bytes()
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--p",type=float,nargs="+",default=[.05,.01,.002])
    parser.add_argument("--sigma",type=float,nargs="+",default=[.6,1.,1.4])
    parser.add_argument("--tail-factor",type=float,default=10.)
    parser.add_argument("--reference",type=float,default=30.)
    parser.add_argument("--c",type=float,default=4.)
    parser.add_argument("--d",type=float,default=.5)
    parser.add_argument("--rarity",type=float,default=.2)
    parser.add_argument("--height",type=float,default=.999)
    parser.add_argument("--order",type=int,default=28)
    parser.add_argument("--marks",type=int,default=180)
    parser.add_argument("--lambda-grid",type=int,default=53)
    args=parser.parse_args()
    assert args.rarity>args.d**2/2
    rows=[];checks=[]
    for p in args.p:
        eps=np.exp(-args.rarity/p)
        D=args.d/np.sqrt(p)
        model=rme.mod.Model(p,[-D,0.,D],[(1-eps)/2,max(eps,1e-300),(1-eps)/2],
                            [args.height]*3,[0,1,0],c=args.c,order=args.order)
        # Keep the mathematical rare mass EXACTLY in every posterior log
        # and every source-weighted colored Euler value. If exp(log_eps)
        # underflows, only the bounded passive-base/ordinary mass factors
        # are rounded to zero; their absolute size is <=C exp(log_eps).
        # The amplified colored contribution is NOT rounded to zero.
        model.mu[1]=eps
        model.logbase=np.array([np.log((1-eps)/2),-args.rarity/p,np.log((1-eps)/2)])
        model.logcolor=model.logbase+model.k*np.log(model.u)
        model.uc=float(np.dot(model.mu,model.u**model.c))
        model.breaks=model.breakpoints(model.x)
        N,fisher=model.entropy()
        col=sum(np.exp(model.colored_one(model.x[j],j)[0]) for j in range(3))
        checks.append(dict(p=p,epsilon=float(eps),log_epsilon=-args.rarity/p,
                           bounded_rare_base_mass_rounded_to_zero=bool(eps==0),N=N,fisher=fisher,
                           colored_relative_error=float(abs(col-p*N)/(p*N))))
        per_source=[]
        for j in range(3):
            env=rme.SourceEnvelope(model,j,marks=args.marks,reference=args.reference,
                                   tail_factor=args.tail_factor)
            rr=env.run(args.sigma,lambda_grid=args.lambda_grid)
            for row in rr:
                row["critical_scaled_exterior_radius"]=float(np.sqrt(p)*env.w1)
            per_source.extend(rr)
            print(json.dumps(dict(p=p,source=j,current={r["sigma"]:
                 r["complete_recovered_actual_knapsack"] for r in rr},
                 max_dual_gap=max(r["tested_dual_gap"] for r in rr))),flush=True)
        for sigma in args.sigma:
            source_rows=[r for r in per_source if r["sigma"]==sigma]
            value=sum(r["complete_recovered_actual_knapsack"] for r in source_rows)
            rows.append(dict(p=p,sigma=sigma,epsilon=float(eps),log_epsilon=-args.rarity/p,
                 N=N,fisher=fisher,
                 complete_selected_current=float(value),
                 current_over_p_beta=float(value/p**(sigma/2)),
                 negative_over_pN=float(max(0,-value)/(p*N)),sources=source_rows))
    result=dict(status="floating_point_static_diagnostic_not_native_proof",
       parameters={key:(str(value) if isinstance(value,Path) else value)
                   for key,value in vars(args).items()},
       provenance={name:git_blob(HERE/name) for name in [
           "repair_rare_critical_fixed_collar_probe.py",
           "repair_selected_receiving_mean_envelope_probe.py",
           "root_unweighted_gaussian_current_resolved.py",
           "root_unweighted_gaussian_current_probe.py",
           "root_unweighted_actual_knapsack_probe.py"]},
       checks=checks,rows=rows,
       max_colored_identity_error=max(r["colored_relative_error"] for r in checks),
       max_dual_gap=max(s["tested_dual_gap"] for r in rows for s in r["sources"]))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k.startswith("max_")}),flush=True)


if __name__=="__main__":
    main()
