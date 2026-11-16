"""Fixed-gap, full-tail killed natural-row receiving-energy diagnostic.

This is an explicit finite-grid diagnostic, not an analytic counterexample.
The physical velocity row has q even in w, lambda<=q<=Lambda, g(v)=(1+v^2)^(-(1+sigma)/2).
Its natural row is q*g(v+w)/g(v). Actual jumps leaving [-R,R] kill to a
cemetery of signed reward zero; the tail is integrated, never discarded.
The genuine native postexit continuation is NOT supplied by this diagnostic.
A monotone discrete transport adds mesh-dependent x noise; every such
approximation and the forward/backward duality checks are reported.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "2")
import argparse, ctypes, json, math, pathlib, subprocess, time
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

HERE=pathlib.Path(__file__).resolve().parent
BUILD=pathlib.Path("/workspace/scratch/7fa305d9bc66/challenge_harmonic_diagnostic_build")
BUILD.mkdir(exist_ok=True)
SRC=HERE/"challenge_kinetic_harmonic_diagnostic_kernel.cpp"
LIB=BUILD/"kernel.so"
if not LIB.exists() or LIB.stat().st_mtime<SRC.stat().st_mtime:
    subprocess.run(["g++","-O3","-fPIC","-shared","-fopenmp",str(SRC),"-o",str(LIB)],check=True)
lib=ctypes.CDLL(str(LIB))
D=np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
P=np.ctypeslib.ndpointer(dtype=np.uint8, flags="C_CONTIGUOUS")
lib.residual_policy.argtypes=[D,D,D,P,ctypes.c_int,ctypes.c_int,ctypes.c_int]
lib.residual_apply.argtypes=[D,D,D,D,P,D,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_int]

def run_case(nv=65,nx=256,sigma=1.5,lam=1.,upper=16.,R=4.,gap=.5,
             source=.125,macro=.01,mode=1,control_radius=1.,transport="linear"):
    started=time.monotonic()
    assert nv%2==1 and transport in ("linear","spectral")
    dv=2*R/(nv-1)
    v=np.arange(nv,dtype=float)*dv-R
    x=2*np.pi*np.arange(nx)/nx
    dx=2*np.pi/nx
    exponent=1+sigma
    ground=lambda y:(1+y*y)**(-exponent/2)
    gv=ground(v)
    norm=math.sqrt(math.pi)*gamma(exponent-.5)/gamma(exponent)
    eta=gv*gv/norm
    # Full positive/negative mark quadrature, plus the integral over its tail.
    M=int(math.ceil(2*R/dv))+2
    wm=dv*np.arange(1,M+1)
    ww=(np.power(wm-dv/2,-sigma)-np.power(wm+dv/2,-sigma))/sigma
    # Positive monotone second-order replacement of 0<|w|<dv/2.
    ww[0]+=(dv/2)**(2-sigma)/((2-sigma)*dv*dv)
    rp=np.ascontiguousarray(ground(v[None,:]+wm[:,None])/gv[None,:])
    rm=np.ascontiguousarray(ground(v[None,:]-wm[:,None])/gv[None,:])
    outer=wm[-1]+dv/2
    tail=np.array([quad(lambda w:(ground(z+w)+ground(z-w))/ground(z)*w**(-1-sigma),
                        outer,np.inf,epsabs=1e-11,epsrel=1e-9,limit=150)[0] for z in v])
    B=np.zeros((nv,nv),dtype=float)
    for m in range(1,M+1):
        w=ww[m-1]
        B[np.arange(nv),np.arange(nv)]-=lam*w*(rp[m-1]+rm[m-1])
        j=np.arange(nv-m)
        if len(j):
            B[j,j+m]+=lam*w*rp[m-1,j]
            B[j+m,j]+=lam*w*rm[m-1,j+m]
    B[np.arange(nv),np.arange(nv)]-=lam*tail
    nm=min(M,int(math.floor(control_radius/dv+1e-10)))
    if upper==lam:nm=0
    rp0=np.ascontiguousarray(rp[:nm]);rm0=np.ascontiguousarray(rm[:nm])
    ww0=np.ascontiguousarray(ww[:nm])
    contrast=upper-lam
    maxrate=float(np.max(-np.diag(B)+contrast*np.sum(ww0[:,None]*(rp0+rm0),axis=0)))
    blocks=int(math.ceil(gap/macro))
    macro=gap/blocks
    sub=int(math.ceil(macro*maxrate/.7))
    dt=macro/sub
    offsets=v*(dt/2)/dx
    shift=np.floor(offsets).astype(np.int64)
    frac=offsets-shift
    grid=np.arange(nx)[None,:]
    idx0=(grid+shift[:,None])%nx;idx1=(idx0+1)%nx
    idx0a=(grid-shift[:,None])%nx;idx1a=(idx0a-1)%nx
    phase=np.exp(1j*np.fft.fftfreq(nx,1/nx)[None,:]*v[:,None]*(dt/2))
    def advect(f,adjoint=False):
        if transport=="spectral":
            return np.ascontiguousarray(np.fft.ifft(np.fft.fft(f,axis=1)*
                   (phase.conjugate() if adjoint else phase),axis=1).real)
        ia,ib=(idx0a,idx1a) if adjoint else (idx0,idx1)
        return np.ascontiguousarray((1-frac[:,None])*np.take_along_axis(f,ia,axis=1)
                                 +frac[:,None]*np.take_along_axis(f,ib,axis=1))
    def make_policy(f):
        pp=np.empty((nm,nv,nx),dtype=np.uint8)
        if nm:lib.residual_policy(np.ascontiguousarray(f),rp0,rm0,pp,nv,nx,nm)
        return pp
    def apply(f,pp,adjoint=False):
        f=np.ascontiguousarray(f)
        out=np.ascontiguousarray((B.T if adjoint else B)@f)
        if nm:
            extra=np.empty_like(f)
            lib.residual_apply(f,rp0,rm0,ww0,pp,extra,nv,nx,nm,contrast,int(adjoint))
            out+=extra
        return out
    def one_step(f,pp,adjoint=False):
        z=advect(f,adjoint)
        z1=z+dt*apply(z,pp,adjoint)
        z=.5*z+.5*(z1+dt*apply(z1,pp,adjoint))
        return advect(z,adjoint)
    # The terminal reward is one fixed smooth spatial mode times a velocity
    # cutoff. It is NOT the full native, time-averaged spatial-only reward.
    cutoff=np.exp(-(v/(R*.65))**8)
    f=np.ascontiguousarray(cutoff[:,None]*np.cos(mode*x)[None,:])
    g=f*f
    fs=[f.copy()];gs=[g.copy()];policies=[]
    max_bound=0.;min_var=0.
    for b in range(blocks):
        pp=make_policy(f);policies.append(pp)
        for k in range(sub):
            f=one_step(f,pp);g=one_step(g,pp)
        max_bound=max(max_bound,float(np.max(np.abs(f))-1.))
        min_var=min(min_var,float(np.min(g-f*f)))
        fs.append(f.copy());gs.append(g.copy())
    # Forward parent: one actual common phase law, not a changed source prior.
    # The omitted initial eta tail is cemetery mass, hence contributes zero.
    rho=np.ascontiguousarray(np.repeat((eta*dv/nx)[:,None],nx,axis=1))
    initial_mass=float(rho.sum())
    bracket=float(np.sum(rho*(gs[-1]-fs[-1]**2)))
    expected_reward=float(np.sum(rho*fs[-1]))
    future_energy=0.;source_energy=0.;min_rho=0.
    trace_records=[]
    for b in range(blocks):
        pb=policies[blocks-1-b]
        # Exact current row at the macro left edge, same prescribed policy.
        u=fs[blocks-b]
        gu=apply(u*u,pb)-2*u*apply(u,pb)
        min_rho=min(min_rho,float(rho.min()))
        receiver=(eta*dv)@gu
        marginal=rho.sum(axis=0)
        a=float(np.sum(marginal*receiver))
        ordinary=float(np.sum(rho*gu))
        if b*macro<source-1e-12:
            source_energy+=min(macro,source-b*macro)*a
        future_energy+=macro*ordinary
        vv=gs[blocks-b]-u*u
        recv_var=(eta*dv)@vv
        trace_records.append(dict(t=b*macro, receiving=a, ordinary=ordinary,
                                  max_receiver=float(receiver.max()),
                                  avg_receiver=float(receiver.mean()),
                                  max_ratio=float(np.max(receiver/(recv_var+1e-14))),
                                  parent_mass=float(rho.sum())))
        for k in range(sub):rho=one_step(rho,pb,True)
    dual_reward=float(np.sum(rho*fs[0]))
    elapsed=time.monotonic()-started
    return dict(nv=nv,nx=nx,sigma=sigma,lambda_=lam,Lambda=upper,R=R,gap=gap,
                source_length=source,macro=macro,substeps=sub,dt=dt,dv=dv,dx=dx,
                mode=mode,control_radius=control_radius,transport=transport,
                initial_mass=initial_mass,final_mass=float(rho.sum()),
                product_source_energy=source_energy,ordinary_velocity_energy_leftsum=future_energy,
                future_total_variance=bracket,source_over_future=source_energy/(bracket+1e-30),
                max_instant_ratio=max(t["max_ratio"] for t in trace_records if t["t"]<source),
                initial_max_receiver=trace_records[0]["max_receiver"],
                initial_average_receiver=trace_records[0]["avg_receiver"],
                max_abs_reward_violation=max_bound,minimum_variance=min_var,
                minimum_forward_mass=min_rho,duality_error=dual_reward-expected_reward,
                seconds=elapsed,trace=trace_records)

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--nv",type=int,default=65);ap.add_argument("--nx",type=int,default=256)
    ap.add_argument("--sigma",type=float,default=1.5);ap.add_argument("--upper",type=float,default=16)
    ap.add_argument("--R",type=float,default=4);ap.add_argument("--gap",type=float,default=.5)
    ap.add_argument("--source",type=float,default=.125);ap.add_argument("--macro",type=float,default=.01)
    ap.add_argument("--mode",type=int,default=1);ap.add_argument("--control-radius",type=float,default=1)
    ap.add_argument("--transport",choices=["linear","spectral"],default="linear")
    ap.add_argument("--out",required=True)
    a=ap.parse_args()
    result=run_case(nv=a.nv,nx=a.nx,sigma=a.sigma,upper=a.upper,R=a.R,gap=a.gap,
        source=a.source,macro=a.macro,mode=a.mode,control_radius=a.control_radius,transport=a.transport)
    pathlib.Path(a.out).write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="trace"},indent=2),flush=True)

