"""Conditional-quantile physical cell envelope, honest geometry/float arithmetic.

No adaptive sync extraction. Optional fixed stable extraction updates
the actual mass bounds; optional fractional diagonal capacities widen
the residual normalized-shape ratio according to CBQ7. Matrix suprema
use a uniform H-grid plus H2 h²/8. Numerical values remain diagnostic.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from spline_profile_tools_20261026b import Profile
from signed_mass_box_duality_probe_20261026b import dual_milp
from fractional_sync_mass_duality_20261026b import fractional_sync_dual_milp
p=argparse.ArgumentParser();p.add_argument('profile');p.add_argument('--bins',type=int,default=12);p.add_argument('--angles',type=float,nargs='+',default=[-1,0,1]);p.add_argument('--epsilon',type=float,default=.025);p.add_argument('--radius',type=float,default=250.);p.add_argument('--u-cells',type=int,default=64);p.add_argument('--cost-step',type=float,default=.002);p.add_argument('--fixed-floor',type=float,default=0.);p.add_argument('--sync-fraction',type=float,default=0.);p.add_argument('--skip-rectangle',action='store_true');p.add_argument('--output',default='conditional_quantile_orbit_probe_20261026b.json');args=p.parse_args()
P=Profile(args.profile);s=P.sigma;a=1-P.data['baseline']-args.fixed_floor;A=P.data['contrast']-P.data['baseline']-args.fixed_floor
if not 0<a<=A or not 0<=args.sync_fraction<1:raise ValueError('Positive shape lower bound required')
E=np.geomspace(args.epsilon,args.radius,args.bins+1);mu=(E[:-1]**(-s)-E[1:]**(-s))/s
shape_a=(1-args.sync_fraction)*a;shape_A=A-args.sync_fraction*a
u=np.linspace(0,1,args.u_cells+1);alpha=shape_a*u/(shape_a*u+shape_A*(1-u));beta=shape_A*u/(shape_A*u+shape_a*(1-u));ql=(E[:-1,None]**(-s)-s*mu[:,None]*alpha)**(-1/s);qu=(E[:-1,None]**(-s)-s*mu[:,None]*beta)**(-1/s)
lo=np.concatenate([np.zeros((1,args.u_cells)),ql[:,:-1],-qu[:,1:]],axis=0);hi=np.concatenate([np.zeros((1,args.u_cells)),qu[:,1:],-ql[:,:-1]],axis=0)
start=time.monotonic();out={'status':'CONDITIONAL_QUANTILE_ORBIT_MATRIX_GEOMETRY_ENCLOSED_FLOAT_ARITHMETIC_NOT_CERTIFICATE','profile':args.profile,'settings':vars(args),'lower':a,'upper':A,'records':[]}
for z in args.angles:
    scale=max(1.,abs(z));l=lo*scale;h=hi*scale;left=-2*args.radius*scale;right=-left;ngrid=int(np.ceil((right-left)/args.cost_step));grid=np.linspace(left,right,ngrid+1);spacing=(right-left)/ngrid;H=P.g(z+grid)-P.g(z)-P.g(z,1)*grid
    nleaf=1<<(len(H)-1).bit_length();tree=np.full(2*nleaf,-np.inf);tree[nleaf:nleaf+len(H)]=H
    n=nleaf
    while n>1:tree[n//2:n]=np.maximum(tree[n:2*n:2],tree[n+1:2*n:2]);n//=2
    def supremum(lower,upper):
        shape=lower.shape;L=np.maximum(0,np.floor((lower.ravel()-left)/spacing).astype(int));R=np.minimum(ngrid,np.ceil((upper.ravel()-left)/spacing).astype(int));L+=nleaf;R+=nleaf;v=np.full(len(L),-np.inf)
        active=L<=R
        while np.any(active):
            odd=active&((L%2)==1);v[odd]=np.maximum(v[odd],tree[L[odd]]);L[odd]+=1;even=active&((R%2)==0);v[even]=np.maximum(v[even],tree[R[even]]);R[even]-=1;active&=L<=R;L//=2;R//=2
        return (v+P.H2*spacing*spacing/8).reshape(shape)
    rng=np.random.default_rng(0);ends=np.sort(rng.uniform(left,right,(32,2)),axis=1);query=supremum(ends[:,0],ends[:,1]);direct=[]
    for ll,rr in ends:
        il=max(0,int(np.floor((ll-left)/spacing)));ir=min(ngrid,int(np.ceil((rr-left)/spacing)));direct.append(float(np.max(H[il:ir+1])+P.H2*spacing*spacing/8))
    query_error=float(np.max(abs(query-np.array(direct))))
    if query_error>1e-10:raise AssertionError(('Range maximum mismatch',query_error))
    plus=supremum(l[:,None,:]-h[None,:,:],h[:,None,:]-l[None,:,:]);minus=supremum(l[:,None,:]-h[None,:,::-1],h[:,None,:]-l[None,:,::-1]);common=np.mean(plus,axis=2);reverse=np.mean(minus,axis=2)
    half=args.u_cells//2;orbit=np.sum(np.minimum(plus[:,:,:half]+plus[:,:,::-1][:,:,:half],minus[:,:,:half]+minus[:,:,::-1][:,:,:half]),axis=2)/args.u_cells
    if args.u_cells%2:orbit+=np.minimum(plus[:,:,half],minus[:,:,half])/args.u_cells
    whole_lo=np.r_[0,E[:-1],-E[1:]]*scale;whole_hi=np.r_[0,E[1:],-E[:-1]]*scale
    rectangle=supremum(whole_lo[:,None]-whole_hi[None,:],whole_hi[:,None]-whole_lo[None,:]);baseC=np.minimum(np.minimum(common,reverse),rectangle);C=np.minimum(baseC,orbit);C[0,0]=0.;rectangle[0,0]=0.
    rec={'z':z,'scale':scale,'H2':P.H2,'grid_spacing':spacing,'range_query_check_max_error':query_error,'largest_orbit_entry_gain':float(np.max(baseC-C)),'smallest_entry_improvement':float(np.min(rectangle-C)),'largest_entry_improvement':float(np.max(rectangle-C)),'outcomes':{}}
    choices=[('conditional_quantile_global_modes',baseC),('conditional_quantile_orbit',C)]
    if not args.skip_rectangle:choices.insert(0,('rectangle',rectangle))
    for name,cost in choices:
        try:
            result=fractional_sync_dual_milp(cost,mu,a,A,sync_fraction=args.sync_fraction);rec['outcomes'][name]={k:result[k] for k in ['value','solver_upper','nodes']};rec['outcomes'][name]['scaled_annulus_upper']=result['solver_upper']*scale**(-s)
        except RuntimeError as exc:rec['outcomes'][name]={'error':str(exc)}
    rec['elapsed_seconds']=time.monotonic()-start;out['records'].append(rec);out['elapsed_seconds']=time.monotonic()-start;target=Path(args.output);tmp=target.with_suffix('.json.tmp');tmp.write_text(json.dumps(out,indent=2));tmp.replace(target);print(json.dumps(rec),flush=True)
