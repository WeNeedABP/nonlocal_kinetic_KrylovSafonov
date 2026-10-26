"""One sigma=1.5, contrast=2 hybrid WRC/FAC policy search; not certified."""
from pathlib import Path
import json,time
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack
src=Path('unequal_mass_product_policy_1p2_20261026b.json');ss=json.loads(src.read_text())
sigma=1.5;m=1+sigma;contrast=2.;baseline=.001
centers=np.arange(-10,11,dtype=float);widths=np.full(21,2.);nb=len(centers)
z=np.array(ss['collocation']);n=len(z);edges=np.array(ss['edges']);started=time.monotonic()
def values(x):
    x=np.asarray(x);return np.concatenate([((m/2)*np.log1p(x*x))[...,None],np.exp(-.5*((x[...,None]-centers)/widths)**2)],axis=-1)
def deriv(x):
    x=np.asarray(x);u=(x[...,None]-centers)/widths;return np.concatenate([(m*x/(1+x*x))[...,None],-np.exp(-u*u/2)*u/widths],axis=-1)
tedges=np.linspace(-8,8,161);t=(tedges[:-1]+tedges[1:])/2;w=np.exp(t);weights=np.diff(tedges)*np.exp(-sigma*t);nw=len(w);na=n*nw
second=values(z[:,None]+w)+values(z[:,None]-w)-2*values(z)[:,None,:]
whole=-z[:,None]**2/m*deriv(z);whole[:,0]+=z
mass=(edges[:-1]**(-sigma)-edges[1:]**(-sigma))/sigma;masses=np.r_[mass[::-1],mass];nc=len(masses);nr=nc*nc
ri=np.repeat(np.arange(nc),nc);ci=np.tile(np.arange(nc),nc);v=np.arange(nr)
Aeq=coo_matrix((np.ones(2*nr),(np.r_[ri,nc+ci],np.r_[v,v])),shape=(2*nc,nr)).tocsr();beq=np.r_[masses,masses]
nodes,qw=leggauss(8);u=(nodes+1)/2;qw=qw/2
pos=(edges[:-1,None]**(-sigma)*(1-u)+edges[1:,None]**(-sigma)*u)**(-1/sigma)
samples=np.r_[-pos[::-1,::-1],pos];qdiff=samples[:,None,:,None]-samples[None,:,None,:]
costs=np.stack([np.einsum('a,b,ijabc->ijc',qw,qw,values(zi+qdiff))-values(zi) for zi in z])
for j in range(nc):costs[:,j,j,:]=0
exact=[];labels=[];targets=[-16,-10,-6,-3,-1,0,1,3,6,10,16];omass=2**(sigma+1)/sigma
for target in targets:
    D=z-target;rate=np.where(abs(D)>.2,np.maximum(abs(D),.2)**(-sigma)*omass/2,0)
    exact.append(rate[:,None]*(values(target)+values(2*z-target)-2*values(z)));labels.append(['kp6',target])
for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
    for a in np.r_[-np.geomspace(.05,16,16),np.geomspace(.05,16,16)]:
        rate=2**(1+sigma)/sigma*abs(a)**(-sigma)*((k-1)**(-sigma)-k**(-sigma))
        exact.append(rate*((k-1)*(values(z-a)-values(z))+values(z+(k-1)*a)-values(z)));labels.append(['cycle',int(k),float(a)])
exact=np.stack(exact,axis=1)
reserve=np.array([1.,.125,.25,.5,.75,.875]);coeff=np.array([contrast-1]+[((contrast-baseline-c)**(1/sigma)-(1-baseline-c)**(1/sigma))**sigma for c in reserve[1:]])

def policy(profile):
    cmat=costs@profile;ex=exact@profile;out=[];plans=[]
    for i in range(n):
        rs=linprog(cmat[i].ravel(),A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs');assert rs.success
        q=rs.x.reshape(nc,nc);ctrl=np.einsum('ij,ijb->b',q,costs[i]);j=ex[i].argmin()
        if ex[i,j]<rs.fun:ctrl=exact[i,j];plans.append({'exact_index':int(j)})
        else:
            ii,jj=np.nonzero(q>1e-12);plans.append({'rows':ii.tolist(),'cols':jj.tolist(),'mass':q[ii,jj].tolist()})
        out.append(ctrl)
    out=np.asarray(out);sec=second@profile;pp=np.maximum(sec,0);P=pp@weights;E=np.maximum.accumulate(pp,axis=1)@weights
    options=(out@profile)[:,None]*reserve[None,:]+E[:,None]*coeff[None,:];options[:,0]=(out@profile)+(contrast-1)*P
    scheme=options.argmin(axis=1)
    return out,scheme,plans,options

cp=np.asarray(ss['history'][-1]['coefficients']);history=[]
zero=csr_matrix((na,na));eye=coo_matrix((-np.ones(na),(np.arange(na),np.arange(na))),shape=(na,na)).tocsr()
head=csr_matrix(second[:,:,1:].reshape(na,nb));eta0=csr_matrix((na,1))
posP=hstack([head,eta0,eye,zero]);posE=hstack([head,eta0,zero,eye])
rows=np.arange(n*(nw-1));colprev=np.repeat(np.arange(n)*nw,nw-1)+np.tile(np.arange(nw-1),n);colnext=colprev+1
mono=coo_matrix((np.r_[np.ones(len(rows)),-np.ones(len(rows))],(np.r_[rows,rows],np.r_[colprev,colnext])),shape=(len(rows),na)).tocsr()
monorows=hstack([csr_matrix((len(rows),nb+1+na)),mono])
for iteration in range(10):
    profile=np.r_[1.,cp];control,scheme,plans,options=policy(profile);chosen=reserve[scheme,None]*control;linear=whole+chosen
    rr=np.repeat(np.arange(n),nw);cc=np.arange(na)
    pweight=np.tile(weights,n)*np.repeat(np.where(scheme==0,contrast-1,0),nw)
    eweight=np.tile(weights,n)*np.repeat(np.where(scheme>0,coeff[scheme],0),nw)
    auxp=coo_matrix((pweight,(rr,cc)),shape=(n,na)).tocsr();auxe=coo_matrix((eweight,(rr,cc)),shape=(n,na)).tocsr()
    main=hstack([csr_matrix(linear[:,1:]),csr_matrix((1+z*z)**(-sigma/2)).T,auxp,auxe])
    A=vstack([main,posP,posE,monorows]).tocsr();rhs=np.r_[-linear[:,0],-second[:,:,0].ravel(),-second[:,:,0].ravel(),np.zeros(n*(nw-1))]
    obj=np.zeros(nb+1+2*na);obj[nb]=-1
    rs=linprog(obj,A_ub=A,b_ub=rhs,bounds=[(-80,80)]*nb+[(-500,100)]+[(0,None)]*(2*na),method='highs',options={'time_limit':90})
    if rs.x is None:raise RuntimeError(rs.message)
    cp=rs.x[:nb];rec={'iteration':iteration,'status':int(rs.status),'eta':float(rs.x[nb]),'scheme_counts':np.bincount(scheme,minlength=len(reserve)).tolist(),'coefficients':cp.tolist(),'elapsed_seconds':time.monotonic()-started};history.append(rec)
    print(json.dumps({k:v for k,v in rec.items() if k!='coefficients'}),flush=True)
    out={'status':'finite hybrid WRC/FAC diagnostic; no continuum certification','sigma':sigma,'lambda':1,'contrast':contrast,'baseline':baseline,'reserves':reserve.tolist(),'tail_coefficients':coeff.tolist(),'centers':centers.tolist(),'widths':widths.tolist(),'edges':edges.tolist(),'collocation':z.tolist(),'jump_log_edges':tedges.tolist(),'exact_controls':labels,'history':history,'plans_for_preceding_profile':plans,'schemes_for_preceding_profile':scheme.tolist(),'elapsed_seconds':time.monotonic()-started}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
control,scheme,plans,options=policy(np.r_[1.,cp]);gen=whole@np.r_[1.,cp]+options[np.arange(n),scheme]
out.update(final_plans=plans,final_schemes=scheme.tolist(),final_generators=gen.tolist(),final_sampled_margin=float(-np.max(gen/(1+z*z)**(-sigma/2))),elapsed_seconds=time.monotonic()-started);Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2));print('FINAL',out['final_sampled_margin'])
