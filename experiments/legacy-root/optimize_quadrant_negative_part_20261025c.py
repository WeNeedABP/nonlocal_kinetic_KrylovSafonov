"""Finite periodic optimization diagnostic; no universal theorem claim."""
import numpy as np, json
from scipy.optimize import minimize

def run(width=.08,na=64,nv=512,nc=13,seed=510,trials=3,maxiter=150):
 rng=np.random.default_rng(seed);v=(np.arange(nv)-nv//2)*2*np.pi/nv;centers=np.linspace(0,2.4,nc)
 K=[]
 for center in centers:
  z=np.zeros(nv)
  for shift in [-2*np.pi,0,2*np.pi]:
   z+=.5*np.exp(-.5*((v-center+shift)/width)**2)+.5*np.exp(-.5*((v+center+shift)/width)**2)
  K.append(z/z.sum())
 K=np.array(K)
 n=np.fft.fftfreq(na,1/na)[:,None];xi=np.fft.fftfreq(nv,1/nv)[None,:];dv=2*np.pi/nv;da=2*np.pi/na
 symbol=np.where(n*xi<0,2/np.maximum(np.abs(xi),1),0)
 def T(p):return np.fft.ifft2(symbol*np.fft.fft2(p)).real/dv
 def fg(flat):
  l=flat.reshape(na,nc);l=l-l.max(1)[:,None];w=np.exp(l);w/=w.sum(1)[:,None];p=w@K
  U=T(p);mask=U<0;N=-da*np.sum(p*np.minimum(U,0))
  gp=da*(-np.minimum(U,0)-T(p*mask));gw=gp@K.T;gl=w*(gw-np.sum(w*gw,axis=1)[:,None])
  return -N,-gl.ravel()
 best=(-np.inf,None)
 checks=[];init=rng.normal(size=na*nc);f,g=fg(init)
 for i in range(2):
  shift=np.zeros_like(init);shift[i]=1e-5
  checks.append([float(g[i]),float((fg(init+shift)[0]-fg(init-shift)[0])/2e-5)])
 for trial in range(trials):
  x=rng.normal(size=na*nc)*rng.uniform(.5,3)
  res=minimize(fg,x,jac=True,method='L-BFGS-B',bounds=[(-15,15)]*len(x),options=dict(maxiter=maxiter,ftol=1e-10,gtol=1e-8,maxls=30))
  if -res.fun>best[0]:best=(-float(res.fun),res.x.reshape(na,nc).tolist())
 out=dict(width=width,na=na,nv=nv,nc=nc,seed=seed,trials=trials,maxiter=maxiter,gradient_checks=checks,best_negative=best[0],logits=best[1])
 return out
if __name__=='__main__':
 out=[run(width=w,nc=nc) for w,nc in [(.16,7),(.08,13),(.04,25)]]
 open('quadrant_negative_optimization_output_20261025c.json','w').write(json.dumps(out,indent=2)+'\n')
 print([(r['width'],r['nc'],r['best_negative'],r['gradient_checks']) for r in out])
