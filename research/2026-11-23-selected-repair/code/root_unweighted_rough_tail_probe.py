"""Targeted rough-row scaling probe for the r=0 complete physical scalar.

Runs a fixed three-sheet actual Gaussian prior at smaller p. It tests a
potential counterexample to a UNIVERSAL arbitrary-row Cp remainder, not
the actual raw-optimized law or the original regularity target.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('unweighted',HERE/'root_unweighted_gaussian_current_probe.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--order',type=int,default=48);ap.add_argument('--marks',type=int,default=480)
    ap.add_argument('--height',type=float,default=.999)
    ap.add_argument('--delta',type=float,default=.1)
    args=ap.parse_args();rows=[]
    for p in [.02,.002,.0002,.00002]:
        model=mod.Model(p,[-1.,0.,1.],[.25,.5,.25],[args.height]*3,[0,1,0],order=args.order)
        for b in [1.,4.]:
            new=model.run(b,[.6,1.,1.4,1.8],delta=args.delta,mark_order=args.marks)
            rows+=new
            print(json.dumps({'p':p,'row_upper':b,'rows':len(rows),'negative_over_pN':{r['sigma']:r['negative_physical_over_pN'] for r in new}}),flush=True)
    source=(HERE/'root_unweighted_gaussian_current_probe.py').read_bytes()
    sha=hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest()
    result=dict(status='floating_point_diagnostic_not_proof',model_source_git_blob=sha,
        quadrature=dict(split_gauss_legendre=args.order,gaussian_radius=12.,logarithmic_mark_order=args.marks),rows=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':main()
