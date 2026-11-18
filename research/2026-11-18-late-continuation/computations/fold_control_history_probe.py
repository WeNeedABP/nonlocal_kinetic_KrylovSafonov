"""A finite-grid fold-control history diagnostic, not a PDE certificate.

The x and v grids are periodic. Velocity-tail weights include every periodic
alias, but the unresolved small core uses a nearest-neighbor Hessian proxy.
Transport uses positive linear interpolation. The control chooses the lower
rate for a paired increment pointing toward the middle of [0,1], and the
upper rate for an increment pointing toward the nearer endpoint. This is a
genuine finite-state explicit convex update, not an asserted approximation
theorem for the unrestricted kinetic PDE. Periodic v transport is artificial.
"""
from __future__ import annotations
import argparse,json,math,time
from pathlib import Path
import numpy as np
import mpmath as mp

def weights(nv:int, dv:float, sigma:float):
    """Positive-mark cell integrals, folded by periodicity, plus the core."""
    mp.mp.dps=40
    sig=mp.mpf(str(sigma)); nn=mp.mpf(nv); dd=mp.mpf(str(dv))
    def ray(j):
        a=(mp.mpf(j)-mp.mpf('.5'))/nn
        b=(mp.mpf(j)+mp.mpf('.5'))/nn
        if sigma==1.0:
            return (dd*nn)**(-1)*(mp.digamma(b)-mp.digamma(a))
        return (dd*nn)**(-sig)*(mp.zeta(sig,a)-mp.zeta(sig,b))/sig
    out=[]
    for j in range(1,nv//2+1):
        z=ray(j)
        if j<nv//2:z+=ray(nv-j)
        out.append(float(z))
    # Integral_0^(dv/2) w^(1-sigma) dw times delta_1^2/dv^2.
    out[0]+=(dv/2)**(2-sigma)/((2-sigma)*dv**2)
    out=np.asarray(out)
    assert np.all(np.isfinite(out)) and np.all(out>0)
    return out

def run(nx,nv,sigma,lower,upper,horizon,mode,cfl):
    assert nx%2==0 and nv%2==0 and nx%(2*mode)==0
    V=4.; dx=2./nx; dv=2*V/nv
    x=np.arange(nx)*dx-1.; v=np.arange(nv)*dv-V
    w=weights(nv,dv,sigma)
    maxrate=2*upper*w.sum()
    nt=max(16,8*math.ceil(horizon*maxrate/(8*cfl)));dt=horizon/nt
    shift=v*dt/dx; ishift=np.floor(shift).astype(int);frac=shift-ishift
    cols=np.arange(nx)[None,:]; rows=np.arange(nv)[:,None]
    ix0=(cols+ishift[:,None])%nx;ix1=(ix0+1)%nx
    def transport(a):return (1-frac[:,None])*a[rows,ix0]+frac[:,None]*a[rows,ix1]
    init=.5+.49*np.sin(math.pi*mode*x)
    u=np.broadcast_to(init,(nv,nx)).copy(); adv=u.copy()
    records=[];bad_range=0.;symmetry=0.;tstart=time.monotonic()
    mask=abs(v)<=1.+1e-12
    def record(k):
        z=u[mask]; az=adv[mask]
        # Norms are explicitly discrete; no continuum norm is inferred.
        return {'time':k*dt,'global_min':float(u.min()),'global_max':float(u.max()),
                'interior_oscillation':float(z.max()-z.min()),
                'interior_rms':float(np.sqrt(np.mean((z-.5)**2))),
                'advection_only_interior_rms':float(np.sqrt(np.mean((az-.5)**2))),
                'center_velocity_oscillation':float(np.ptp(u[nv//2])),
                'mean':float(u.mean()),
                'maximum_x_slope_discrete':float(np.max(abs(np.roll(z,-1,axis=1)-z))/dx)}
    records.append(record(0))
    for k in range(1,nt+1):
        base=transport(u);sgn=np.where(base<=.5,1.,-1.)
        gen=np.zeros_like(base)
        for j,rate in enumerate(w,1):
            paired=np.roll(base,j,axis=0)+np.roll(base,-j,axis=0)-2*base
            coeff=np.where(sgn*paired>=0,lower,upper)
            gen+=rate*coeff*paired
        u=base+dt*gen
        adv=transport(adv)
        bad_range=max(bad_range,float(max(0.,.01-u.min(),u.max()-.99)))
        symmetry=max(symmetry,float(np.max(abs(u+np.roll(u,nx//(2*mode),axis=1)-1))))
        if k%(nt//8)==0:records.append(record(k))
        if bad_range>1e-10 or not np.all(np.isfinite(u)):
            raise ArithmeticError('convex-update check failed')
    return {'nx':nx,'nv':nv,'sigma':sigma,'lower':lower,'upper':upper,'horizon':horizon,
            'mode':mode,'velocity_period':2*V,'time_steps':nt,'dt':dt,'cfl':float(dt*maxrate),
            'velocity_resolution_in_kinetic_units':dv*(math.pi*mode)**(1/(1+sigma)),
            'checks':{'range_violation':bad_range,'half_wave_complement_error':symmetry,
                      'minimum_weight':float(w.min()),'tail_aliases':'all, via Hurwitz difference'},
            'records':records,'elapsed_seconds':time.monotonic()-tstart}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--grids',nargs='+',default=['128x64','256x128'])
    p.add_argument('--sigmas',type=float,nargs='+',default=[1.])
    p.add_argument('--lowers',type=float,nargs='+',default=[1.,.1,.01,.001])
    p.add_argument('--horizon',type=float,default=2.)
    p.add_argument('--mode',type=int,default=4)
    p.add_argument('--cfl',type=float,default=.6)
    p.add_argument('--out',required=True)
    a=p.parse_args();output={'scope':__doc__,'runs':[]}
    for grid in a.grids:
      nx,nv=map(int,grid.split('x'))
      for sigma in a.sigmas:
       for lower in a.lowers:
        r=run(nx,nv,sigma,lower,1.,a.horizon,a.mode,a.cfl);output['runs'].append(r)
        Path(a.out).write_text(json.dumps(output,indent=2)+'\n')
        print(json.dumps({k:r[k] for k in ['nx','nv','sigma','lower','time_steps','elapsed_seconds']}|
                         {'final_oscillation':r['records'][-1]['interior_oscillation'],
                          'final_rms':r['records'][-1]['interior_rms']}),flush=True)

if __name__=='__main__':main()
