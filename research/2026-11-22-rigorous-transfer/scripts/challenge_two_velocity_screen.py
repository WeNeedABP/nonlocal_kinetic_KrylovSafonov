#!/usr/bin/env python3
"""New 1x+2v adversarial common-row diagnostic; no continuum certificate.

The full d=2 Cauchy row has lambda=1/2 and Lambda=contrast/2, so its
constant-row one-coordinate marginal has the same normalization as the
earlier d=1 lambda=1 experiment. Every paired receiving cell has its own
source/time-dependent control. One separate central-cell control pays
both isotropic second-moment corrections. Physical mark aliases use the
same paired-cell control. Far alias tails are homogenized after their
EXACT total mass is included; alias refinement is checked explicitly.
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
from scipy.integrate import dblquad
from scipy.linalg import expm

import challenge_adversarial_kinetic_oscillation as base
import challenge_adversarial_branch_search as branch

CODE_SHA256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
assert base.EXECUTED_CODE_SHA256=="4fab68db73170e806a4f3dfb7148493c49c2bf3bb06ed5b957d5a20f0bdb1caa"


def rectangle_mass(a,b,c,d):
    """Exact integral of |w|^-3 on a rectangle not containing the origin."""
    f=lambda x,y: np.sqrt(x*x+y*y)/(x*y)
    return -f(b,d)+f(a,d)+f(b,c)-f(a,c)


def exterior_mass(lo,hi):
    """Exact full-plane |w|^-3 mass outside [lo,hi]^2, lo<0<hi."""
    primitive=lambda y,x: y/(x*np.sqrt(x*x+y*y))
    return 2*(primitive(hi,hi)-primitive(lo,hi)
              -primitive(hi,lo)+primitive(lo,lo))


def mark_data(nside,radius,aliases):
    assert nside%2==0 and aliases>=2
    period=2*radius; hv=period/nside
    canonical=np.arange(nside)
    canonical=np.where(canonical>=nside//2,canonical-nside,canonical)
    aa=np.arange(-aliases,aliases+1,dtype=float)
    ax,ay=np.meshgrid(aa*period,aa*period,indexing="ij")
    kernel=np.zeros((nside,nside))
    for j1,c1 in enumerate(canonical):
        for j2,c2 in enumerate(canonical):
            left=(c1-.5)*hv+ax; right=left+hv
            lower=(c2-.5)*hv+ay; upper=lower+hv
            values=rectangle_mass(left,right,lower,upper)
            if j1==j2==0:
                values[aliases,aliases]=0.
            # Tiny cancellation errors at very remote cells are harmless
            # compared with the explicitly checked alias refinement.
            assert values.min()>-1.e-12, values.min()
            kernel[j1,j2]=np.maximum(values,0).sum()
    # The included physical cells tile this translated square exactly.
    lo=-(aliases+.5)*period-.5*hv
    hi=(aliases+.5)*period-.5*hv
    tail=exterior_mass(lo,hi)
    kernel+=tail/nside**2
    inv=(-np.arange(nside))%nside
    sym_before=float(np.max(np.abs(kernel-kernel[np.ix_(inv,inv)])))
    kernel=.5*(kernel+kernel[np.ix_(inv,inv)])
    # d=2 lambda=1/2 gives the d=1 marginal |w1|^-2.
    kernel*=.5
    offsets=[(1,0),(0,1)]
    weights=[.5*np.log(1+np.sqrt(2))/hv]*2
    bands=[0,0]
    pairs=[]
    visited={(0,0)}
    for j1 in range(nside):
        for j2 in range(nside):
            if (j1,j2) in visited: continue
            minus=((-j1)%nside,(-j2)%nside)
            visited.add((j1,j2)); visited.add(minus)
            pairs.append((j1,j2))
            offsets.append((j1,j2)); bands.append(len(pairs))
            weights.append(kernel[j1,j2]*(.5 if minus==(j1,j2) else 1.))
    vv1,vv2=np.meshgrid(np.arange(nside),np.arange(nside),indexing="ij")
    plus=[]; minus=[]
    for j1,j2 in offsets:
        plus.append((((vv1+j1)%nside)*nside+(vv2+j2)%nside).ravel())
        minus.append((((vv1-j1)%nside)*nside+(vv2-j2)%nside).ravel())
    return dict(weights=np.asarray(weights,dtype=float),
        band=np.asarray(bands,dtype=np.int32),
        plus=np.ascontiguousarray(plus,dtype=np.int32),
        minus=np.ascontiguousarray(minus,dtype=np.int32),
        offsets=np.asarray(offsets,dtype=int), kernel=kernel,
        controls=len(pairs)+1, aliases=aliases, tail_mass_before_lambda=float(tail),
        symmetrization_before=float(sym_before), hv=hv)


class Accelerator:
    def __init__(self,data):
        source=Path(__file__).with_name("challenge_two_velocity_accel.cpp")
        flags=["-O3","-std=c++17","-shared","-fPIC","-ffp-contract=off"]
        self.source_sha256=hashlib.sha256(source.read_bytes()).hexdigest()
        self.wrapper_sha256=CODE_SHA256
        key=hashlib.sha256(source.read_bytes()+repr(flags).encode()).hexdigest()[:16]
        build=Path.cwd().parent/"kinetic_probe_build"; build.mkdir(parents=True,exist_ok=True)
        library=build/f"two_velocity_{key}.so"
        if not library.exists():
            temp=library.with_suffix(f".{os.getpid()}.so")
            subprocess.run(["g++",*flags,str(source),"-o",str(temp)],check=True,timeout=60)
            temp.replace(library)
        self.lib=ctypes.CDLL(str(library)); self.data=data
        arr=np.ctypeslib.ndpointer(dtype=np.float64,flags="C_CONTIGUOUS")
        ints=np.ctypeslib.ndpointer(dtype=np.int32,flags="C_CONTIGUOUS")
        sig=[arr,arr,arr,ints,ints,ints,arr,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_double]
        for name in ("tv_forward","tv_adjoint"):
            getattr(self.lib,name).argtypes=sig
            getattr(self.lib,name).restype=None
        self.lib.tv_gradient.argtypes=[arr,arr,arr,arr,ints,ints,ints,
            ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_double]
        self.lib.tv_gradient.restype=None

    def call(self,name,f,q,w,ds):
        f=np.ascontiguousarray(f); out=np.empty_like(f); d=self.data
        getattr(self.lib,name)(f,q,w,d["plus"],d["minus"],d["band"],out,
            f.shape[0],f.shape[1],len(w),ds)
        return out
    def forward(self,f,q,w,ds): return self.call("tv_forward",f,q,w,ds)
    def adjoint(self,f,q,w,ds): return self.call("tv_adjoint",f,q,w,ds)
    def gradient(self,g,f,rho,w,ds):
        d=self.data
        self.lib.tv_gradient(g,np.ascontiguousarray(f),np.ascontiguousarray(rho),w,
            d["plus"],d["minus"],d["band"],f.shape[0],f.shape[1],len(w),ds)


class Probe(branch.BranchProbe):
    def __init__(self,nx=32,nside=16,contrast=10.,steps=128,blocks=8,
                 radius=2.,xperiod=2.,horizon=1.,cfl=.7,aliases=32):
        self.nx=int(nx); self.nside=int(nside); self.nv=nside*nside
        self.ncx=self.nx; self.ncv=self.nv; self.rx=self.rv=1
        self.radius=float(radius); self.xperiod=float(xperiod)
        self.dx=xperiod/nx; self.hv=2*radius/nside
        self.x=(np.arange(nx)-nx//2)*self.dx
        self.v=(np.arange(nside)-nside//2)*self.hv
        self.v1,self.v2=np.meshgrid(self.v,self.v,indexing="ij")
        self.v1=self.v1.ravel(); self.v2=self.v2.ravel()
        self.contrast=float(contrast); self.horizon=float(horizon)
        self.nt=int(steps); self.blocks=int(blocks); assert steps%blocks==0
        self.dt=horizon/steps; self.edges=np.linspace(0,steps,blocks+1,dtype=int)
        self.data=mark_data(nside,radius,aliases)
        self.nb=self.data["controls"]; self.pair_weight=self.data["weights"]
        self.rates=np.bincount(self.data["band"],weights=2*self.pair_weight,minlength=self.nb)
        self.nsub=max(1,math.ceil(self.dt*contrast*self.rates.sum()/cfl))
        self.ds=self.dt/self.nsub
        self.accelerator=Accelerator(self.data)
        inner=min(1.25,radius*.625)
        z=np.clip((np.abs(self.v1)-inner)/(radius-inner),0.,1.)
        aa=np.zeros_like(z); bb=np.zeros_like(z)
        np.exp(-1/np.maximum(z,1.e-300),out=aa,where=z>0)
        np.exp(-1/np.maximum(1-z,1.e-300),out=bb,where=z<1)
        cutoff=np.divide(bb,aa+bb,out=np.zeros_like(z),where=aa+bb>0)
        self.speed=self.v1*cutoff
        xi=2*np.pi*np.fft.rfftfreq(nx,d=self.dx)
        self.transport_generator=np.abs(self.speed)[None,:]/self.dx*(
            np.exp(-1j*xi[:,None]*self.dx*np.sign(self.speed)[None,:])-1)
        self.transport_symbol=np.exp(.5*self.dt*self.transport_generator)
        self.sep_cells=1; self.separation=self.dx
        self.terminal=np.zeros((nx,self.nv))
        zero=(nside//2)*nside+nside//2
        self.terminal[nx//2+1,zero]=1; self.terminal[nx//2,zero]=-1
        self.calls=0; self.fixed_initial=None

    def metadata(self):
        return dict(nx=self.nx,nv_per_coordinate=self.nside,velocity_dimension=2,
            spatial_dimensions_varied=1,xperiod=self.xperiod,velocity_radius=self.radius,
            dx=self.dx,hv=self.hv,separation=self.separation,horizon=self.horizon,
            steps=self.nt,blocks=self.blocks,dt=self.dt,collision_substeps=self.nsub,
            collision_dt=self.ds,largest_outgoing_euler_mass=float(self.ds*self.contrast*self.rates.sum()),
            sigma=1.,kernel_lambda=.5,kernel_Lambda=.5*self.contrast,
            number_mark_controls=self.nb,number_paired_terms=len(self.pair_weight),
            central_cell="one independent shared coefficient for both exact square-cell second moments",
            mark_aliases="paired receiving-cell coefficients repeated on every physical alias",
            alias_radius=self.data["aliases"],
            exact_outer_tail_mass_before_lambda=self.data["tail_mass_before_lambda"],
            tail_approximation="outer alias density homogenized, exact total mass retained",
            velocity_drift="v1 on |v1|<=1.25, smooth periodic taper outside",
            native_source_sha256=self.accelerator.source_sha256,
            code_sha256=CODE_SHA256,base_code_sha256=base.EXECUTED_CODE_SHA256)


PATTERNS=("vertical","transverse_checker","forecast_code","multiscale_transverse")

def initial_pattern(p,name):
    xx=2*np.pi*p.x[:,None]/p.xperiod
    v1=2*np.pi*p.v1[None,:]/(2*p.radius)
    v2=2*np.pi*p.v2[None,:]/(2*p.radius)
    if name=="vertical": f=np.sin(xx+.17)+0*v1
    elif name=="transverse_checker": f=np.sin(2*xx+.17)*np.sin(2*v2+.37)+0*v1
    elif name=="forecast_code": f=np.sin(xx+v1+2*v2+.31)
    else: f=np.sin(xx+.19)+.9*np.sin(3*xx+v1-2*v2+.41)+.7*np.sin(5*xx-2*v1+3*v2-.23)
    return (f>0).astype(float)


def row_seed(p,seed):
    rng=np.random.default_rng(seed)
    xx=2*np.pi*p.x[None,None,:,None]/p.xperiod
    v1=2*np.pi*p.v1[None,None,None,:]/(2*p.radius)
    v2=2*np.pi*p.v2[None,None,None,:]/(2*p.radius)
    phase=rng.uniform(0,2*np.pi,size=(p.blocks,p.nb,1,1))
    return np.ascontiguousarray(1+(p.contrast-1)*(np.sin(2*xx+v1+2*v2+phase)>0))


def geometry(p,rho,f0):
    rr=rho.reshape(p.nx,p.nside,p.nside)
    free=float(np.maximum(rr,0).sum())
    without_v2=float(np.maximum(rr.sum(axis=2),0).sum())
    without_v=float(np.maximum(rr.sum(axis=(1,2)),0).sum())
    xc=rr.sum(axis=(1,2))
    half=max(float(xc[(np.arange(p.nx//2)+j)%p.nx].sum()) for j in range(p.nx))
    ff=f0.reshape(p.nx,p.nside,p.nside)
    return dict(free_objective=free,best_v2_independent_initial=without_v2,
        best_velocity_independent_initial=without_v,best_vertical_halfperiod=half,
        hidden_v2_objective_gain=free-without_v2,
        hidden_v2_dependence_fraction=float(np.mean(ff!=(ff.mean(axis=2)[:,:,None]>.5))),
        velocity_dependence_fraction=float(np.mean(ff!=(ff.mean(axis=(1,2))[:,None,None]>.5))))


def optimize(p,q,fixed,path,seconds,iterations):
    p.fixed_initial=fixed; start=time.monotonic(); history=[]; path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    def save(final):
        doc=dict(metadata=p.metadata(),history=history,final=final,
            elapsed_seconds=time.monotonic()-start,geometry=geometry(p,rho0,f0),
            fixed_initial=fixed is not None,code_sha256=CODE_SHA256,
            q_sha256=hashlib.sha256(q.tobytes()).hexdigest(),
            control_min=float(q.min()),control_max=float(q.max()),
            maximum_principle=dict(minimum=float(fT.min()),maximum=float(fT.max())))
        path.write_text(json.dumps(doc,indent=2)+"\n")
        np.savez_compressed(path.with_suffix(".npz"),q=q,f0=f0,fT=fT,rho0=rho0,x=p.x,v=p.v)
    last_save=0.
    with path.with_suffix(".jsonl").open("w") as stream:
        for it in range(iterations+1):
            value,grad,metrics,f0,fT,rho0=p.value_gradient(q)
            direction=np.where(grad>0,p.contrast,1.)-q
            gap=float(np.sum(grad*direction))
            item=dict(iteration=it,objective=value,frank_wolfe_gap=gap,
                elapsed_seconds=time.monotonic()-start,**metrics)
            history.append(item)
            if it%5==0: print(json.dumps(dict(file=path.name,**item)),flush=True)
            if time.monotonic()-last_save>90:
                save(False); last_save=time.monotonic()
            if it==iterations or gap<1.e-8 or time.monotonic()-start>seconds:
                item["stop_reason"]="iterations" if it==iterations else "small_gap" if gap<1.e-8 else "runtime_budget"
                stream.write(json.dumps(item)+"\n"); stream.flush(); break
            step=min(.5,2/(it+2)); accepted=False
            for attempt in range(14):
                trial=q+step*direction; trial_value=p.objective(trial)
                if trial_value>=value+1.e-4*step*gap-1.e-13:
                    q=trial; accepted=True; break
                step*=.5
            item["accepted_step"]=step if accepted else 0.
            item["line_search_attempts"]=attempt+1
            stream.write(json.dumps(item)+"\n"); stream.flush()
            if not accepted: item["stop_reason"]="line_search_failed"; break
        save(True)
    return q,json.loads(path.read_text())


def verify(path):
    p=Probe(nx=8,nside=8,contrast=3,steps=8,blocks=2,horizon=.15,aliases=16)
    rng=np.random.default_rng(86173); q=p.control("random",86174)
    f=rng.uniform(size=(p.nx,p.nv)); rho=rng.normal(size=f.shape)
    cf=p.collision(f,q[0]); ca=p.collision_adjoint(rho,q[0])
    adjoint_error=abs(float(np.sum(cf*rho)-np.sum(f*ca)))
    assert adjoint_error<1.e-10
    ones_error=float(np.max(np.abs(p.collision(np.ones_like(f),q[0])-1)))
    positive=p.collision_adjoint(np.abs(rho),q[0])
    mass_error=abs(float(positive.sum()-np.abs(rho).sum()))
    assert positive.min()>=-1.e-13 and ones_error<1.e-13 and mass_error<1.e-10
    # Independent NumPy reconstruction of all paired terms, including shared central control.
    direct=f.copy()
    for j,w in enumerate(p.pair_weight):
        direct+=p.ds*w*q[0,p.data["band"][j]]*(f[:,p.data["plus"][j]]+f[:,p.data["minus"][j]]-2*f)
    native_error=float(np.max(np.abs(cf-direct))); assert native_error<1.e-13
    p.fixed_initial=initial_pattern(p,"forecast_code")
    value,grad,metrics,*_=p.value_gradient(q)
    direction=rng.normal(size=q.shape); direction/=np.max(np.abs(direction))
    predicted=float(np.sum(grad*direction)); fd=[]
    for eps in (1.e-3,1.e-4,1.e-5):
        measured=(p.objective(q+eps*direction)-p.objective(q-eps*direction))/(2*eps)
        fd.append(dict(epsilon=eps,predicted=predicted,observed=measured,error=abs(predicted-measured)))
    assert min(a["error"] for a in fd)<1.e-8
    # An exactly diagonal collision Fourier mode and the full Strang polynomial.
    coords=np.arange(p.nside); k1,k2=1,2
    mode=np.exp(2j*np.pi*(k1*coords[:,None]+k2*coords[None,:])/p.nside).ravel()
    symbol=sum(2*w*(np.cos(2*np.pi*(k1*j1+k2*j2)/p.nside)-1)
        for w,(j1,j2) in zip(p.pair_weight,p.data["offsets"]))
    constant=np.ones_like(q)
    fmode=np.tile(mode.real,(p.nx,1))
    ft,_=p.forward(constant,fmode)
    expected=(1+p.ds*symbol)**(p.nsub*p.nt)*fmode
    fourier_error=float(np.max(np.abs(ft-expected))); assert fourier_error<1.e-10
    # Coupled x-Fourier block: exact dense exponential of the SAME spatially
    # discretized constant-row generator, versus time-split Euler collisions.
    collision_matrix=np.zeros((p.nv,p.nv))
    ids=np.arange(p.nv)
    for j,w in enumerate(p.pair_weight):
        np.add.at(collision_matrix,(ids,p.data["plus"][j]),w)
        np.add.at(collision_matrix,(ids,p.data["minus"][j]),w)
        collision_matrix[ids,ids]-=2*w
    block=collision_matrix+np.diag(p.transport_generator[1])
    exact_v=expm(p.horizon*block)@mode
    xphase=np.exp(2j*np.pi*p.x/p.xperiod)
    exact_full=np.real(xphase[:,None]*exact_v[None,:])
    initial_full=np.real(xphase[:,None]*mode[None,:])
    split_refinement=[]
    for steps in (8,16,32):
        pp=Probe(nx=8,nside=8,contrast=3,steps=steps,blocks=2,horizon=.15,aliases=16)
        ff,_=pp.forward(np.ones_like(pp.control()),initial_full)
        split_refinement.append(dict(steps=steps,collision_dt=pp.ds,
            maximum_error=float(np.max(np.abs(ff-exact_full)))))
    assert split_refinement[-1]["maximum_error"]<split_refinement[0]["maximum_error"]
    # Full-plane Cauchy symbol is -2*pi*|xi|; lambda=1/2 gives -pi*|xi|.
    continuum_symbols=[]
    for ns in (8,16,32):
        dd=mark_data(ns,2.,32)
        row=[]
        for kk1,kk2 in ((1,0),(1,1),(2,0)):
            discrete=sum(2*w*(np.cos(2*np.pi*(kk1*j1+kk2*j2)/ns)-1)
                for w,(j1,j2) in zip(dd["weights"],dd["offsets"]))
            exact=-np.pi*np.hypot(2*np.pi*kk1/4,2*np.pi*kk2/4)
            row.append(dict(mode=[kk1,kk2],discrete=float(discrete),continuum=float(exact),
                absolute_error=float(abs(discrete-exact))))
        continuum_symbols.append(dict(nv_per_coordinate=ns,modes=row))
    # Primitive checked against unrelated adaptive quadrature on axis and oblique cells.
    rectangles=[(-.25,.25,.25,.75),(.25,.75,.25,.75),(2.25,2.75,-.25,.25)]
    quadrature=[]
    for a,b,c,d in rectangles:
        actual=float(rectangle_mass(a,b,c,d))
        expected=dblquad(lambda y,x:(x*x+y*y)**(-1.5),a,b,lambda x:c,lambda x:d,epsabs=1.e-10)[0]
        quadrature.append(dict(rectangle=[a,b,c,d],exact=actual,quadrature=expected,error=abs(actual-expected)))
    assert max(z["error"] for z in quadrature)<1.e-9
    data32=mark_data(8,2.,32); data64=mark_data(8,2.,64)
    tail_refinement=dict(l1_16_to_32=float(np.abs(p.data["kernel"]-data32["kernel"]).sum()),
        l1_32_to_64=float(np.abs(data32["kernel"]-data64["kernel"]).sum()))
    result=dict(metadata=p.metadata(),adjoint_error=adjoint_error,ones_error=ones_error,
        mass_error=mass_error,minimum_adjoint=positive.min(),native_numpy_error=native_error,
        gradient_checks=fd,metrics=metrics,fourier_error=fourier_error,
        coupled_fourier_time_refinement=split_refinement,
        constant_row_spatial_symbol_refinement=continuum_symbols,
        cell_quadrature=quadrature,tail_refinement=tail_refinement,
        code_sha256=CODE_SHA256,scope="finite-grid verification; no continuum estimate")
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result),flush=True)


def main(args):
    if args.verify: return verify(args.output)
    start=time.monotonic(); batch=[]
    patterns=PATTERNS if args.pattern=="all" else (args.pattern,)
    for j,pattern in enumerate(patterns):
        p=Probe(nx=args.nx,nside=args.nv,contrast=args.contrast,steps=args.steps,
            blocks=args.blocks,aliases=args.aliases)
        q=row_seed(p,args.seed+j); f0=initial_pattern(p,pattern)
        p.fixed_initial=f0
        if p.objective(q)<0: f0=1-f0
        prefix=Path(args.output)
        fixed=prefix.with_name(prefix.name+"_"+pattern+"_fixed.json")
        released=prefix.with_name(prefix.name+"_"+pattern+"_released.json")
        q,rr0=optimize(p,q,f0,fixed,args.phase_seconds,args.iterations)
        q,rr1=optimize(p,q,None,released,args.phase_seconds,args.iterations)
        batch.append(dict(pattern=pattern,fixed=str(fixed),released=str(released),
            fixed_value=rr0["history"][-1]["objective"],released_value=rr1["history"][-1]["objective"],
            released_geometry=rr1["geometry"]))
        prefix.with_name(prefix.name+"_batch.json").write_text(json.dumps(dict(
            runs=batch,arguments=vars(args),elapsed_seconds=time.monotonic()-start,
            code_sha256=CODE_SHA256,final=j==len(patterns)-1),indent=2)+"\n")


if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--verify",action="store_true")
    ap.add_argument("--nx",type=int,default=32); ap.add_argument("--nv",type=int,default=16)
    ap.add_argument("--steps",type=int,default=128); ap.add_argument("--blocks",type=int,default=8)
    ap.add_argument("--contrast",type=float,default=10); ap.add_argument("--aliases",type=int,default=32)
    ap.add_argument("--pattern",choices=("all",)+PATTERNS,default="all")
    ap.add_argument("--seed",type=int,default=8600); ap.add_argument("--phase-seconds",type=float,default=240)
    ap.add_argument("--iterations",type=int,default=100); ap.add_argument("--output",required=True)
    main(ap.parse_args())
