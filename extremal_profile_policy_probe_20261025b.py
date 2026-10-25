"""Finite-state diagnostic for time-dependent kinetic extremal profiles.

This is NOT a continuum or rigorous-numerics certificate.  For a monotone
finite-state OU/jump generator, alternate exact row-wise kernel selection
and a linear-program minimization of the maximum residual, keeping two
interior values fixed at +/-1.  Every accepted policy remains increment-even
on the radial grid, with fixed ellipticity interval.  Exterior values are 0.
"""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import linprog


def build(nq=8, n=13, extent=3., period=4., sigma=1.):
    if nq<1 or n<5 or extent<=0 or period<=0 or not 0<sigma<2:
        raise ValueError('Require nq>=1, n>=5, positive extent/period, 0<sigma<2')
    x=np.linspace(-extent,extent,n); v=x.copy(); h=x[1]-x[0]
    ni=n-2; shape=(nq,ni,ni); count=int(np.prod(shape))
    ix=np.arange(count).reshape(shape)
    qrate=nq/period if nq>1 else 0.
    rows=[]; cols=[]; vals=[]; diag=np.zeros(count)
    def add(row,col,rate):
        diag[row]-=rate
        if col is not None: rows.append(row); cols.append(col); vals.append(rate)
    for iq in range(nq):
      for j in range(ni):
       for k in range(ni):
        row=int(ix[iq,j,k]); X=x[j+1]; V=v[k+1]
        if nq>1: add(row,int(ix[(iq-1)%nq,j,k]),qrate)
        bx=-((1+sigma)/sigma*X+V); bv=-V/sigma
        jj=j+int(np.sign(bx)); kk=k+int(np.sign(bv))
        if bx: add(row,int(ix[iq,jj,k]) if 0<=jj<ni else None,abs(bx)/h)
        if bv: add(row,int(ix[iq,j,kk]) if 0<=kk<ni else None,abs(bv)/h)
    rows.extend(range(count));cols.extend(range(count));vals.extend(diag)
    drift=sparse.csr_matrix((vals,(rows,cols)),shape=(count,count))
    # Symmetric radial cell quadrature, plus the local subgrid second moment.
    # Each D matrix is u(v+r)+u(v-r)-2u(v), with zero exterior values.
    jumps=[]; weights=[]
    for step in range(1,n-1):
      rr=[];cc=[];dd=[]
      for iq in range(nq):
       for j in range(ni):
        for k in range(ni):
         row=int(ix[iq,j,k]);rr.append(row);cc.append(row);dd.append(-2.)
         for sign in [-1,1]:
          kk=k+sign*step
          if 0<=kk<ni:rr.append(row);cc.append(int(ix[iq,j,kk]));dd.append(1.)
      jumps.append(sparse.csr_matrix((dd,(rr,cc)),shape=(count,count)))
      lo=(step-.5)*h;hi=(step+.5)*h
      w=(lo**(-sigma)-hi**(-sigma))/sigma
      if step==1: w+=(h/2)**(2-sigma)/((2-sigma)*h*h)
      weights.append(w)
    jumps.append(-2*sparse.eye(count,format='csr'))
    weights.append(((n-1.5)*h)**(-sigma)/sigma)
    jplus=int(np.argmin(abs(x[1:-1]-.5))); jminus=int(np.argmin(abs(x[1:-1]+.5)))
    kv=int(np.argmin(abs(v[1:-1])))
    if jplus==jminus:
        raise ValueError('Grid merges the positive and negative anchors')
    anchors={int(ix[0,jplus,kv]):1.,int(ix[0,jminus,kv]):-1.}
    return drift,jumps,np.asarray(weights),anchors,shape,x[1:-1],v[1:-1]


def choose_policy(u,drift,jumps,w,lam,cap):
    d=np.stack([D@u for D in jumps]); center=(lam+cap)/2
    radius=(cap-lam)/2
    transport=drift@u
    middle=transport+center*np.sum(w[:,None]*d,axis=0)
    half=radius*np.sum(w[:,None]*abs(d),axis=0)
    theta=np.clip(-middle/np.maximum(half,1e-300),-1,1)
    k=center+radius*np.sign(d)*theta[None,:]
    lower=middle-half;upper=middle+half
    residual=np.maximum(lower,np.maximum(-upper,0.))
    return k,residual


def run(nq,n,extent,period,sigma,lam,cap,iterations,seed):
    if not 0<lam<=cap or iterations<1:
        raise ValueError('Require 0<lambda<=Lambda and iterations>=1')
    start=time.monotonic()
    drift,jumps,w,anchors,shape,x,v=build(nq,n,extent,period,sigma)
    count=drift.shape[0]; rng=np.random.default_rng(seed)
    # A spatial transition plus a small genuinely time-varying initialization.
    X=x[None,:,None];V=v[None,None,:];Q=np.arange(nq)[:,None,None]/max(nq,1)
    u=np.broadcast_to(np.tanh(2*X)*np.exp(-V*V/4),shape).copy()
    if nq>1:u+=.12*np.sin(2*np.pi*Q)*np.sin(X+V)
    u+=.02*rng.normal(size=shape);u=np.clip(u,-1,1).ravel()
    for i,val in anchors.items():u[i]=val
    history=[];last_e=None
    bounds=[(-1.,1.)]*count+[(0.,None)]
    for i,val in anchors.items():bounds[i]=(val,val)
    for it in range(iterations):
      k,before=choose_policy(u,drift,jumps,w,lam,cap)
      A=drift.copy()
      for ell,D in enumerate(jumps): A=A+sparse.diags(k[ell]*w[ell])@D
      minus_e=-sparse.csr_matrix(np.ones((count,1)))
      constraints=sparse.vstack([sparse.hstack([A,minus_e]),sparse.hstack([-A,minus_e])],format='csr')
      c=np.zeros(count+1);c[-1]=1
      result=linprog(c,A_ub=constraints,b_ub=np.zeros(2*count),bounds=bounds,method='highs',options={'time_limit':120})
      if not result.success:
        history.append({'iteration':it,'status':result.message});break
      u=result.x[:-1]; policy_e=float(result.x[-1])
      k,after=choose_policy(u,drift,jumps,w,lam,cap)
      best_e=float(after.max())
      history.append({'iteration':it,'policy_lp_residual':policy_e,'reselected_extremal_residual':best_e,'temporal_range':float(np.ptp(u.reshape(shape),axis=0).max())})
      if last_e is not None and abs(last_e-best_e)<=1e-8*max(1,best_e):break
      last_e=best_e
    return {'parameters':dict(nq=nq,n=n,extent=extent,period=period,sigma=sigma,lambda_=lam,Lambda=cap,iterations=iterations,seed=seed), 'unknowns':count,'anchors':{str(i):val for i,val in anchors.items()},'history':history,'elapsed_seconds':time.monotonic()-start,'scope':'Floating point finite-state diagnostic. No continuum residual, fixed-kernel limiting profile, or counterexample is certified.'},u.reshape(shape)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--nq',type=int,default=8);p.add_argument('--n',type=int,default=13);p.add_argument('--extent',type=float,default=3.);p.add_argument('--period',type=float,default=4.);p.add_argument('--sigma',type=float,default=1.);p.add_argument('--lam',type=float,default=1.);p.add_argument('--cap',type=float,default=10.);p.add_argument('--iterations',type=int,default=20);p.add_argument('--seed',type=int,default=0);p.add_argument('--output',required=True)
    args=vars(p.parse_args());out=Path(args.pop('output'))
    report,u=run(**args);out.write_text(json.dumps(report,indent=2)+'\n');np.save(out.with_suffix('.npy'),u)
    print(json.dumps(report,indent=2))
