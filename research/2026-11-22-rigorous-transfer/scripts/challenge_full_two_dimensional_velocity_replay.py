#!/usr/bin/env python3
"""Frozen multilinear-row velocity/mark refinement, full 2x+2v screen.

The coarse row values define one periodic multilinear interpolant in
source velocity and physical receiving-mark coordinates. Each new scheme
samples that interpolant at its source/mark nodes and uses its own exact
cell masses. Thus this checks the prescribed continuum interpolant,
not an assertion of exact overlap integration of discontinuous old cells.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import challenge_full_two_dimensional_screen as full
from challenge_full_two_dimensional_replay import periodic_refine

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
assert full.CODE_SHA256=="e1ae0ee8ebe9170029c522ac3aabd5b0f3f29d62a7782abfa03e19c953689b6d"

def mark_grid(q,olddata,nold):
    out=np.empty((nold,nold,*q.shape[-2:]))
    out[0,0]=q[0]
    for band,(j1,j2) in zip(olddata['band'],olddata['offsets']):
        if band==0:continue
        out[j1,j2]=q[band]
        out[-j1%nold,-j2%nold]=q[band]
    return out

def qblock(q,b,p,nold,olddata):
    old=mark_grid(q[b],olddata,nold)
    representatives=np.zeros((p.nb,2),dtype=int)
    for band,offset in zip(p.data['band'],p.data['offsets']):
        if band:representatives[band]=offset
    coordinates=representatives*nold/p.nside
    lower=np.floor(coordinates).astype(int)%nold
    frac=coordinates-np.floor(coordinates)
    out=np.zeros((p.nb,p.nx,nold*nold))
    for i in (0,1):
        for j in (0,1):
            weight=(frac[:,0] if i else 1-frac[:,0])*(frac[:,1] if j else 1-frac[:,1])
            out+=weight[:,None,None]*old[(lower[:,0]+i)%nold,(lower[:,1]+j)%nold]
    out=out.reshape(p.nb,p.nx,nold,nold)
    out=periodic_refine(periodic_refine(out,p.nside,2),p.nside,3)
    out=np.ascontiguousarray(out.reshape(p.nb,p.nx,p.nv))
    assert out.min()>=1-1.e-12 and out.max()<=p.contrast+1.e-12
    return out

def evolve(p,q,f,nold,olddata,adjoint=False):
    f=f.copy(); blocks=reversed(range(p.blocks)) if adjoint else range(p.blocks)
    for b in blocks:
        qq=qblock(q,b,p,nold,olddata)
        for _ in range(p.edges[b],p.edges[b+1]):f=p.step(f,qq,adjoint)
    return f

def main(args):
    source=Path(args.source);z=np.load(source);q=z['q'];f0=z['f0'];ns=len(z['x']);nold=len(z['v'])
    doc=json.loads(source.with_suffix('.json').read_text());meta=doc['metadata']
    assert hashlib.sha256(q.tobytes()).hexdigest()==doc['q_sha256']
    olddata=full.tv.mark_data(nold,meta['velocity_radius'],meta['alias_radius'])
    result=dict(source=str(source),source_npz_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        source_q_sha256=doc['q_sha256'],code_sha256=CODE_SHA256,cases=[],
        interpolation="periodic multilinear source-velocity and receiving-mark interpolant sampled at new nodes",
        initial_field="periodic bilinear source-velocity interpolation of the same frozen field; free-initial gap also reported",
        mark_evenness="inversion symmetry of the coarse mark grid and periodic linear interpolation",
        limitation="exact cell masses times node value; no claim of exact variable-coefficient cell integration or continuum convergence",
        target_separation=meta['separation'],continuum_certificate=False)
    start=time.monotonic()
    for nv in (nold,12,16):
        case_start=time.monotonic()
        p=full.Probe(nspace=ns,nside=nv,contrast=meta['kernel_Lambda']/meta['kernel_lambda'],steps=512,
            blocks=meta['blocks'],radius=meta['velocity_radius'],xperiod=meta['xperiod'],
            horizon=meta['horizon'],aliases=meta['alias_radius'])
        ff=f0.reshape(p.nx,nold,nold)
        ff=periodic_refine(periodic_refine(ff,nv,1),nv,2).reshape(p.nx,p.nv)
        if nv==nold:
            assert np.max(np.abs(qblock(q,0,p,nold,olddata)-q[0]))<1.e-12
        rho=evolve(p,q,p.terminal,nold,olddata,True)
        fixed=float(np.sum(ff*rho));free=float(np.maximum(rho,0).sum())
        actual=evolve(p,q,ff,nold,olddata)
        dual=abs(fixed-float(np.sum(p.terminal*actual)));assert dual<2.e-10
        assert actual.min()>-1.e-10 and actual.max()<1+1.e-10
        row=dict(nx_per_coordinate=ns,nv_per_coordinate=nv,mark_controls=p.nb,
            steps=p.nt,collision_dt=p.ds,separation=p.separation,frozen_initial_gap=fixed,
            free_initial_gap=free,dual_error=dual,minimum_fT=float(actual.min()),maximum_fT=float(actual.max()),
            covector_mass=float(rho.sum()),elapsed_seconds=time.monotonic()-case_start,
            geometry=full.geometry(p,rho,(rho>0).astype(float)))
        result['cases'].append(row);result['elapsed_seconds']=time.monotonic()-start
        Path(args.output).parent.mkdir(parents=True,exist_ok=True)
        Path(args.output).write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(row),flush=True)
    result['final']=True;Path(args.output).write_text(json.dumps(result,indent=2)+"\n")

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',required=True);p.add_argument('--output',required=True)
    main(p.parse_args())
