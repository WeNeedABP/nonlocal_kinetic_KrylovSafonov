import numpy as np, json
from itertools import product
from scipy.optimize import minimize

def run(seed=201,trials=25,nx=128,sigma=1.5,eps=.05):
 rng=np.random.default_rng(seed); v=np.array([-3.,-1.,0.,1.,3.]);n=len(v);k=2
 ex=[np.eye(n)[2]]
 for i in [0,1]:
  for j in [3,4]:
   p=np.zeros(n);p[i]=v[j]/(v[j]-v[i]);p[j]=-v[i]/(v[j]-v[i]);ex.append(p)
 ex=np.array(ex);ng=len(ex);groups=np.array(list(product(range(n),repeat=k)));u=v[groups]
 ss=u.sum(axis=1);qq=(u*u).sum(axis=1);R2=qq[:,None]+qq[None,:]-(ss[:,None]+ss[None,:])**2/(2*k)
 G=(ss[:,None]-ss[None,:])/(2*k)*(eps**2+R2)**((sigma-2)/2)
 a=2*np.pi*np.arange(nx)/nx;freq=np.fft.fftfreq(nx,1/nx)
 modes=np.array([np.ones(nx)]+[g(j*a) for j in range(1,4) for g in [np.cos,np.sin]])
 def H(x):return np.fft.ifft(-1j*np.sign(freq)*np.fft.fft(x,axis=1),axis=1).real
 def der(x):return np.fft.ifft(1j*freq*np.fft.fft(x,axis=1),axis=1).real
 def fun(c):
  logits=c.reshape(ng,-1)@modes;logits-=logits.max(axis=0);w=np.exp(logits);w/=w.sum(axis=0)
  p=ex.T@w;dp=der(p);i,j=groups[:,0],groups[:,1]
  q=p[i]*p[j];qd=-v[i,None]*dp[i]*p[j]-v[j,None]*dp[j]*p[i]
  Y=G@H(q);Z=G@H(qd);value=2*np.sum(qd*Y)/nx
  gp=np.zeros_like(p)
  # differentiation of q, qd at each of the two factors
  for ell,other in [(i,j),(j,i)]:
   term=2*(p[other]*Z-v[other,None]*dp[other]*Y+v[ell,None]*der(p[other]*Y))/nx
   np.add.at(gp,ell,term)
  gw=ex@gp;gl=w*(gw-np.sum(w*gw,axis=0));gc=gl@modes.T
  return -value,-gc.ravel()
 best=(-1e99,None);checks=[]
 c=rng.normal(size=ng*len(modes))
 f,g=fun(c)
 for ii in range(3):
  e=np.zeros_like(c);e[ii]=1e-6
  checks.append((g[ii],(fun(c+e)[0]-fun(c-e)[0])/2e-6))
 for trial in range(trials):
  c=rng.normal(size=ng*len(modes))*rng.uniform(.5,6)
  res=minimize(fun,c,jac=True,method='L-BFGS-B',bounds=[(-12,12)]*len(c),options={'maxiter':300,'ftol':1e-12,'gtol':1e-9})
  val=-res.fun
  if val>best[0]:best=(float(val),res.x.tolist())
 return dict(seed=seed,trials=trials,nx=nx,sigma=sigma,epsilon=eps,gradient_checks=checks,best_derivative=best[0],coeff=best[1])
if __name__=='__main__':
 out=[run(sigma=s) for s in [.5,1.5]]
 open('mass_hilbert_optimized_output_20261025c.json','w').write(json.dumps(out,indent=2)+'\n')
 print([(r['sigma'],r['best_derivative'],r['gradient_checks']) for r in out])
