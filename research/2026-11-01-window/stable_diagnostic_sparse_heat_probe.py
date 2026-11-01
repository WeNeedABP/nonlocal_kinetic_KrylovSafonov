"""Sparse-prior finite heat-circle diagnostic; not a proof or target simulation.

Optimize the color extension off the prior support exactly by the Schur
complement of the stable jump energy. Numerically quadrature only the
heat posterior-variance energy on the small support.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import gamma
from scipy.linalg import eigh, null_space

N=256
qs=np.geomspace(1e-10,N*N*1e5,1200)
logs=np.log(qs)
lam=4*np.sin(np.pi*np.arange(N)/N)**2
G0=np.fft.ifft(np.exp(-qs[:,None]*lam[None,:]),axis=1).real
G0=np.maximum(G0,0);G0/=G0.sum(axis=1,keepdims=True)
rng=np.random.default_rng(20261101)

def solve(support,m,alpha):
    k=len(support)
    gs=np.stack([G0[:,(np.arange(N)-int(i))%N] for i in support],axis=2)
    mq=gs@m
    hs=np.zeros((len(qs),k,k))
    for i in range(k):
        for j in range(i):
            v=np.sum(np.divide(m[i]*m[j]*gs[:,:,i]*gs[:,:,j],mq,
                              out=np.zeros_like(mq),where=mq>1e-280),axis=1)
            hs[:,i,i]+=v;hs[:,j,j]+=v;hs[:,i,j]-=v;hs[:,j,i]-=v
    H=np.trapezoid(hs*qs[:,None,None]**(-alpha),logs,axis=0)
    # Beyond this very large q_max the chain is stationary to numerical
    # precision; include its analytic constant-variance power tail.
    H+=(np.diag(m)-np.outer(m,m))*qs[-1]**(-alpha)/alpha
    d0=np.fft.ifft(lam**alpha).real*gamma(1-alpha)/alpha
    D=d0[(np.arange(N)[:,None]-np.arange(N)[None,:])%N]
    fullm=np.zeros(N);fullm[support]=m
    E=fullm[:,None]*D+D*fullm[None,:]-np.diag(D@fullm)
    off=np.setdiff1d(np.arange(N),support)
    Eeff=E[np.ix_(support,support)]
    Eeff-=((E[np.ix_(support,off)]/np.diag(E)[off])@E[np.ix_(off,support)])
    P=null_space(np.ones((1,k)))
    vals,vec=eigh(P.T@Eeff@P,P.T@H@P)
    r=P@vec[:,0];r=(r-r.min())/(r.max()-r.min())
    return float(vals[0]-1),r

out={'status':'NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATE','N':N,
     'q_min':float(qs[0]),'q_max':float(qs[-1]),'q_points':len(qs),
     'tail':'stationary variance power tail added above q_max; not interval-certified',
     'results':[]}
for alpha in [.25,.5,.75]:
    best=(float('inf'),None,None,None)
    two=[]
    for dist in [1,2,4,8,16,32,64,128]:
        for p in [.5,.1,.01,.001,.00001]:
            sup=np.array([0,dist]);m=np.array([p,1-p])
            val,r=solve(sup,m,alpha)
            two.append({'dist':dist,'p':p,'ratio':val})
            if val<best[0]:best=(val,sup,m,r)
    for k in [3,4,6,8]:
        for trial in range(12):
            sup=np.sort(rng.choice(N,k,replace=False))
            z=rng.normal(size=k)*rng.choice([1,3,6]);z-=z.max()
            m=np.exp(z);m/=m.sum()
            val,r=solve(sup,m,alpha)
            if val<best[0]:best=(val,sup,m,r)
    out['results'].append({'alpha':alpha,'best_ratio':best[0],
          'support':best[1].tolist(),'mass':best[2].tolist(),
          'color':best[3].tolist(),'two_point':two})
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps([{k:v for k,v in z.items() if k!='two_point'} for z in out['results']],indent=2))
