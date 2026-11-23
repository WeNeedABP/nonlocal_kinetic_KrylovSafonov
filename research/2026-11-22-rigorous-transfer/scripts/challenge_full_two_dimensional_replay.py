#!/usr/bin/env python3
"""Streamed frozen-row replay for the full 2x+2v screening operator.

Same physical target separation. Coarse row values are periodically
multilinearly interpolated in the two source-position coordinates;
velocity and receiving-mark grids stay fixed in this script.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import challenge_full_two_dimensional_screen as full

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
assert full.CODE_SHA256=="e1ae0ee8ebe9170029c522ac3aabd5b0f3f29d62a7782abfa03e19c953689b6d"

def periodic_refine(a,nout,axis):
    nin=a.shape[axis]
    coord=np.arange(nout)*nin/nout
    left=np.floor(coord).astype(int)%nin; right=(left+1)%nin
    frac=coord-np.floor(coord)
    shape=[1]*a.ndim;shape[axis]=nout
    frac=frac.reshape(shape)
    return (1-frac)*np.take(a,left,axis=axis)+frac*np.take(a,right,axis=axis)

def qblock(q,b,p,ncoarse):
    z=q[b].reshape(p.nb,ncoarse,ncoarse,p.nv)
    z=periodic_refine(z,p.nspace,1)
    z=periodic_refine(z,p.nspace,2)
    return np.ascontiguousarray(z.reshape(p.nb,p.nx,p.nv))

def forward(p,q,f0,ncoarse):
    f=f0.copy()
    for b in range(p.blocks):
        qq=qblock(q,b,p,ncoarse)
        for _ in range(p.edges[b],p.edges[b+1]):f=p.step(f,qq)
    return f

def pullback(p,q,ncoarse):
    rho=p.terminal.copy()
    for b in reversed(range(p.blocks)):
        qq=qblock(q,b,p,ncoarse)
        for _ in range(p.edges[b],p.edges[b+1]):rho=p.step(rho,qq,adjoint=True)
    return rho

def main(args):
    source=Path(args.source);z=np.load(source)
    q=z['q'];f0=z['f0'];ncoarse=len(z['x']);nv=len(z['v'])
    doc=json.loads(source.with_suffix('.json').read_text());meta=doc['metadata']
    qhash=hashlib.sha256(q.tobytes()).hexdigest()
    assert qhash==doc['q_sha256']
    result=dict(source=str(source),source_npz_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        source_q_sha256=qhash,code_sha256=CODE_SHA256,cases=[],
        interpolation="periodic bilinear source-position row interpolation; unchanged velocity and mark grid",
        initial_field="periodic bilinear interpolation of the frozen initial values; also exact free-initial discrete supremum",
        target_separation=meta['separation'],continuum_certificate=False)
    start=time.monotonic()
    for ns,steps in ((16,128),(16,512),(32,512),(64,512)):
        case_start=time.monotonic()
        p=full.Probe(nspace=ns,nside=nv,contrast=meta['kernel_Lambda']/meta['kernel_lambda'],
            steps=steps,blocks=meta['blocks'],radius=meta['velocity_radius'],xperiod=meta['xperiod'],
            horizon=meta['horizon'],aliases=meta['alias_radius'])
        sep=round(meta['separation']/p.dx)
        assert abs(sep*p.dx-meta['separation'])<1.e-12
        p.terminal.fill(0);zero=(nv//2)*nv+nv//2;xzero=(ns//2)*ns+ns//2
        p.terminal[xzero+sep*ns,zero]=1;p.terminal[xzero,zero]=-1
        p.sep_cells=sep;p.separation=meta['separation']
        ff=f0.reshape(ncoarse,ncoarse,p.nv)
        ff=periodic_refine(periodic_refine(ff,ns,0),ns,1).reshape(p.nx,p.nv)
        rho=pullback(p,q,ncoarse)
        fixed=float(np.sum(ff*rho));free=float(np.maximum(rho,0).sum())
        actual=forward(p,q,ff,ncoarse)
        dual=abs(fixed-float(np.sum(actual*p.terminal)))
        assert dual<2.e-10
        assert actual.min()>-1.e-10 and actual.max()<1+1.e-10
        row=dict(nx_per_coordinate=ns,nv_per_coordinate=nv,steps=steps,
            collision_dt=p.ds,separation=p.separation,frozen_initial_gap=fixed,
            free_initial_gap=free,dual_error=dual,minimum_fT=float(actual.min()),maximum_fT=float(actual.max()),
            covector_mass=float(rho.sum()),elapsed_seconds=time.monotonic()-case_start,
            geometry=full.geometry(p,rho,(rho>0).astype(float)))
        result['cases'].append(row);result['elapsed_seconds']=time.monotonic()-start
        Path(args.output).parent.mkdir(parents=True,exist_ok=True)
        Path(args.output).write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps(row),flush=True)
    result['final']=True;Path(args.output).write_text(json.dumps(result,indent=2)+"\n")

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',required=True);a.add_argument('--output',required=True)
    main(a.parse_args())
