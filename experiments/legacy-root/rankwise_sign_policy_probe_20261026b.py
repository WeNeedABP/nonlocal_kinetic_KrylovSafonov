"""Changed finite QSR policy diagnostic. No continuum/sign certificate."""
from pathlib import Path
import json, time
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, csr_matrix, hstack, vstack

started=time.monotonic()
seed=json.loads(Path('quantile_assignment_policy_20261026b.json').read_text())
sigma=1.5; m=1+sigma; contrast=2.; baseline=.001
z=np.array(seed['collocation']); n=len(z)
centers=np.array(seed['centers']); widths=np.array(seed['widths']); nb=len(centers)
edges=np.array(seed['edges'])
def values(x):
    x=np.asarray(x)
    return np.concatenate([((m/2)*np.log1p(x*x))[...,None],np.exp(-.5*((x[...,None]-centers)/widths)**2)],axis=-1)
def deriv(x):
    x=np.asarray(x); u=(x[...,None]-centers)/widths
    return np.concatenate([(m*x/(1+x*x))[...,None],-np.exp(-u*u/2)*u/widths],axis=-1)
def second(y):
    return values(z[:,None,None]+y[None,:,:])+values(z[:,None,None]-y[None,:,:])-2*values(z)[:,None,None,:]

tedges=np.linspace(-8,8,101); tr=(tedges[:-1]+tedges[1:])/2
r=np.exp(tr); weights=np.diff(tedges)*np.exp(-sigma*tr); nr=len(r)
oldsec=second(r[:,None])[:,:,0,:]
transport=-z[:,None]**2/m*deriv(z); transport[:,0]+=z
reserves=np.array([1.,.125,.25,.5,.75,.875])
levels=np.linspace(0,1,5)
pairs=np.array([(i,j) for i in levels for j in levels if i>=j])
rankdata=[]
for c in reserves[1:]:
    l=(1-baseline-c)**(1/sigma); h=(contrast-baseline-c)**(1/sigma)
    u=l+(h-l)*pairs[:,0]; v=l+(h-l)*pairs[:,1]
    rankdata.append((second(r[:,None]*(u-v)[None,:]),second(r[:,None]*(u+v)[None,:])))

mass=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma
masses=np.r_[mass[::-1],mass]; nc=len(masses); nv=nc*nc
ri=np.repeat(np.arange(nc),nc); ci=np.tile(np.arange(nc),nc); iv=np.arange(nv)
Aeq=coo_matrix((np.ones(2*nv),(np.r_[ri,nc+ci],np.r_[iv,iv])),shape=(2*nc,nv)).tocsr()
beq=np.r_[masses,masses]
nodes,qw=leggauss(8); un=(nodes+1)/2; qw=qw/2
pos=(edges[:-1,None]**(-sigma)*(1-un)+edges[1:,None]**(-sigma)*un)**(-1/sigma)
samples=np.r_[-pos[::-1,::-1],pos]
qdiff=samples[:,None,:,None]-samples[None,:,None,:]
costs=np.stack([np.einsum('a,b,ijabc->ijc',qw,qw,values(zi+qdiff))-values(zi) for zi in z])
for j in range(nc): costs[:,j,j,:]=0
exact=[]; labels=[]
for target in [-16,-10,-6,-3,-1,0,1,3,6,10,16]:
    d=z-target; rate=np.where(abs(d)>.2,np.maximum(abs(d),.2)**(-sigma)*2**sigma/sigma,0)
    exact.append(rate[:,None]*(values(target)+values(2*z-target)-2*values(z)))
    labels.append(['kp6',target])
for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
    for a in np.r_[-np.geomspace(.05,16,16),np.geomspace(.05,16,16)]:
        rate=2**(1+sigma)/sigma*abs(a)**(-sigma)*((k-1)**(-sigma)-k**(-sigma))
        exact.append(rate*((k-1)*(values(z-a)-values(z))+values(z+(k-1)*a)-values(z)))
        labels.append(['cycle',int(k),float(a)])
exact=np.stack(exact,axis=1)

def policy(profile):
    cmat=costs@profile; ex=exact@profile; controls=[]; plans=[]
    for i in range(n):
        rs=linprog(cmat[i].ravel(),A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs')
        if not rs.success: raise RuntimeError(rs.message)
        q=rs.x.reshape(nc,nc); ctrl=np.einsum('ij,ijb->b',q,costs[i]); j=ex[i].argmin()
        if ex[i,j]<rs.fun: ctrl=exact[i,j]; plans.append({'exact_index':int(j)})
        else:
            ii,jj=np.nonzero(q>1e-12)
            plans.append({'rows':ii.tolist(),'cols':jj.tolist(),'mass':q[ii,jj].tolist()})
        controls.append(ctrl)
    controls=np.asarray(controls)
    options=[(controls@profile)+(contrast-1)*(np.maximum(oldsec@profile,0)@weights)]
    signs=[]
    for c,(d,s) in zip(reserves[1:],rankdata):
        dv=d@profile; sv=s@profile; choose=(sv<dv); signs.append(choose)
        worst=np.max(np.minimum(dv,sv),axis=2)
        options.append(c*(controls@profile)+worst@weights)
    options=np.stack(options,axis=1); schemes=options.argmin(axis=1)
    return controls,plans,schemes,signs,options

cp=np.array(seed['history'][-1]['coefficients']); history=[]
for iteration in range(12):
    profile=np.r_[1.,cp]
    control,plans,schemes,signs,options=policy(profile)
    chosen=reserves[schemes,None]*control
    linear=transport+chosen
    rows=[]; row_aux=[]
    for i in range(n):
        scheme=schemes[i]
        if scheme==0:
            a=np.stack([(contrast-1)*oldsec[i],np.zeros_like(oldsec[i])],axis=1)
        else:
            d,s=rankdata[scheme-1]
            a=np.where(signs[scheme-1][i,:,:,None],s[i],d[i])
        rows.append(a.reshape(-1,nb+1))
        row_aux.append(np.repeat(i*nr+np.arange(nr),a.shape[1]))
    rows=np.concatenate(rows); row_aux=np.concatenate(row_aux); nzrows=len(rows)
    negaux=coo_matrix((-np.ones(nzrows),(np.arange(nzrows),row_aux)),shape=(nzrows,n*nr)).tocsr()
    constraints=hstack([csr_matrix(rows[:,1:]),csr_matrix((nzrows,1)),negaux])
    rr=np.repeat(np.arange(n),nr); cc=np.arange(n*nr)
    quadrature=coo_matrix((np.tile(weights,n),(rr,cc)),shape=(n,n*nr)).tocsr()
    main=hstack([csr_matrix(linear[:,1:]),csr_matrix((1+z*z)**(-sigma/2)).T,quadrature])
    mat=vstack([main,constraints]).tocsr(); rhs=np.r_[-linear[:,0],-rows[:,0]]
    obj=np.zeros(nb+1+n*nr); obj[nb]=-1
    rs=linprog(obj,A_ub=mat,b_ub=rhs,bounds=[(-80,80)]*nb+[(-500,100)]+[(None,None)]*(n*nr),method='highs',options={'time_limit':100})
    if rs.x is None: raise RuntimeError(rs.message)
    cp=rs.x[:nb]
    rec={'iteration':iteration,'status':int(rs.status),'lp_eta':float(rs.x[nb]),'scheme_counts':np.bincount(schemes,minlength=len(reserves)).tolist(),'coefficients':cp.tolist(),'elapsed_seconds':time.monotonic()-started}
    history.append(rec)
    print(json.dumps({k:v for k,v in rec.items() if k!='coefficients'}),flush=True)
    out={'status':'finite sign-selective rank policy diagnostic; unverified angular/rank/radial/tail/exponent errors','sigma':sigma,'contrast':contrast,'baseline':baseline,'reserves':reserves.tolist(),'rank_levels':levels.tolist(),'centers':centers.tolist(),'widths':widths.tolist(),'edges':edges.tolist(),'collocation':z.tolist(),'jump_log_edges':tedges.tolist(),'exact_controls':labels,'history':history,'preceding_schemes':schemes.tolist(),'preceding_plans':plans}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
control,plans,schemes,signs,options=policy(np.r_[1.,cp])
gen=transport@np.r_[1.,cp]+options[np.arange(n),schemes]
out.update(final_plans=plans,final_schemes=schemes.tolist(),final_generators=gen.tolist(),final_sampled_margin=float(-np.max(gen/(1+z*z)**(-sigma/2))),elapsed_seconds=time.monotonic()-started)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
print('FINAL',out['final_sampled_margin'],flush=True)
