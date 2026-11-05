import numpy as np, json
from itertools import product

def run(k,sigma,trials=1000,nx=128,seed=113):
 rng=np.random.default_rng(seed); v=np.array([-3.,-1.,0.,1.,3.]); n=len(v)
 extreme=[np.eye(n)[2]]
 for i in [0,1]:
  for j in [3,4]:
   p=np.zeros(n); p[i]=v[j]/(v[j]-v[i]);p[j]=-v[i]/(v[j]-v[i]);extreme.append(p)
 ex=np.array(extreme)
 groups=np.array(list(product(range(n),repeat=k)));u=v[groups];ss=u.sum(axis=1);qq=(u*u).sum(axis=1)
 R2=qq[:,None]+qq[None,:]-(ss[:,None]+ss[None,:])**2/(2*k)
 G=(ss[:,None]-ss[None,:])/(2*k)*(0.1**2+R2)**((sigma-2)/2)
 a=2*np.pi*np.arange(nx)/nx;freq=np.fft.fftfreq(nx,1/nx)
 modes=np.array([g(j*a) for j in range(1,5) for g in [np.cos,np.sin]])
 best=(-np.inf,None)
 for trial in range(trials):
  coeff=rng.normal(size=(len(ex),len(modes)))*rng.uniform(.1,5)
  logits=coeff@modes;logits-=logits.max(axis=0)
  w=np.exp(logits);w/=w.sum(axis=0)
  p=ex.T@w
  dp=np.fft.ifft(1j*freq*np.fft.fft(p,axis=1),axis=1).real
  pdot=-v[:,None]*dp
  q=np.prod(p[groups],axis=1);qdot=np.zeros_like(q)
  for j in range(k):
   term=pdot[groups[:,j]].copy()
   for ell in range(k):
    if ell!=j:term*=p[groups[:,ell]]
   qdot+=term
  Hq=np.fft.ifft(-1j*np.sign(freq)*np.fft.fft(q,axis=1),axis=1).real
  val=2*np.mean(np.sum(qdot*(G@Hq),axis=0))
  if val>best[0]: best=(val,coeff.tolist())
 return dict(k=k,sigma=sigma,trials=trials,nx=nx,seed=seed,best_derivative=float(best[0]),coeff=best[1])
if __name__=='__main__':
 out=[run(k,s,trials=500) for k in [2,3] for s in [.5,1.5]]
 open('mass_hilbert_extreme_output_20261025c.json','w').write(json.dumps(out,indent=2)+'\n')
 print([(r['k'],r['sigma'],r['best_derivative']) for r in out])
