"""QSR with a free cubic-spline angular profile and exact logarithmic tails.
Finite diagnostic only; not a continuum/sign certificate.
"""
from pathlib import Path
import json, time, argparse
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, csr_matrix, hstack, vstack

started=time.monotonic()
parser=argparse.ArgumentParser()
parser.add_argument('--contrast',type=float,default=2.)
parser.add_argument('--iterations',type=int,default=14)
parser.add_argument('--initial',choices=['old','tilt'],default='old')
parser.add_argument('--initial-shift',type=float,default=3.)
parser.add_argument('--spline-step',type=float,default=.25)
parser.add_argument('--warm-start')
parser.add_argument('--add-grid')
parser.add_argument('--spline-extent',type=float,default=5.)
parser.add_argument('--exact-only',action='store_true')
parser.add_argument('--solver',default='highs',choices=['highs','highs-ds','highs-ipm'])
parser.add_argument('--bundle',action='store_true')
parser.add_argument('--output',default='rankwise_spline_policy_probe_20261026b.json')
args=parser.parse_args()
seed=json.loads(Path('quantile_assignment_policy_20261026b.json').read_text())
sigma=1.5; m=1+sigma; contrast=args.contrast; baseline=.001
z=np.unique(np.r_[np.array(seed['collocation']),np.sinh(np.arange(-6,6.01,.25))]); n=len(z)
if args.add_grid:
    grid_source=json.loads(Path(args.add_grid).read_text())
    extra=[r['z'] for r in grid_source['samples'] if r['generator_approx']>=0]
    z=np.unique(np.r_[z,extra]); n=len(z)
step=args.spline_step; centers=np.arange(-args.spline_extent,args.spline_extent+.001,step); nb=len(centers)
edges=np.array(seed['edges'])
def base(x):
    x=np.asarray(x); u=np.maximum(1-x*x/9,0); chi=u**4
    return (m/2)*np.log(x*x+chi)
def base_deriv(x):
    x=np.asarray(x); u=np.maximum(1-x*x/9,0); chi=u**4
    chip=-8*x/9*u**3
    return (m/2)*(2*x+chip)/(x*x+chi)
def values(x):
    x=np.asarray(x)
    u=np.abs((np.arcsinh(x)[...,None]-centers)/step)
    spline=np.where(u<1,2/3-u*u+u**3/2,np.where(u<2,(2-u)**3/6,0))
    return np.concatenate([base(x)[...,None],spline],axis=-1)
def deriv(x):
    x=np.asarray(x); t=(np.arcsinh(x)[...,None]-centers)/step; u=np.abs(t)
    du=np.where(u<1,-2*u+1.5*u*u,np.where(u<2,-(2-u)**2/2,0))*np.sign(t)/step
    return np.concatenate([base_deriv(x)[...,None],du/np.sqrt(1+x*x)[...,None]],axis=-1)
def second(y):
    return values(z[:,None,None]+y[None,:,:])+values(z[:,None,None]-y[None,:,:])-2*values(z)[:,None,None,:]

tedges=np.linspace(-8,9,86); tr=(tedges[:-1]+tedges[1:])/2
r=np.exp(tr); weights=np.diff(tedges)*np.exp(-sigma*tr); nr=len(r)
oldsec=second(r[:,None])[:,:,0,:]
transport=-z[:,None]**2/m*deriv(z); transport[:,0]+=z
reserves=np.array([1.,.125,.25,.5,.75,.875])
levels=np.linspace(0,1,4)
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
if not args.exact_only:
    costs=np.stack([np.einsum('a,b,ijabc->ijc',qw,qw,values(zi+qdiff))-values(zi) for zi in z])
    for j in range(nc): costs[:,j,j,:]=0
exact=[np.zeros((n,nb+1))]; labels=[['sync']]
for target in [-32,-24,-16,-12,-8,-6,-4,-3,-2,-1,0,1,2,3,4,6,8,12,16,24,32]:
    d=z-target; rate=np.where(abs(d)>.2,np.maximum(abs(d),.2)**(-sigma)*2**sigma/sigma,0)
    exact.append(rate[:,None]*(values(target)+values(2*z-target)-2*values(z)))
    labels.append(['kp6',target])
for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
    for a in np.r_[-np.geomspace(.05,64,20),np.geomspace(.05,64,20)]:
        rate=2**(1+sigma)/sigma*abs(a)**(-sigma)*((k-1)**(-sigma)-k**(-sigma))
        exact.append(rate*((k-1)*(values(z-a)-values(z))+values(z+(k-1)*a)-values(z)))
        labels.append(['cycle',int(k),float(a)])
exact=np.stack(exact,axis=1)

def policy(profile):
    cmat=None if args.exact_only else costs@profile; ex=exact@profile; controls=[]; plans=[]
    for i in range(n):
        if args.exact_only:
            j=int(ex[i].argmin());controls.append(exact[i,j]);plans.append({'exact_index':j});continue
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

fitz=np.sinh(np.linspace(-args.spline_extent-.4,args.spline_extent+.4,700))
if args.warm_start:
    warm=json.loads(Path(args.warm_start).read_text())
    wc=np.array(warm['history'][-1]['coefficients']); wcent=np.array(warm['centers']); wh=warm['spline_step']
    wu=np.abs((np.arcsinh(fitz)[:,None]-wcent)/wh)
    wb=np.where(wu<1,2/3-wu*wu+wu**3/2,np.where(wu<2,(2-wu)**3/6,0))
    target=base(fitz)+wb@wc
elif args.initial=='old':
    oldc=np.array(seed['history'][-1]['coefficients'])
    oldcent=np.array(seed['centers']); oldwidth=np.array(seed['widths'])
    target=(m/2)*np.log1p(fitz*fitz)+np.exp(-.5*((fitz[:,None]-oldcent)/oldwidth)**2)@oldc
else:
    target=(m/2)*np.log1p((fitz+args.initial_shift)**2)
cp=np.linalg.lstsq(values(fitz)[:,1:],target-base(fitz),rcond=None)[0]
history=[]
for iteration in range(args.iterations):
    profile=np.r_[1.,cp]
    control,plans,schemes,signs,options=policy(profile)
    chosen=reserves[schemes,None]*control
    linear=transport+chosen
    rows=[]; row_aux=[]; blocks=[]
    for i in range(n):
        scheme=schemes[i]
        if scheme==0:
            a=np.stack([(contrast-1)*oldsec[i],np.zeros_like(oldsec[i])],axis=1)
        else:
            d,s=rankdata[scheme-1]
            a=np.where(signs[scheme-1][i,:,:,None],s[i],d[i])
        rows.append(a.reshape(-1,nb+1))
        blocks.append(a)
        row_aux.append(np.repeat(i*nr+np.arange(nr),a.shape[1]))
    bundle_violation=None; bundle_iterations=None
    if args.bundle:
        cuts=[];weight=(1+z*z)**(-sigma/2); trial=profile.copy()
        for inner in range(100):
            active=[]
            for i,a in enumerate(blocks):
                worst=(a@trial).argmax(axis=1)
                active.append(linear[i]+weights@a[np.arange(nr),worst])
            cuts.append(np.asarray(active)); allcuts=np.concatenate(cuts); ww=np.tile(weight,len(cuts))
            mat=np.c_[allcuts[:,1:]/ww[:,None],np.ones(len(allcuts))];rhs=-allcuts[:,0]/ww
            obj=np.r_[np.zeros(nb),-1.]
            rs=linprog(obj,A_ub=mat,b_ub=rhs,bounds=[(-100,100)]*nb+[(-500,100)],method=args.solver,options={'time_limit':120})
            if rs.x is None:raise RuntimeError(rs.message)
            trial=np.r_[1.,rs.x[:nb]]
            robust=np.array([linear[i]@trial+np.max(a@trial,axis=1)@weights for i,a in enumerate(blocks)])
            bundle_violation=float(np.max(robust/weight+rs.x[nb]));bundle_iterations=inner+1
            if bundle_violation<=1e-6:break
        rs.x[nb]=min(rs.x[nb],float(-np.max(robust/weight)))
    else:
        rows=np.concatenate(rows); row_aux=np.concatenate(row_aux); nzrows=len(rows)
        negaux=coo_matrix((-np.ones(nzrows),(np.arange(nzrows),row_aux)),shape=(nzrows,n*nr)).tocsr()
        constraints=hstack([csr_matrix(rows[:,1:]),csr_matrix((nzrows,1)),negaux])
        rr=np.repeat(np.arange(n),nr); cc=np.arange(n*nr)
        quadrature=coo_matrix((np.tile(weights,n),(rr,cc)),shape=(n,n*nr)).tocsr()
        main=hstack([csr_matrix(linear[:,1:]),csr_matrix((1+z*z)**(-sigma/2)).T,quadrature])
        mat=vstack([main,constraints]).tocsr(); rhs=np.r_[-linear[:,0],-rows[:,0]]
        obj=np.zeros(nb+1+n*nr); obj[nb]=-1
        rs=linprog(obj,A_ub=mat,b_ub=rhs,bounds=[(-100,100)]*nb+[(-500,100)]+[(None,None)]*(n*nr),method=args.solver,options={'time_limit':120})
    if rs.x is None:
        print(json.dumps({'failure_status':int(rs.status),'message':rs.message,'shape':mat.shape,'max_coefficient':float(abs(mat.data).max()),'max_rhs':float(abs(rhs).max()),'elapsed_seconds':time.monotonic()-started}),flush=True)
        raise RuntimeError(rs.message)
    cp=rs.x[:nb]
    rec={'iteration':iteration,'status':int(rs.status),'lp_eta':float(rs.x[nb]),'bundle_iterations':bundle_iterations,'bundle_violation_before_margin_adjustment':bundle_violation,'scheme_counts':np.bincount(schemes,minlength=len(reserves)).tolist(),'coefficients':cp.tolist(),'elapsed_seconds':time.monotonic()-started}
    history.append(rec)
    print(json.dumps({k:v for k,v in rec.items() if k!='coefficients'}),flush=True)
    out={'status':'finite cubic-spline QSR policy diagnostic; unverified angular/rank/radial/tail/exponent errors','sigma':sigma,'contrast':contrast,'baseline':baseline,'reserves':reserves.tolist(),'rank_levels':levels.tolist(),'centers':centers.tolist(),'spline_step':step,'exact_base_tail_start':3.,'spline_tail_start':float(np.sinh(max(abs(centers))+2*step)),'initial':args.initial,'initial_shift':args.initial_shift,'warm_start':args.warm_start,'additional_grid':args.add_grid,'exact_only':args.exact_only,'bundle':args.bundle,'solver':args.solver,'edges':edges.tolist(),'collocation':z.tolist(),'jump_log_edges':tedges.tolist(),'exact_controls':labels,'history':history,'preceding_schemes':schemes.tolist(),'preceding_plans':plans}
    Path(args.output).write_text(json.dumps(out,indent=2))
control,plans,schemes,signs,options=policy(np.r_[1.,cp])
gen=transport@np.r_[1.,cp]+options[np.arange(n),schemes]
out.update(final_plans=plans,final_schemes=schemes.tolist(),final_generators=gen.tolist(),final_sampled_margin=float(-np.max(gen/(1+z*z)**(-sigma/2))),elapsed_seconds=time.monotonic()-started)
Path(args.output).write_text(json.dumps(out,indent=2))
print('FINAL',out['final_sampled_margin'],flush=True)
