"""One corrected KP6 finite diagnostic; never a continuum certificate.

Preserves the refined probe's original basis/grid and policy iteration,
but uses the EXACT full overlap mass and synchronizes the common residual.
Only the unmatched density |K0-K1| contributes the positive-part cost.
Old scripts and outputs are untouched. This is a focused correction,
not a new broad sweep or a claim of global impossibility.
"""
from pathlib import Path
import json, time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix

OUT=Path(__file__).with_suffix('.json')
sigma=1.0; m=2.0; lam=1.0
z=np.unique(np.r_[np.linspace(-12,12,97),[-80,-40,-24,24,40,80]])
centers=np.linspace(-10,10,21)
widths=np.full_like(centers,2.0)
nb=len(centers)

def values(x):
    x=np.asarray(x)
    return np.concatenate([np.log1p(x*x)[...,None],
        np.exp(-0.5*((x[...,None]-centers)/widths)**2)],axis=-1)

def deriv(x):
    x=np.asarray(x)
    g=np.exp(-0.5*((x[...,None]-centers)/widths)**2)
    return np.concatenate([(2*x/(1+x*x))[...,None],
        -g*(x[...,None]-centers)/widths**2],axis=-1)

# Midpoint log quadrature on positive jumps. A small-cutoff error is left
# unestimated. The largest jumps and far tails are also truncated.
tedges=np.linspace(-8,8,161)
t=(tedges[:-1]+tedges[1:])/2
w=np.exp(t); weights=np.diff(tedges)*np.exp(-sigma*t)
base=values(z)
second=values(z[:,None]+w)+values(z[:,None]-w)-2*base[:,None,:]
transport=z[:,None]*(-z[:,None]/m)*deriv(z)
transport[:,0]+=z
whole=transport.copy()

# KP6 exact maximal-overlap mass, rather than the earlier restricted
# w0/D in [-3/4,-1/4] quadrature. Both symmetric relative destinations
# remain in the generator. The rest of min(K0,K1) is synchronized.
overlap_mass=2**(sigma+1)/sigma
targets=np.r_[-16,-10,-6,-3,-1,0,1,3,6,10,16]
corrections=np.zeros((len(z),len(targets),nb+1))
for i,zi in enumerate(z):
    for j,target in enumerate(targets):
        D=zi-target
        if abs(D)<.2: continue
        rate=lam*abs(D)**(-sigma)*overlap_mass/2
        corrections[i,j]=rate*(values(target)+values(2*zi-target)-2*values(zi))
# Include the zero-control option, avoiding a near-zero shift singularity.
corrections=np.concatenate([corrections,np.zeros((len(z),1,nb+1))],axis=1)

def solve(contrast,iterations=6):
    n=len(z); nw=len(w); naux=n*nw
    # Variables: smooth-bump coefficients, eta, nonnegative positive parts.
    cc=np.zeros(nb); policy=np.argmin(corrections[:,:,0],axis=1)
    hist=[]; started=time.monotonic()
    for iteration in range(iterations):
        chosen=corrections[np.arange(n),policy]
        linear=whole+chosen
        # Main rows: generator + eta*(1+z²)^(-sigma/2) <=0.
        r=np.repeat(np.arange(n),nw); c=np.arange(naux)
        aaux=coo_matrix((np.tile((contrast-lam)*weights,n),(r,c)),shape=(n,naux)).tocsr()
        main=hstack([csr_matrix(linear[:,1:]),csr_matrix((1+z*z)**(-sigma/2)).T,aaux])
        # Positive part q_ij >= second_ij(profile).
        eye=coo_matrix((-np.ones(naux),(np.arange(naux),np.arange(naux))),shape=(naux,naux)).tocsr()
        pos=hstack([csr_matrix(second[:,:,1:].reshape(naux,nb)),csr_matrix((naux,1)),eye])
        A=vstack([main,pos]).tocsr(); b=np.r_[-linear[:,0],-second[:,:,0].ravel()]
        obj=np.zeros(nb+1+naux); obj[nb]=-1
        res=linprog(obj,A_ub=A,b_ub=b,bounds=[(-80,80)]*nb+[(-100,100)]+[(0,None)]*naux,
                    method='highs',options={'time_limit':50.0})
        record={'iteration':iteration,'status':int(res.status),'message':res.message,
                'elapsed_seconds':time.monotonic()-started}
        if res.x is None: hist.append(record); break
        cc=res.x[:nb]; eta=float(res.x[nb]); profile=np.r_[1.,cc]
        ev=np.einsum('ijb,b->ij',second,profile)
        direct=whole@profile+(contrast-lam)*np.einsum('j,ij->i',weights,np.maximum(ev,0))
        ctrl=np.einsum('ijb,b->ij',corrections,profile)
        newpolicy=ctrl.argmin(axis=1)
        record.update(eta=eta,max_collocation_residual=float(np.max(direct+ctrl[np.arange(n),newpolicy]+eta*(1+z*z)**(-sigma/2))),
                      changed_policy=int(np.sum(newpolicy!=policy)),coefficients=cc.tolist())
        hist.append(record); print(json.dumps({k:v for k,v in record.items() if k!='coefficients'}),flush=True)
        if np.array_equal(newpolicy,policy): break
        policy=newpolicy
    return {'contrast':contrast,'history':hist,'policy':policy.tolist(),'elapsed_seconds':time.monotonic()-started}

if __name__=='__main__':
    results=[]
    for contrast in [1.,1.2,2.]:
        results.append(solve(contrast,iterations=8))
        OUT.write_text(json.dumps({'status':'finite corrected diagnostic only; no continuum certificate',
            'corrections':['exact maximal-overlap mass','KP6 synchronized common residual'],
            'overlap_mass':overlap_mass,'positive_jump_residual_coefficient':'Lambda-lambda',
            'sigma':sigma,'lambda':lam,
            'collocation':z.tolist(),'centers':centers.tolist(),'widths':widths.tolist(),
            'jump_log_edges':tedges.tolist(),'targets':targets.tolist(),'results':results},indent=2))
    print(str(OUT),flush=True)
