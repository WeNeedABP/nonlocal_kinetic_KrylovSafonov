"""Rare gray source, true full-Euler level receivers, and one raw knapsack.

This targets amplification of a small original source mass by the actual
power posterior. It reuses the fully retained cap, source level and raw
objective from the level probe. No native history is claimed.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('level',HERE/'root_unweighted_level_receiver_probe.py')
level=importlib.util.module_from_spec(spec);spec.loader.exec_module(level)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--order',type=int,default=64);ap.add_argument('--marks',type=int,default=600)
    args=ap.parse_args();rows=[]
    for c in [4.,20.]:
        for p in [.002,.00002]:
            for critical in [False,True]:
                D=1/np.sqrt(p) if critical else 1.
                masses=[.4995,.001,.4995]
                heights=[np.exp(-.001/c),np.exp(-1/c),np.exp(-.001/c)]
                model=level.mod.Model(p,[-D,0.,D],masses,heights,[0,1,0],c=c,order=args.order)
                new=level.run(model,[.6,1.,1.8],extra=0.,mark_order=args.marks)
                rows+=new
                print(json.dumps({'c':c,'p':p,'critical':critical,'rows':len(rows),
                    'negative_over_pN':{r['sigma']:r['selected_negative_over_pN'] for r in new}}),flush=True)
    out=dict(status='floating_point_rare_source_same_prior_diagnostic_not_history_or_proof',
             quadrature=dict(split_gauss_legendre=args.order,marks=args.marks),rows=rows)
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
