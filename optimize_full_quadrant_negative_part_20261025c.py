"""Finite periodic full-zero-mode diagnostic, not a continuum certificate."""
import json
import numpy as np
from scipy.optimize import minimize

def run(width=.08, na=64, nv=1024, nc=25, centered=False, trials=3, maxiter=200, seed=910):
    rng=np.random.default_rng(seed)
    v=(np.arange(nv)-nv//2)*2*np.pi/nv
    centers=np.linspace(0,2.4,nc) if centered else np.linspace(-2.4,2.4,nc)
    K=[]
    for center in centers:
        z=np.zeros(nv)
        for shift in [-2*np.pi,0,2*np.pi]:
            if centered:
                z+=.5*np.exp(-.5*((v-center+shift)/width)**2)+.5*np.exp(-.5*((v+center+shift)/width)**2)
            else:
                z+=np.exp(-.5*((v-center+shift)/width)**2)
        K.append(z/z.sum())
    K=np.array(K)
    n=np.fft.fftfreq(na,1/na)[:,None]
    xi=np.fft.fftfreq(nv,1/nv)[None,:]
    dv=2*np.pi/nv;da=2*np.pi/na
    # The n=0 local log mode is retained, unlike the earlier relative probe.
    symbol=(1-np.sign(n)*np.sign(xi))/np.maximum(np.abs(xi),1)
    symbol[:,xi[0]==0]=0
    def T(p):
        return np.fft.ifft2(symbol*np.fft.fft2(p)).real/dv
    def fg(flat):
        l=flat.reshape(na,nc);l=l-l.max(1)[:,None]
        w=np.exp(l);w/=w.sum(1)[:,None];p=w@K
        U=T(p);mask=U<0;N=-da*np.sum(p*np.minimum(U,0))
        gp=da*(-np.minimum(U,0)-T(p*mask))
        gw=gp@K.T;gl=w*(gw-np.sum(w*gw,axis=1)[:,None])
        return -N,-gl.ravel()
    init=rng.normal(size=na*nc);f,g=fg(init);checks=[]
    for i in range(2):
        shift=np.zeros_like(init);shift[i]=1e-5
        checks.append([float(g[i]),float((fg(init+shift)[0]-fg(init-shift)[0])/2e-5)])
    best=(-np.inf,None)
    for trial in range(trials):
        x=rng.normal(size=na*nc)*rng.uniform(.5,3)
        res=minimize(fg,x,jac=True,method='L-BFGS-B',bounds=[(-15,15)]*len(x),options=dict(maxiter=maxiter,ftol=1e-10,gtol=1e-8,maxls=30))
        if -res.fun>best[0]:best=(-float(res.fun),res.x.reshape(na,nc).tolist())
    return dict(width=width,na=na,nv=nv,nc=nc,centered=centered,trials=trials,maxiter=maxiter,gradient_checks=checks,best_negative=best[0],logits=best[1])

if __name__=='__main__':
    out=[]
    for centered in [False,True]:
        for w,nc in [(.16,13),(.08,25),(.04,49)]:
            r=run(width=w,nc=nc,centered=centered)
            out.append(r)
            print(centered,w,nc,r['best_negative'],flush=True)
            with open('full_quadrant_negative_optimization_output_20261025c.json','w') as f:
                json.dump(out,f,indent=2);f.write('\n')
