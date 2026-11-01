"""Numerical diagnostic, not a proof: common heat-pair reverse Bregman gain.

For a finite reversible heat chain, compare the stable-q-integrated chi-square
entropy loss to reverse Bregman change, optimizing the color r for fixed m.
The physical target and its actual adaptive law are not discretized here.
"""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, null_space

rng = np.random.default_rng(20261101)
N = 16
L = np.zeros((N,N))
for i in range(N):
    L[i,i] = -2
    L[i,(i-1)%N] = L[i,(i+1)%N] = 1
ev,U=eigh(L)
qs=np.geomspace(1e-7,1e6,700)
logq=np.log(qs)
G=np.einsum('ik,qk,jk->qij',U,np.exp(qs[:,None]*ev[None,:]),U)
G=np.maximum(G,0)
G/=G.sum(axis=2,keepdims=True)
P=null_space(np.ones((1,N)))

def ratio(m,alpha):
    mq=G@m
    A=G*m[None,None,:]/mq[:,:,None]
    D=np.zeros((len(qs),N,N));D[:,np.arange(N),np.arange(N)]=mq
    I=np.eye(N)
    B=np.einsum('qki,qk,qkj->qij',A-I,mq,A-I)
    H=np.diag(m)[None,:,:]-np.einsum('qki,qk,qkj->qij',A,mq,A)
    weights=qs**(-alpha)
    Bi=np.trapezoid(B*weights[:,None,None],logq,axis=0)
    Hi=np.trapezoid(H*weights[:,None,None],logq,axis=0)
    br=P.T@Bi@P; hr=P.T@Hi@P
    he,hu=eigh(hr)
    keep=he>max(he.max()*1e-10,1e-15)
    W=hu[:,keep]/np.sqrt(he[keep])[None,:]
    vals,vec=eigh(W.T@br@W)
    color=P@W@vec[:,0]
    color=(color-color.min())/(color.max()-color.min())
    return float(vals[0]),color

out={'status':'NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATE','N':N,'q_min':float(qs[0]),'q_max':float(qs[-1]),'q_points':len(qs),'seed':20261101,'results':[]}
for alpha in [.25,.5,.75]:
    best=(float('inf'),None,None)
    uniform,_=ratio(np.full(N,1/N),alpha)
    for scale in [0,1,2,4,8,12]:
        for trial in range(12):
            z=scale*rng.standard_normal(N);z-=z.max();m=np.exp(z);m/=m.sum()
            val,col=ratio(m,alpha)
            if val<best[0]:best=(val,m,col)
    out['results'].append({'alpha':alpha,'uniform_min':uniform,'formal_full_integral_uniform_value':2**(1-alpha)-1,'best_min':best[0],'m':best[1].tolist(),'r':best[2].tolist()})
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps([{k:v for k,v in r.items() if k not in ['m','r']} for r in out['results']],indent=2))
