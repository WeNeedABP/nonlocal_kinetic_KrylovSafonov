"""Selected-angle full paired-mass oracle; point/float diagnostic only."""
import argparse,json,time,multiprocessing
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from spline_profile_tools_20261026b import Profile
from signed_mass_box_duality_probe_20261026b import adaptive_dual_milp
p=argparse.ArgumentParser();p.add_argument('profile');p.add_argument('--angles',type=float,nargs='+',default=[-4,-2,-1,-.5,-.25,0,.25,.5,1,2,4]);p.add_argument('--bins',type=int,default=40);p.add_argument('--workers',type=int,default=3);p.add_argument('--time-limit',type=float,default=60.);p.add_argument('--output',default='current_profile_point_mass_check_20261026b.json');args=p.parse_args()
P=Profile(args.profile);s=P.sigma;m=P.m;a=1-P.data['baseline'];A=P.data['contrast']-P.data['baseline'];E=np.geomspace(.025,250,args.bins+1);mu=(E[:-1]**(-s)-E[1:]**(-s))/s;pm=(E[1:]**(1-s)-E[:-1]**(1-s))/(1-s)/mu;marks=np.r_[0.,pm,-pm]
te=np.linspace(-16,24,161);t=(te[:-1]+te[1:])/2;q=np.exp(t);qw=np.diff(te)*q;levels=np.array([(u,v) for u in [0,.5,1] for v in [0,.5,1] if u>=v]);le=np.linspace(np.log(250),12,101);lt=(le[:-1]+le[1:])/2;lw=np.exp(lt);lweight=np.diff(le)*np.exp(-s*lt)
def one(z):
    start=time.monotonic();scale=max(1.,abs(z));w=scale*marks;C=P.g(z+w[:,None]-w[None,:])-P.g(z);res=adaptive_dual_milp(C,mu,a,A,time_limit=args.time_limit)
    eps=.025*scale;lo=eps*(1+s*q/a)**(-1/s);hi=eps*(1+s*q/A)**(-1/s);x=lo[:,None]+(hi-lo)[:,None]*levels[:,0];y=lo[:,None]+(hi-lo)[:,None]*levels[:,1]
    bd=P.g(z+x-y)+P.g(z-x+y)-2*P.g(z);bs=P.g(z+x+y)+P.g(z-x-y)-2*P.g(z);small=float(np.max(np.minimum(bd,bs),axis=1)@(eps**(-s)*qw));large=P.g(z+scale*lw)+P.g(z-scale*lw)-2*P.g(z);far=float(np.maximum(2*a*large,2*A*large)@(scale**(-s)*lweight));drift=float(z-z*z/m*P.g(z,1));up=res.get('solver_upper');inc=res.get('value')
    return {'z':z,'transport':drift,'small_sampled':small,'far_sampled':far,'point_annulus_incumbent':None if inc is None else inc*scale**(-s),'point_annulus_upper':None if up is None else up*scale**(-s),'total_point_upper':None if up is None else drift+small+far+up*scale**(-s),'normalized_margin':None if up is None else -(drift+small+far+up*scale**(-s))*(1+z*z)**(s/2),'oracle':res,'elapsed_seconds':time.monotonic()-start}
start=time.monotonic();out={'status':'FULL_PAIRED_MASS_POINT_MODEL_NOT_CERTIFICATE','profile':args.profile,'settings':vars(args),'records':[]}
with ProcessPoolExecutor(max_workers=args.workers,mp_context=multiprocessing.get_context('fork')) as pool:
  for rec in pool.map(one,args.angles):
    out['records'].append(rec);out['elapsed_seconds']=time.monotonic()-start;target=Path(args.output);temp=target.with_suffix('.json.tmp');temp.write_text(json.dumps(out,indent=2));temp.replace(target);print(json.dumps(rec),flush=True)
