"""Finite Fourier diagnostic for MHP physical transport; no theorem claim."""
import numpy as np
from itertools import product

def probe(seed=42, trials=2000, ngrid=64, k=2, sigma=1.5, epsilon=0.05):
 rng=np.random.default_rng(seed)
 v=np.array([-2.,-1.,0.,1.,2.])
 n=len(v); groups=np.array(list(product(range(n),repeat=k)))
 u=v[groups]; sums=u.sum(axis=1); squares=(u*u).sum(axis=1)
 N=2*k
 R2=squares[:,None]+squares[None,:]-(sums[:,None]+sums[None,:])**2/N
 G=(sums[:,None]-sums[None,:])/(2*k)*np.maximum(epsilon**2+R2,1e-30)**((sigma-2)/2)
 a=2*np.pi*np.arange(ngrid)/ngrid
 freq=np.fft.fftfreq(ngrid,1/ngrid)
 _,_,vt=np.linalg.svd(np.stack([np.ones(n),v])); B=vt[2:].T
 best=(-np.inf,None)
 for trial in range(trials):
  p0=rng.dirichlet(np.ones(n)*2)
  # Symmetrize so the homogeneous posterior has zero mean.
  p0=(p0+p0[::-1])/2
  amps=rng.normal(size=(n-2,6)); mu=B@amps
  modes=np.array([np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a),np.cos(3*a),np.sin(3*a)])
  var=mu@modes
  scale=.98*np.min(p0[:,None]/np.maximum(-var,1e-30))
  p=p0[:,None]+scale*var
  dp=np.fft.ifft(1j*freq*np.fft.fft(p,axis=1),axis=1).real
  pdot=-v[:,None]*dp
  q=np.prod(p[groups],axis=1)
  qdot=np.zeros_like(q)
  for j in range(k):
   term=pdot[groups[:,j]].copy()
   for ell in range(k):
    if ell!=j: term*=p[groups[:,ell]]
   qdot+=term
  Hq=np.fft.ifft(-1j*np.sign(freq)*np.fft.fft(q,axis=1),axis=1).real
  deriv=2*np.mean(np.sum(qdot*(G@Hq),axis=0))
  if deriv>best[0]: best=(deriv,dict(p0=p0.tolist(),scale=float(scale),mu=mu.tolist()))
 return dict(seed=seed,trials=trials,ngrid=ngrid,k=k,sigma=sigma,epsilon=epsilon,best_derivative=float(best[0]),best=best[1])
if __name__=='__main__':
 import json
 results=[probe(trials=500,k=k,sigma=sigma) for k in [1,2,3] for sigma in [.5,1.5]]
 print(json.dumps(results,indent=2))
 open('mass_hilbert_nonlinear_probe_output_20261025c.json','w').write(json.dumps(results,indent=2)+'\n')
