"""Finite atomic continuum heat-scale diagnostics, not numerical certificates.

All colors are optimized by a generalized eigenproblem. The raw off-support
extension is the bounded stable posterior mean, so it attains E_min. Both
stable and heat integrals use the real line, not a periodic finite grid.
"""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.special import gamma, logsumexp, roots_hermitenorm
from scipy.integrate import quad_vec
from scipy.linalg import eigh, null_space

GH = int(sys.argv[1]) if len(sys.argv)>1 else 48
NQ = int(sys.argv[2]) if len(sys.argv)>2 else 360
zz, zw = roots_hermitenorm(GH)
zw /= np.sqrt(2*np.pi)

def matrix_from_pairs(v, ii, jj, n):
    M=np.zeros((n,n))
    M[ii,jj]=-v;M[jj,ii]=-v
    M[np.arange(n),np.arange(n)]=-M.sum(axis=1)
    return M

def solve(x,p,alpha):
    x=np.asarray(x,dtype=float);p=np.asarray(p,dtype=float);p/=p.sum()
    n=len(x);ii,jj=np.triu_indices(n,1)
    power=1+2*alpha;c=2**alpha*gamma(alpha+.5)/np.sqrt(np.pi)
    def efun(y):
        dist=np.abs(y-x)
        if np.min(dist)<1e-150:
            k=np.argmin(dist);v=np.zeros(len(ii))
            mask=(ii==k)|(jj==k)
            other=np.where(ii[mask]==k,jj[mask],ii[mask])
            v[mask]=c*p[other]*dist[other]**(-power)
            return v
        logw=np.log(p)-power*np.log(dist)
        return c*np.exp(logw[ii]+logw[jj]-logsumexp(logw))
    Epair=np.zeros(len(ii));Eerr=0.
    ends=np.r_[-np.inf,x,np.inf]
    for lo,hi in zip(ends[:-1],ends[1:]):
        a,b=quad_vec(efun,lo,hi,epsabs=2e-9,epsrel=2e-8)
        Epair+=a;Eerr+=b
    E=matrix_from_pairs(Epair,ii,jj,n)
    dmin=np.min(np.diff(x));span=x[-1]-x[0]
    qmin=dmin*dmin/400
    qmax=span*span*1e7
    qs=np.geomspace(qmin,qmax,NQ)
    pair_integrals=np.zeros((NQ,len(ii)))
    mid=(x[ii]+x[jj])/2
    delta=x[jj]-x[ii]
    lp=np.log(p)
    for k,q in enumerate(qs):
        # gi*gj = exp(-delta^2/(4q))/(2 sqrt(pi q)) times
        # the Gaussian density with mean midpoint and variance q/2.
        ys=mid[:,None]+np.sqrt(q/2)*zz[None,:]
        logmq=logsumexp(lp[None,None,:]-(ys[:,:,None]-x[None,None,:])**2/(2*q),axis=2)-.5*np.log(2*np.pi*q)
        logfactor=lp[ii]+lp[jj]-delta*delta/(4*q)-np.log(2*np.sqrt(np.pi*q))
        pair_integrals[k]=np.exp(logfactor[:,None]-logmq)@zw
    Lpair=np.trapezoid(pair_integrals*qs[:,None]**(-alpha),np.log(qs),axis=0)
    # Leading full-space coarse asymptotic; omitted correction is diagnostic,
    # not certified. Unlike a torus, convergence is O(span^2/q).
    tail=p[ii]*p[jj]*qmax**(-alpha)/alpha
    Lpair+=tail
    L=matrix_from_pairs(Lpair,ii,jj,n)
    P=null_space(np.ones((1,n)))
    vals,vec=eigh(P.T@E@P,P.T@L@P)
    r=P@vec[:,0];r=(r-r.min())/(r.max()-r.min())
    ev=float(r@E@r);lv=float(r@L@r)
    return dict(ratio=float(vals[0]-1),E=ev,L=lv,color=r.tolist(),
                stable_quad_error=float(Eerr),qmin=qmin,qmax=qmax,
                added_tail_max=float(tail.max()),support=x.tolist(),mass=p.tolist())

def cantor(depth,rho):
    x=np.array([0.])
    for _ in range(depth):x=np.r_[rho*x,rho*x+1-rho]
    return np.sort(x)

out=dict(status='NUMERICAL_DIAGNOSTIC_NOT_CERTIFICATE',dimension=1,
         hermite_nodes=GH,q_nodes=NQ,results=[])
for alpha in [.25,.5,.75]:
    cases=[('two_equal',[0,1],[.5,.5]),('two_rare',[0,1],[.01,.99])]
    for depth in [2,3,4]:
        for rho in [.1,.25,.45]:
            x=cantor(depth,rho)
            cases.append((f'cantor_d{depth}_rho{rho}',x,np.ones(len(x))))
    for n in [4,8,16]:
        cases.append((f'uniform_{n}',np.linspace(0,1,n),np.ones(n)))
    for name,x,p in cases:
        r=solve(x,p,alpha);r.update(alpha=alpha,name=name)
        out['results'].append(r)
        print(alpha,name,r['ratio'],flush=True)
        Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
