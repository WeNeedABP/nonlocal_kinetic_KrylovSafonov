#!/usr/bin/env python3
"""Executed nv=12 gradient and archive checks for the full two-dimensional probe."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import challenge_full_two_dimensional_screen as full

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
assert full.CODE_SHA256=="e1ae0ee8ebe9170029c522ac3aabd5b0f3f29d62a7782abfa03e19c953689b6d"

def main(args):
    p=full.Probe(nspace=4,nside=12,contrast=3.,steps=8,blocks=2,horizon=.05,aliases=16)
    rng=np.random.default_rng(21733)
    q=p.control('random',21734)
    p.fixed_initial=full.pattern(p,'crossed_forecast')
    value,grad,metrics,*_=p.value_gradient(q)
    direction=rng.normal(size=q.shape)
    direction/=np.max(np.abs(direction))
    predicted=float(np.sum(grad*direction)); checks=[]
    for eps in (1.e-3,1.e-4,1.e-5):
        observed=(p.objective(q+eps*direction)-p.objective(q-eps*direction))/(2*eps)
        checks.append(dict(epsilon=eps,predicted=predicted,observed=observed,error=abs(predicted-observed)))
    assert min(c['error'] for c in checks)<1.e-8
    result=dict(metadata=p.metadata(),gradient_checks=checks,metrics=metrics,
        code_sha256=CODE_SHA256,scope='same finite nv=12 operator, no continuum certificate')
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True)
    main(ap.parse_args())
