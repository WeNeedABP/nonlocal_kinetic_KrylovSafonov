"""Continuous-annulus dual outer model from semiconcave potential tangents.

Formal companion is developed separately. Float/MILP diagnostic only;
baseline/excess integrals and original paired mass support are retained.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from spline_profile_tools_20261026b import Profile
p=argparse.ArgumentParser();p.add_argument('profile');p.add_argument('--bins',type=int,default=12);p.add_argument('--angles',type=float,nargs='+',default=[0.]);p.add_argument('--epsilon',type=float,default=.025);p.add_argument('--radius',type=float,default=250.);p.add_argument('--time-limit',type=float,default=60.);p.add_argument('--output',default='semiconcave_continuous_dual_probe_20261026b.json');args=p.parse_args()
P=Profile(args.profile);s=P.sigma;a=1-P.data['baseline'];A=P.data['contrast']-P.data['baseline'];E=np.geomspace(args.epsilon,args.radius,args.bins+1);mu=(E[:-1]**(-s)-E[1:]**(-s))/s;mean=(np.log(E[1:]/E[:-1]) if s==1 else (E[1:]**(1-s)-E[:-1]**(1-s))/(1-s))/mu;n=args.bins;ng=2*n;ns=2*n
npot=4*n;igrad=npot;iz=igrad+ng;ib=iz+2*ng;iv=ib+2*ng;nv=iv+ng
start=time.monotonic();out={'status':'SEMICONCAVE_CONTINUOUS_DUAL_OUTER_FLOAT_MODEL_NOT_CERTIFICATE','profile':args.profile,'settings':vars(args),'records':[]}
for W in args.angles:
  scale=max(1.,abs(W));ee=scale*E;mm=scale*mean;marks=np.r_[mm,-mm];masses=mu*scale**(-s);H2=P.H2;L=P.H1+abs(float(P.g(W,1)));g0=float(P.g(W));gp=float(P.g(W,1))
  H=lambda d:P.g(W+d)-g0-gp*d
  up=np.r_[H(marks),H(-marks)];low=-L*np.abs(np.tile(marks,2));groups=[(i,i+n) for i in range(n)]+[(ns+i,ns+i+n) for i in range(n)]
  gl=np.array([sum(low[list(pair)]) for pair in groups]);gu=np.array([sum(up[list(pair)]) for pair in groups]);diff=np.c_[ee[:-1]-mm,ee[1:]-mm];diff=np.tile(diff,(2,1));ql=gl[:,None]-2*L*abs(diff)+H2*diff**2;qu=gu[:,None]+2*L*abs(diff)+H2*diff**2
  lower=np.r_[low,np.full(ng,-2*L),np.zeros(4*ng),np.full(ng,-np.inf)];upper=np.r_[up,np.full(ng,2*L),np.maximum(qu.ravel(),0),np.ones(2*ng),np.full(ng,np.inf)]
  obj=np.zeros(nv);obj[iv:]=-1;rows=[];rhs=[]
  def add(entries,bound):
    row=np.zeros(nv)
    for j,v in entries:row[j]+=v
    rows.append(row);rhs.append(bound)
  C=H(marks[:,None]-marks[None,:])
  for i in range(ns):
    for j in range(ns):add([(i,1),(ns+j,1)],C[i,j])
  for side in range(2):
    for i in range(n):
      gi=side*n+i;pair=groups[gi]
      add([(pair[0],-1),(pair[1],-1),(igrad+gi,mm[i])],H2*mm[i]**2)
      for j in range(n):
        gj=side*n+j;pj=groups[gj];d=mm[j]-mm[i]
        add([(pj[0],1),(pj[1],1),(pair[0],-1),(pair[1],-1),(igrad+gi,-d)],H2*d*d)
  for gi,pair in enumerate(groups):
    i=gi%n;mass=masses[i];wl=(ee[i+1]-mm[i])/(ee[i+1]-ee[i]);wr=1-wl;weights=[wl,wr]
    for k in range(2):
      z=iz+2*gi+k;b=ib+2*gi+k;d=diff[gi,k];const=H2*d*d
      qvar=[(pair[0],1),(pair[1],1),(igrad+gi,d)]
      add(qvar+[(z,-1)],-const)
      add([(z,1),(b,-max(qu[gi,k],0))],0)
      add([(z,1)]+[(j,-v) for j,v in qvar]+[(b,-ql[gi,k])],const-ql[gi,k])
    base_const=a*mass*H2*sum(weights[k]*diff[gi,k]**2 for k in range(2))
    add([(iv+gi,1),(pair[0],-a*mass),(pair[1],-a*mass)]+[(iz+2*gi+k,-(A-a)*mass*weights[k]) for k in range(2)],base_const)
    grid=np.linspace(ee[i],ee[i+1],max(2,int(np.ceil((ee[i+1]-ee[i])/.005))+1));delt=P.g(W+grid)+P.g(W-grid)-2*g0;cap=float(np.max(delt)+2*H2*((ee[i+1]-ee[i])/(len(grid)-1))**2/8)
    add([(iv+gi,1)],mass*max(a*cap,A*cap))
  integrality=np.zeros(nv);integrality[ib:iv]=1
  result=milp(obj,integrality=integrality,bounds=Bounds(lower,upper),constraints=LinearConstraint(np.array(rows),-np.inf,np.array(rhs)),options={'time_limit':args.time_limit,'mip_rel_gap':1e-10})
  value=getattr(result,'fun',None);bound=getattr(result,'mip_dual_bound',None)
  rec={'angle':W,'L':L,'H2':H2,'status':int(result.status),'message':result.message,'outer_incumbent':None if value is None else float(-value),'outer_solver_upper':None if bound is None else float(-bound),'nodes':getattr(result,'mip_node_count',None),'elapsed_seconds':time.monotonic()-start};out['records'].append(rec);out['elapsed_seconds']=time.monotonic()-start;target=Path(args.output);tmp=target.with_suffix('.json.tmp');tmp.write_text(json.dumps(out,indent=2));tmp.replace(target);print(json.dumps(rec),flush=True)
