"""Greedy slow-motion kinetic OU extremal flow: finite-grid diagnostic only.

At every node choose the even radial coefficient in [lambda,Lambda] for
which the actual generator value is closest to zero.  Explicit Euler is
run under a monotonicity CFL bound.  Positive amplitude normalization is
algebraically separated from the physical amplitude (the operator is
positively homogeneous).  No optimality over time or continuum theorem
is asserted.
"""
from pathlib import Path
import argparse,json,time
import numpy as np


def run(n=25,extent=3.,sigma=1.,lam=1.,cap=10.,horizon=40.,cfl=.6):
    if n<5 or extent<=0 or not 0<sigma<2 or not 0<lam<=cap or horizon<=0 or not 0<cfl<=1:
        raise ValueError('Invalid grid, stable-order, ellipticity, horizon, or CFL parameter')
    wall=time.monotonic();grid=np.linspace(-extent,extent,n);h=grid[1]-grid[0]
    x=grid[1:-1];v=x.copy();m=n-2;X=x[:,None];V=v[None,:]
    bx=-((1+sigma)/sigma*X+V);bv=np.broadcast_to(-V/sigma,(m,m))
    rx=abs(bx)/h;rv=abs(bv)/h
    steps=np.arange(1,n-1);lo=(steps-.5)*h;hi=(steps+.5)*h
    w=(lo**(-sigma)-hi**(-sigma))/sigma
    w[0]+=(h/2)**(2-sigma)/((2-sigma)*h*h)
    tail=((n-1.5)*h)**(-sigma)/sigma
    vp=np.arange(m)[None,:]+steps[:,None];vm=np.arange(m)[None,:]-steps[:,None]
    plus=np.clip(vp,0,m-1);minus=np.clip(vm,0,m-1)
    validp=(vp<m)[None,:,:];validm=(vm>=0)[None,:,:]
    weights=w[None,:,None]
    dt0=cfl/(float(np.max(rx+rv))+2*cap*(sum(w)+tail))
    count=int(np.ceil(horizon/dt0));dt=horizon/count
    def interval(u):
      padx=np.pad(u,((1,1),(0,0)));padv=np.pad(u,((0,0),(1,1)))
      drift=rx*(np.where(bx>=0,padx[2:],padx[:-2])-u)
      drift+=rv*(np.where(bv>=0,padv[:,2:],padv[:,:-2])-u)
      delta=u[:,plus]*validp+u[:,minus]*validm-2*u[:,None,:]
      signed=np.sum(weights*delta,axis=1)-2*tail*u
      absolute=np.sum(weights*abs(delta),axis=1)+2*tail*abs(u)
      middle=drift+(lam+cap)/2*signed
      half=(cap-lam)/2*absolute
      return middle-half,middle+half
    u=np.tanh(2*X)*np.exp(-V*V/(extent/2)**2);u/=abs(u).max()
    logamp=0.;records=[];next_time=0.;sample_interval=max(.5,horizon/80)
    local=(abs(X)<=1)&(abs(V)<=1)
    previous_u=u.copy();previous_t=0.
    for it in range(count+1):
      t=it*dt
      if t+1e-12>=next_time or it==count:
        lo,hi=interval(u)
        recent_gamma=0. if not records else -(logamp-records[-1]['log_amplitude'])/(t-records[-1]['time'])
        current_derivative=np.where(lo>0,lo,np.where(hi<0,hi,0.))
        maximizing=abs(u)>=1-1e-12
        generator_gamma=-float(np.max(np.sign(u[maximizing])*current_derivative[maximizing]))
        eigenres=np.maximum(lo+generator_gamma*u,np.maximum(-hi-generator_gamma*u,0.))
        records.append({'time':t,'log_amplitude':float(logamp),'recent_decay_rate':float(recent_gamma),
          'normalized_local_oscillation':float(np.ptp(u[local])),
          'normalized_shape_change':float(abs(u-previous_u).max()),
          'instantaneous_generator_decay_rate':generator_gamma,
          'generator_eigen_sandwich_residual':float(eigenres.max()),
          'greedy_eigen_residual':float(abs(current_derivative+generator_gamma*u).max()),
          'max_location':[float(x[np.unravel_index(abs(u).argmax(),u.shape)[0]]),float(v[np.unravel_index(abs(u).argmax(),u.shape)[1]])]})
        previous_u=u.copy();previous_t=t;next_time+=sample_interval
      if it==count:break
      lo,hi=interval(u)
      derivative=np.where(lo>0,lo,np.where(hi<0,hi,0.))
      new=u+dt*derivative;amplitude=float(abs(new).max())
      if amplitude>1+1e-10:raise RuntimeError('CFL maximum principle failed')
      if amplitude<=0:raise RuntimeError('Zero amplitude')
      logamp+=np.log(amplitude);u=new/amplitude
    cut=max(0,min(len(records)*3//4,len(records)-2))
    late=np.polyfit([r['time'] for r in records[cut:]],[r['log_amplitude'] for r in records[cut:]],1)
    report={'parameters':dict(n=n,extent=extent,sigma=sigma,lambda_=lam,Lambda=cap,horizon=horizon,cfl=cfl),
      'dt':dt,'steps':count,'late_decay_rate':float(-late[0]),'records':records,
      'elapsed_seconds':time.monotonic()-wall,
      'scope':'Finite-grid floating point greedy-control diagnostic. No continuum estimate, globally optimal control, or target counterexample is certified.'}
    return report,u


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=25);p.add_argument('--extent',type=float,default=3.);p.add_argument('--sigma',type=float,default=1.);p.add_argument('--lam',type=float,default=1.);p.add_argument('--cap',type=float,default=10.);p.add_argument('--horizon',type=float,default=40.);p.add_argument('--cfl',type=float,default=.6);p.add_argument('--output',required=True)
    a=vars(p.parse_args());out=Path(a.pop('output'));report,u=run(**a)
    out.write_text(json.dumps(report,indent=2)+'\n');np.save(out.with_suffix('.npy'),u)
    print(json.dumps({k:v for k,v in report.items() if k!='records'},indent=2));print(json.dumps(report['records'][-1]))
