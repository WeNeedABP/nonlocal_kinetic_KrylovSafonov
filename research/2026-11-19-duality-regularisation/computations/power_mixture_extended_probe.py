#!/usr/bin/env python3
"""Asymmetric and continuous-prior variants of the collision diagnostic."""
import argparse
import json
from pathlib import Path
from power_mixture_collision_probe import compute


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',required=True)
    ap.add_argument('--grid-power',type=int,default=16)
    ap.add_argument('--length',type=float,default=96)
    ap.add_argument('--epsilon',type=float,default=.12)
    ap.add_argument('--contrast',type=float,default=10)
    ap.add_argument('--hermite-order',type=int,default=64)
    ap.add_argument('--sigmas',type=float,nargs='+',default=[.6,1.0,1.4,1.8])
    ap.add_argument('--powers',type=float,nargs='+',default=[1.02,1.1,1.4])
    a=ap.parse_args();results=[]
    families=[]
    for sep in [1,3,8,20]:
        for pi in [.05,.2]:
            families.append((f'two_atoms_sep{sep}_weight{pi}',[-sep*a.epsilon/2,sep*a.epsilon/2],[pi,1-pi],0))
    for sd in [.12,.5,1.,3.]:
        families.append((f'gaussian_sd{sd}',[0.],[1.],sd))
    for sigma in a.sigmas:
        for q in a.powers:
            for name,centers,weights,sd in families:
                r=compute(sigma,q,a.epsilon,centers,weights,a.contrast,2**a.grid_power,a.length,sd,a.hermite_order)
                r['family']=name;results.append(r)
    dest=Path(a.output);dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps({'records':results,'scope':'Numerical diagnostic, not a proof or a target counterexample'},indent=2)+'\n')
    pos=[r for r in results if r['scaled_worst_collision']>0]
    print(json.dumps({'output':str(dest),'cases':len(results),'positive_worst':len(pos),
                      'positive_cases':[{'family':r['family'],'sigma':r['sigma'],'q':r['q'],
                                         'work':r['scaled_worst_collision']} for r in pos[:15]]}))


if __name__=='__main__':main()
