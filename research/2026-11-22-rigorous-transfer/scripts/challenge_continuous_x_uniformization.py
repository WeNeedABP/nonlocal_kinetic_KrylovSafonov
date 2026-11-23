#!/usr/bin/env python3
"""Remove x upwind diffusion/time splitting in a frozen-row Monte Carlo check.

The velocity chain, its periodic exterior, and its cell quadrature remain
finite dimensional. The saved initial sign field is linearly interpolated in
x; this is an achieved-field check, not a new free-initial-field optimisation.
"""
from __future__ import annotations
import argparse
import ctypes
import hashlib
import json
import math
import os
from pathlib import Path
import subprocess
import time
import numpy as np
from scipy.linalg import expm
from challenge_adversarial_kinetic_oscillation import Probe, EXECUTED_CODE_SHA256

WRAPPER_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


class ContinuousX:
    def __init__(self):
        source=Path(__file__).with_suffix(".cpp")
        flags=["-O3","-std=c++17","-shared","-fPIC","-ffp-contract=off"]
        self.source_sha256=hashlib.sha256(source.read_bytes()).hexdigest()
        key=hashlib.sha256(source.read_bytes()+repr(flags).encode()).hexdigest()[:16]
        build=Path(os.environ.get("KINETIC_PROBE_BUILD_DIR",str(Path.cwd().parent/"kinetic_probe_build")))
        build.mkdir(parents=True,exist_ok=True)
        target=build/f"continuous_x_{key}.so"
        if not target.exists():
            temporary=target.with_suffix(f".{os.getpid()}.so")
            subprocess.run(["g++",*flags,str(source),"-o",str(temporary)],check=True,timeout=60)
            temporary.replace(target)
        self.library=ctypes.CDLL(str(target))
        self.function=self.library.simulate_pair
        array=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
        integers=np.ctypeslib.ndpointer(dtype=np.int32,flags="C_CONTIGUOUS")
        self.function.argtypes=[array,array,array,array,integers,array,array,ctypes.c_longlong,ctypes.c_ulonglong]
        self.function.restype=ctypes.c_int

    def sample(self,p,q,f0,samples,seed,mode=0,xm=1,vm=0):
        q=np.ascontiguousarray(q)
        f0=np.ascontiguousarray(f0)
        assert q.shape==(p.blocks,p.nb,p.ncx,p.nv)
        assert f0.shape[1]==p.nv and p.mark_mode=="paired"
        dims=np.array([p.ncx,p.nv,p.nb,p.blocks,f0.shape[0],mode,xm,vm],dtype=np.int32)
        parameters=np.array([p.xperiod,p.radius,p.horizon,p.separation,float(q.max()),0.],dtype=float)
        out=np.empty(10)
        code=self.function(q,f0,p.speed,p.rates,dims,parameters,out,int(samples),int(seed))
        assert code==0,code
        return out


def statistics(total,n,observable_range=1.):
    mean=total[0]/n
    variance=max(0.,(total[1]-n*mean**2)/(n-1)) if n>1 else 0.
    # Each paired difference lies in [-observable_range,observable_range].
    return dict(samples=n,difference_mean=float(mean),difference_standard_error=math.sqrt(variance/n),
        hoeffding_99_percent_radius=observable_range*math.sqrt(2*math.log(200)/n),
        first_point_mean=float(total[2]/n),second_point_mean=float(total[3]/n),
        mean_proposals=float(total[6]/n),mean_accepted_first=float(total[7]/n),
        mean_accepted_second=float(total[8]/n),maximum_proposals=int(total[9]))


def verify(output):
    native=ContinuousX()
    cases=[]
    for case in ("constant_row","time_and_source_velocity_row"):
        p=Probe(nx=32,nv=32,contrast=4.,horizon=.3,steps=32,blocks=4,
                separation=.125,mark_mode="paired")
        q=p.control()
        if case!="constant_row":
            for b in range(p.blocks):
                profile=2.5+1.2*np.sin(2*np.pi*np.arange(p.nv)[None,:]/p.nv+.7*b)*np.cos(np.pi*np.arange(p.nb)[:,None]/p.nb)
                q[b]=profile[:,None,:]
        f0=np.zeros((p.nx,p.nv))
        xm,vm=1,1
        samples=100000
        began=time.monotonic()
        total=native.sample(p,q,f0,samples,271828,mode=1,xm=xm,vm=vm)
        observed=statistics(total,samples,observable_range=2.)
        ids=np.arange(p.nv)
        differences=(ids[None,:]-ids[:,None])%p.nv
        xi=2*np.pi*xm/p.xperiod
        exact=np.exp(1j*2*np.pi*vm*ids/p.nv)
        for b in range(p.blocks):
            # ROW index is source v; COLUMN index is receiving v'. This is
            # deliberately nonsymmetric in the second benchmark.
            source_coefficients=q[b,:,0,:]
            L=(p.kernels[:,differences]*source_coefficients[:,:,None]).sum(axis=0)
            L-=np.diag((p.rates[:,None]*source_coefficients).sum(axis=0))
            A=L-1j*np.diag(xi*p.speed)
            exact=expm((p.horizon/p.blocks)*A)@exact
        exact_first=float(exact[p.nv//2].real)
        exact_second=float((np.exp(1j*xi*p.separation)*exact[p.nv//2]).real)
        exact_difference=exact_second-exact_first
        observed.update(case=case,exact_first_point=exact_first,exact_second_point=exact_second,
            exact_difference=exact_difference,error=observed["difference_mean"]-exact_difference,
            error_in_standard_errors=(observed["difference_mean"]-exact_difference)/observed["difference_standard_error"],
            elapsed_seconds=time.monotonic()-began)
        assert abs(observed["error"])<6*observed["difference_standard_error"]+1.e-4
        cases.append(observed)
    output=Path(output);output.parent.mkdir(parents=True,exist_ok=True)
    result=dict(continuous_x_fourier_cases=cases,metadata=p.metadata(),
        source_sha256=native.source_sha256,wrapper_sha256=WRAPPER_SHA256,
        generator_code_sha256=EXECUTED_CODE_SHA256)
    output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result),flush=True)


def main(args):
    source=Path(args.source)
    metadata=json.loads(source.with_suffix(".json").read_text())["metadata"]
    data=np.load(source)
    p=Probe(nx=metadata["nx"],nv=metadata["nv"],control_x=metadata["control_x"],
        control_v=metadata["control_v"],contrast=metadata["kernel_Lambda"],
        horizon=metadata["horizon"],steps=metadata["steps"],blocks=metadata["blocks"],
        radius=metadata["velocity_radius"],xperiod=metadata["xperiod"],
        separation=metadata["separation"],mark_mode="paired")
    assert p.ncv==p.nv,"This diagnostic requires the saved state velocity grid."
    q=data["q"]
    if metadata.get("mark_mode","fixed")=="fixed":
        pf=Probe(nx=p.nx,nv=p.nv,contrast=p.contrast,steps=p.nt,blocks=p.blocks,radius=p.radius)
        weights=pf.kernels[:,p.offsets]/pf.kernels[:,p.offsets].sum(axis=0)
        q=np.einsum("tbxy,bj->tjxy",q,weights)
    native=ContinuousX()
    output=Path(args.output);output.parent.mkdir(parents=True,exist_ok=True)
    began=time.monotonic();n=0;total=np.zeros(10);history=[]
    while n<args.samples:
        batch=min(args.chunk,args.samples-n)
        values=native.sample(p,q,data["f0"],batch,args.seed+len(history)*104729)
        maximum=max(total[9],values[9]);total+=values;total[9]=maximum
        n+=batch
        record=statistics(total,n);record["elapsed_seconds"]=time.monotonic()-began
        history.append(record)
        print(json.dumps(record),flush=True)
        result=dict(source=str(source),source_npz_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
            metadata=p.metadata(),result=record,history=history,seed=args.seed,
            source_sha256=native.source_sha256,wrapper_sha256=WRAPPER_SHA256,
            generator_code_sha256=EXECUTED_CODE_SHA256,
            scope="Monte Carlo frozen row and saved initial field; continuous x, exact finite-velocity jump chain, no x upwind diffusion or time splitting; velocity quadrature remains")
        output.write_text(json.dumps(result,indent=2)+"\n")
        if time.monotonic()-began>=args.max_seconds: break
    print(json.dumps(dict(saved=str(output),**history[-1])),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--verify",action="store_true")
    parser.add_argument("--source")
    parser.add_argument("--samples",type=int,default=50000)
    parser.add_argument("--chunk",type=int,default=5000)
    parser.add_argument("--seed",type=int,default=1729)
    parser.add_argument("--max-seconds",type=float,default=240.)
    parser.add_argument("--output",required=True)
    options=parser.parse_args()
    verify(options.output) if options.verify else main(options)
