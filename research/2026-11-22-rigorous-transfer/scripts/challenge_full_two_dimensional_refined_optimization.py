#!/usr/bin/env python3
"""Refine one completed 2x+2v row and continue its free-initial optimization.

The initialization is the frozen periodic multilinear source-velocity /
receiving-mark interpolant used by the separate replay script. Subsequent
controls are independent on the new finite grid. No continuum certificate.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import challenge_full_two_dimensional_screen as full
import challenge_full_two_dimensional_velocity_replay as replay

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
assert full.CODE_SHA256=="e1ae0ee8ebe9170029c522ac3aabd5b0f3f29d62a7782abfa03e19c953689b6d"

def main(args):
    start=time.monotonic()
    source=Path(args.source)
    doc=json.loads(source.with_suffix('.json').read_text())
    assert doc['final']
    z=np.load(source)
    oldq=z['q']; nold=len(z['v']); ns=len(z['x']); meta=doc['metadata']
    assert hashlib.sha256(oldq.tobytes()).hexdigest()==doc['q_sha256']
    p=full.Probe(nspace=ns,nside=args.nv,steps=args.steps,blocks=meta['blocks'],
        contrast=meta['kernel_Lambda']/meta['kernel_lambda'],radius=meta['velocity_radius'],
        xperiod=meta['xperiod'],horizon=meta['horizon'],aliases=meta['alias_radius'])
    olddata=full.tv.mark_data(nold,meta['velocity_radius'],meta['alias_radius'])
    q=np.stack([replay.qblock(oldq,b,p,nold,olddata) for b in range(p.blocks)])
    initial_q_sha256=hashlib.sha256(q.tobytes()).hexdigest()
    del oldq
    p.fixed_initial=None
    initial_value=p.objective(q)
    initialization=dict(source=str(source),
        source_npz_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        source_q_sha256=doc['q_sha256'],initial_q_sha256=initial_q_sha256,
        initial_free_value=initial_value,wrapper_code_sha256=CODE_SHA256,
        replay_code_sha256=replay.CODE_SHA256,
        interpolation='frozen periodic multilinear source velocity and receiving marks, sampled at new nodes',
        continuum_certificate=False)
    path=Path(args.output)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.with_name(path.stem+'_initialization.json').write_text(json.dumps(initialization,indent=2)+'\n')
    print(json.dumps(initialization),flush=True)
    q,result=full.optimize(p,q,None,path,args.seconds,args.iterations)
    result['refinement_initialization']=initialization
    result['wrapper_total_elapsed_seconds']=time.monotonic()-start
    path.write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--source',required=True)
    ap.add_argument('--nv',type=int,default=12)
    ap.add_argument('--steps',type=int,default=128)
    ap.add_argument('--seconds',type=float,default=900)
    ap.add_argument('--iterations',type=int,default=120)
    ap.add_argument('--output',required=True)
    main(ap.parse_args())
