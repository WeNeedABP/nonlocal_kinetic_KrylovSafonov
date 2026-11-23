#!/usr/bin/env python3
"""Replay a fixed row on finer state grids, preserving its physical definition.

Source coefficients use periodic bilinear interpolation. In paired-mark mode
the coarse coefficient is constant on its physical wrapped mark cells; fine
cells receive exact Cauchy-weighted averages of that same coefficient. The
small central mark cell remains tied to the nearest-pair coefficient. Only
one time block is expanded at once, so a frozen-row check needs no huge
all-block gradient array.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from challenge_adversarial_kinetic_oscillation import Probe,stable_cell_kernels,EXECUTED_CODE_SHA256

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def paired_mark_transfer(old_nv,new_nv,radius,small_correction=True):
    assert new_nv>=old_nv and new_nv%old_nv==0
    period=2*radius;hc=period/old_nv;hf=period/new_nv
    fine,_,_,_=stable_cell_kernels(new_nv,radius,(0.,.25,.5,1.,2.),small_correction)
    total=fine.sum(axis=0)
    transfer=np.zeros((new_nv//2,old_nv//2))
    def integral(a,b):
        return (np.pi/period)*(1/np.tan(np.pi*a/period)-1/np.tan(np.pi*b/period))
    for j in range(1,new_nv//2+1):
        a,b=(j-.5)*hf,(j+.5)*hf
        knots=[a,b]
        for m in range(-1,old_nv+1):
            z=(m+.5)*hc
            if a<z<b:knots.append(z)
        knots=sorted(set(knots))
        for lo,hi in zip(knots[:-1],knots[1:]):
            index=int(np.floor((lo+hi)/(2*hc)+.5))%old_nv
            index=min(index,old_nv-index)
            if index==0:index=1
            transfer[j-1,index-1]+=integral(lo,hi)
        if j==1 and small_correction:
            transfer[0,0]+=1/(2*hf)
        transfer[j-1]/=total[j]
    assert transfer.min()>-1.e-12
    assert np.max(np.abs(transfer.sum(axis=1)-1))<1.e-10
    return transfer


def prolong(array,nx,nv):
    oldx,oldv=array.shape[-2:]
    assert nx%oldx==0 and nv%oldv==0
    px=np.arange(nx)*oldx/nx;ix=np.floor(px).astype(int);tx=px-ix
    xv=array[...,ix,:]*(1-tx)[...,None]+array[...,(ix+1)%oldx,:]*tx[...,None]
    pv=np.arange(nv)*oldv/nv;iv=np.floor(pv).astype(int);tv=pv-iv
    result=xv[...,iv]*(1-tv)+xv[...,(iv+1)%oldv]*tv
    return np.ascontiguousarray(result)


def evolve(p,q,field,adjoint=False):
    order=reversed(range(p.blocks)) if adjoint else range(p.blocks)
    f=field.copy()
    for b in order:
        qb=prolong(q[b],p.nx,p.nv)
        for _ in range(p.edges[b],p.edges[b+1]):
            f=p.step(f,qb,adjoint=adjoint)
    return f


def main(args):
    source=Path(args.source)
    metadata=json.loads(source.with_suffix(".json").read_text())["metadata"]
    data=np.load(source)
    mode=metadata.get("mark_mode","fixed")
    p=Probe(nx=args.nx,nv=args.nv,control_x=metadata["control_x"],control_v=metadata["control_v"],
        contrast=metadata["kernel_Lambda"],horizon=metadata["horizon"],steps=args.steps,
        blocks=metadata["blocks"],radius=metadata["velocity_radius"],xperiod=metadata["xperiod"],
        separation=args.separation if args.separation is not None else metadata["separation"],
        cfl=args.cfl,small_correction=metadata["small_cell_correction"],mark_mode=mode,
        paired_engine="native" if mode=="paired" else "numpy")
    began=time.monotonic()
    q=data["q"]
    transfer=None
    if mode=="paired":
        transfer=paired_mark_transfer(metadata["nv"],args.nv,p.radius,p.small_correction)
        q=np.einsum("jb,tbxy->tjxy",transfer,q)
    rho=evolve(p,q,p.terminal,adjoint=True)
    f0=(rho>0).astype(float)
    value=float(np.maximum(rho,0).sum())
    saved_f0=prolong(data["f0"],p.nx,p.nv)
    saved_initial_value=float((rho*saved_f0).sum())
    fT=evolve(p,q,f0)
    final_value=float((p.terminal*fT).sum())
    result=dict(source=str(source),source_npz_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
        metadata=p.metadata(),objective_free_initial=value,objective_saved_initial=saved_initial_value,
        forward_value=final_value,dual_agreement_error=abs(value-final_value),
        initial_covector_mass=float(rho.sum()),minimum_fT=float(fT.min()),maximum_fT=float(fT.max()),
        elapsed_seconds=time.monotonic()-began,code_sha256=CODE_SHA256,
        generator_code_sha256=EXECUTED_CODE_SHA256,
        control_sha256=hashlib.sha256(q.tobytes()).hexdigest(),
        mark_transfer_row_sum_error=(float(np.max(np.abs(transfer.sum(axis=1)-1))) if transfer is not None else None),
        scope="frozen physical row, finer state grid; finite-grid achieved norm and saved-field value; no continuum certificate")
    assert abs(value-final_value)<1.e-10
    output=Path(args.output);output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+"\n")
    np.savez_compressed(output.with_suffix(".npz"),f0=f0,fT=fT,rho0=rho,x=p.x,v=p.v,
                        mark_transfer=transfer if transfer is not None else np.empty(0))
    print(json.dumps(result),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",required=True)
    parser.add_argument("--nx",type=int,required=True)
    parser.add_argument("--nv",type=int,required=True)
    parser.add_argument("--steps",type=int,required=True)
    parser.add_argument("--cfl",type=float,default=.7)
    parser.add_argument("--separation",type=float)
    parser.add_argument("--output",required=True)
    main(parser.parse_args())
