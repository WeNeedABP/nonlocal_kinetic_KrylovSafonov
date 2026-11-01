"""Numerical diagnostic only: stable integrated B/L for a cycle heat semigroup.
Finite-state discretization, floating point; no continuum or rigorous certificate.
"""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from scipy.special import logsumexp

N=40
alpha_values=[0.25,0.5,0.75]
qs=np.geomspace(1e-5,1e5,241)
logs=np.log(qs)
weights=np.empty(len(qs)); weights[1:-1]=(logs[2:]-logs[:-2])/2
weights[0]=(logs[1]-logs[0])/2; weights[-1]=(logs[-1]-logs[-2])/2
freq=np.arange(N)
eig=4*np.sin(np.pi*freq/N)**2
Gs=[]
for q in qs:
    row=np.fft.ifft(np.exp(-q*eig)).real
    G=row[(np.arange(N)[:,None]-np.arange(N)[None,:])%N]
    G=np.maximum(G,0); G/=G.sum(axis=0,keepdims=True)
    Gs.append(G)
Gs=np.array(Gs)
# Euclidean orthonormal basis perpendicular to constant.
U=np.linalg.qr(np.column_stack([np.ones(N),np.eye(N)[:,:-1]]))[0][:,1:]

def evaluate(m,alpha):
    m=m/m.sum(); M=np.diag(m)
    L=np.zeros((N,N)); B=L.copy()
    for q,G,w in zip(qs,Gs,weights*qs**(-alpha)):
        mq=G@m; GM=G*m[None,:]
        H=GM.T@(GM/mq[:,None])
        Lt=M-H
        Bt=H-M@G-G@M+np.diag(mq)
        L+=w*Lt; B+=w*Bt
    Lr=U.T@L@U; Br=U.T@B@U
    vals,vec=eigh((Br+Br.T)/2,(Lr+Lr.T)/2)
    r=U@vec[:,0]; r=(r-r.min())/(r.max()-r.min())
    return float(vals[0]),r.tolist()

rng=np.random.default_rng(8137)
x=np.arange(N)
cases=[]
for amp in [0,1,2,4,8,12,20]:
    for kind in ['sin','ramp','double','random']:
        if kind=='sin': z=amp*np.cos(2*np.pi*x/N)
        elif kind=='ramp':z=amp*(2*x/N-1)
        elif kind=='double':z=amp*np.cos(4*np.pi*x/N)
        else:z=amp*rng.normal(size=N)
        # Numerical floor is stated and retained.
        m=np.exp(z-logsumexp(z));m=np.maximum(m,1e-12);m/=m.sum()
        for alpha in alpha_values:
            rat,r=evaluate(m,alpha)
            cases.append(dict(kind=kind,amp=amp,alpha=alpha,ratio=rat,m=m.tolist(),r=r))
            print(kind,amp,alpha,rat,flush=True)
out=dict(N=N,q_min=float(qs[0]),q_max=float(qs[-1]),q_points=len(qs),mass_floor=1e-12,cases=cases)
Path('stable_diagnostic_integrated_bregman_probe.json').write_text(json.dumps(out,indent=2))

