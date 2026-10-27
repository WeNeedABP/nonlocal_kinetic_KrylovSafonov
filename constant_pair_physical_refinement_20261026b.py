"""Fixed actual constant kernel pair: point vs known-shape product-bin OT.

Quadrature/float diagnostic, not an outward numerical certificate. Unlike
the mass-box rectangle model, both conditional shapes here are explicitly
the original stable law. Common diagonal stable mass can be synchronized.
"""
import argparse,json,time,hashlib
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import coo_matrix,hstack
from scipy.optimize import linprog
from spline_profile_tools_20261026b import Profile

p=argparse.ArgumentParser();p.add_argument('profile');p.add_argument('--bins',type=int,nargs='+',default=[20,40,80,160]);p.add_argument('--angles',type=float,nargs='+',default=[0.]);p.add_argument('--epsilon',type=float,default=.025);p.add_argument('--radius',type=float,default=250.);p.add_argument('--orders',type=int,nargs='+',default=[0,4,8]);p.add_argument('--profile-angle-stride',type=int);p.add_argument('--angle-refine',type=int,default=1);p.add_argument('--output',default='constant_pair_physical_refinement_20261026b.json');args=p.parse_args()
start=time.monotonic();profile=Profile(args.profile);s=profile.sigma;data=profile.data;a=1-data['baseline'];A=data['contrast']-data['baseline']
if args.profile_angle_stride:
    zz=np.array(data['collocation'])[::args.profile_angle_stride]
    if args.angle_refine>1:
        xx=np.arcsinh(zz);zz=np.sinh(np.unique(np.concatenate([np.linspace(v,w,args.angle_refine+1) for v,w in zip(xx,xx[1:])])))
    args.angles=zz.tolist()
te=np.linspace(-16,24,161);qt=(te[:-1]+te[1:])/2;q=np.exp(qt);qw=np.diff(te)*q;levels=np.array([(u,v) for u in [0,.5,1] for v in [0,.5,1] if u>=v]);le=np.linspace(np.log(args.radius),12,101);lt=(le[:-1]+le[1:])/2;lw=np.exp(lt);lweight=np.diff(le)*np.exp(-s*lt)
def outside(z):
    scale=max(1.,abs(z));eps=args.epsilon*scale;lo=eps*(1+s*q/a)**(-1/s);hi=eps*(1+s*q/A)**(-1/s);x=lo[:,None]+(hi-lo)[:,None]*levels[:,0];y=lo[:,None]+(hi-lo)[:,None]*levels[:,1]
    bd=profile.g(z+x-y)+profile.g(z-x+y)-2*profile.g(z);bs=profile.g(z+x+y)+profile.g(z-x-y)-2*profile.g(z);small=float(np.max(np.minimum(bd,bs),axis=1)@(eps**(-s)*qw));large=profile.g(z+scale*lw)+profile.g(z-scale*lw)-2*profile.g(z);far=float(np.maximum(2*a*large,2*A*large)@(scale**(-s)*lweight));drift=float(z-z*z/profile.m*profile.g(z,1));return drift+small+far
out={'status':'FIXED_CONSTANT_PAIR_FLOAT_DIAGNOSTIC_NOT_CERTIFICATE','profile':args.profile,'profile_sha256':hashlib.sha256(Path(args.profile).read_bytes()).hexdigest(),'settings':vars(args),'records':[]}
def save():
    target=Path(args.output);temp=target.with_suffix(target.suffix+'.tmp');temp.write_text(json.dumps(out,indent=2));temp.replace(target)
for n in args.bins:
  edges=np.geomspace(args.epsilon,args.radius,n+1);mu=(edges[:-1]**(-s)-edges[1:]**(-s))/s;mean=(edges[1:]**(1-s)-edges[:-1]**(1-s))/(1-s)/mu
  nn=2*n+1;idx=np.arange(nn*nn);rr=np.repeat(np.arange(nn),nn);cc=np.tile(np.arange(nn),nn)
  constraint=coo_matrix((np.ones(2*nn*nn),(np.r_[rr,nn+cc],np.r_[idx,idx])),shape=(2*nn,nn*nn)).tocsr()
  sync=coo_matrix((np.ones(4*n),(np.r_[np.arange(1,nn),nn+np.arange(1,nn)],np.tile(np.arange(2*n),2))),shape=(2*nn,2*n)).tocsr();constraint=hstack([constraint,sync],format='csr')
  total=4*A*sum(mu)+1.;lm=np.r_[total-2*A*sum(mu),A*np.tile(mu,2)];rm=np.r_[total-2*a*sum(mu),a*np.tile(mu,2)]
  caps=a*np.tile(mu,2);bounds=[(0,None)]*(nn*nn)+[(0,x) for x in caps]
  for z in args.angles:
    scale=max(1.,abs(z));g0=float(profile.g(z))
    for order in args.orders:
      if order==0: samples=np.r_[0.,mean,-mean][:,None]*scale;weights=np.ones(1)
      else:
        nodes,weights=leggauss(order);u=(nodes+1)/2;weights=weights/2
        positive=(edges[:-1,None]**(-s)*(1-u)+edges[1:,None]**(-s)*u)**(-1/s)
        samples=np.concatenate([np.zeros((1,order)),positive,-positive],axis=0)*scale
      C=np.zeros((nn,nn))
      for k,weight in enumerate(weights):
        for l,weight2 in enumerate(weights):
          C+=weight*weight2*(profile.g(z+samples[:,k,None]-samples[None,:,l])-g0)
      result=linprog(np.r_[C.ravel(),np.zeros(2*n)],A_eq=constraint,b_eq=np.r_[lm,rm],bounds=bounds,method='highs')
      if not result.success:raise RuntimeError(result.message)
      rec={'bins':n,'z':z,'quadrature_order':order,'annulus_cost':float(result.fun*scale**(-s)),'elapsed_seconds':time.monotonic()-start,'sync_mass':float(sum(result.x[nn*nn:])*scale**(-s))}
      rec['total_point_or_product_generator']=outside(z)+rec['annulus_cost'];rec['normalized_margin']=-rec['total_point_or_product_generator']*(1+z*z)**(s/2)
      out['records'].append(rec);save();print(json.dumps(rec),flush=True)
out['elapsed_seconds']=time.monotonic()-start;save()
