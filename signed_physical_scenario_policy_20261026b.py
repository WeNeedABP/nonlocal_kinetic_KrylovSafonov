"""Spline policy iteration with a paired-mass physical point-model oracle.

Every finite mass adversary is solved by the grouped dual MILP. The
physical bins are represented by points; tail quadrature and all angular
errors remain diagnostic. A positive value would not be a theorem.
"""
import argparse,json,time,multiprocessing
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from signed_mass_box_duality_probe_20261026b import dual_milp, adaptive_dual_milp

p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--bins',type=int,default=6)
p.add_argument('--tail-radius',type=float);p.add_argument('--tail-bound',type=float,default=1000.)
p.add_argument('--spline-step',type=float);p.add_argument('--angle-refine',type=int,default=1)
p.add_argument('--iterations',type=int,default=12);p.add_argument('--angle-stride',type=int,default=4)
p.add_argument('--reserve',type=float,default=.125);p.add_argument('--epsilon',type=float,default=.05)
p.add_argument('--radius',type=float,default=25.);p.add_argument('--warm-start')
p.add_argument('--raw-point-gauge',action='store_true')
p.add_argument('--constant-pair-oracle',action='store_true',help='Restrict the adversary to the fixed constant (A,a) pair; does NOT test all kernels.')
p.add_argument('--one-switch-oracle-step',type=int,help='Restrict adversary to one-coordinate radial prefix/suffix amplitudes; finite family only.')
p.add_argument('--oracle-workers',type=int,default=1);p.add_argument('--oracle-time-limit',type=float,default=60.)
p.add_argument('--c-transform-bounds',choices=['off','adjacent','all'],default='off')
p.add_argument('--old-alternative',action='store_true');p.add_argument('--adaptive-oracle',action='store_true')
p.add_argument('--coefficient-bound',type=float,default=100.)
p.add_argument('--output',default='signed_physical_scenario_policy_20261026b.json');args=p.parse_args()
def save_json(data):
    target=Path(args.output);tmp=target.with_name(target.name+'.tmp')
    tmp.write_text(json.dumps(data,indent=2));tmp.replace(target)
start=time.monotonic();seed=json.loads(Path(args.source).read_text());s=seed['sigma'];m=1+s;c=args.reserve
a=1-seed['baseline']-c;A=seed['contrast']-seed['baseline']-c
h=args.spline_step or seed['spline_step'];left=min(seed['centers'])-2*seed['spline_step']+2*h;right=max(seed['centers'])+2*seed['spline_step']-2*h;cent=np.arange(left,right+h/2,h);nspline=len(cent);nb=nspline+int(args.tail_radius is not None);source_z=np.array(seed['collocation'])
zz=source_z.copy()
if args.angle_refine>1:
    az=np.arcsinh(zz);zz=np.unique(np.sinh(np.concatenate([np.linspace(x,y,args.angle_refine+1) for x,y in zip(az,az[1:])])));zz=np.unique(np.r_[zz,source_z]);zz=zz[np.r_[True,np.diff(zz)>1e-10]]
indices=np.unique(np.r_[np.arange(0,len(zz),args.angle_stride),np.argmin(abs(zz))]);z=zz[indices];nz=len(z);sel=np.array([int(np.argmin(abs(source_z-x))) for x in z])
def val(x,derivative=False):
    x=np.asarray(x);u=np.maximum(1-x*x/9,0);P=x*x+u**4;t=(np.arcsinh(x)[...,None]-cent)/h;v=abs(t)
    if not derivative:
        g=m/2*np.log(P);B=np.where(v<1,2/3-v*v+v**3/2,np.where(v<2,(2-v)**3/6,0))
    else:
        g=m/2*(2*x-8*x/9*u**3)/P
        B=np.where(v<1,-2*v+1.5*v*v,np.where(v<2,-(2-v)**2/2,0))*np.sign(t)/(h*np.sqrt(1+x*x)[...,None])
    pieces=[g[...,None],B]
    if args.tail_radius is not None:
        R=args.tail_radius;Q=R*R+x*x
        tail=(m*x*x-R*R)*Q**(-(m+3)/2) if derivative else -x*Q**(-(m+1)/2)
        pieces.append(tail[...,None])
    return np.concatenate(pieces,axis=-1)
v0=val(z);dz=val(z,True);transport=-z[:,None]**2/m*dz;transport[:,0]+=z
exact=[np.zeros((nz,nb+1))];labels=[['sync']]
for target in [-32,-24,-16,-12,-8,-6,-4,-3,-2,-1,0,1,2,3,4,6,8,12,16,24,32]:
    d=z-target;rate=np.where(abs(d)>.2,np.maximum(abs(d),.2)**(-s)*2**s/s,0)
    exact.append(rate[:,None]*(val(target)+val(2*z-target)-2*v0));labels.append(['kp6',target])
for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
  for shift in np.r_[-np.geomspace(.05,64,20),np.geomspace(.05,64,20)]:
    rate=2**(1+s)/s*abs(shift)**(-s)*((k-1)**(-s)-k**(-s))
    exact.append(rate*((k-1)*(val(z-shift)-v0)+val(z+(k-1)*shift)-v0));labels.append(['cycle',k,float(shift)])
exact=np.stack(exact,axis=1)
nodes,qw=leggauss(8);u=(nodes+1)/2;qw=qw/2;floor_edges=np.array(seed['edges'])
pos=(floor_edges[:-1,None]**(-s)*(1-u)+floor_edges[1:,None]**(-s)*u)**(-1/s);fs=np.r_[-pos[::-1,::-1],pos]
fixed=[]
for i,j in enumerate(sel):
    pl=seed['final_plans'][j]
    if 'exact_index' in pl:fixed.append(np.zeros(nb+1));continue
    ii=np.array(pl['rows']);jj=np.array(pl['cols']);mm=np.array(pl['mass']);ok=ii!=jj;ii=ii[ok];jj=jj[ok];mm=mm[ok]
    d=fs[ii,:,None]-fs[jj,None,:]
    fixed.append(np.einsum('l,a,b,labc->c',mm,qw,qw,val(z[i]+d)-v0[i]))
fixed=np.array(fixed)

E=np.geomspace(args.epsilon,args.radius,args.bins+1);mu=(E[:-1]**(-s)-E[1:]**(-s))/s
pm=(E[1:]**(1-s)-E[:-1]**(1-s))/(1-s)/mu;marks=np.r_[0.,pm,-pm];NP=len(marks)
ids=np.arange(NP*NP);ri=np.repeat(np.arange(NP),NP);ci=np.tile(np.arange(NP),NP)
PA=coo_matrix((np.ones(2*NP*NP),(np.r_[ri,NP+ci],np.r_[ids,ids])),shape=(2*NP,NP*NP)).tocsr()
padding=4*A*sum(mu)+1.;level=np.array([(u,v) for u in [0.,.5,1.] for v in [0.,.5,1.] if u>=v])
te=np.linspace(-16,24,161);t=(te[:-1]+te[1:])/2;q=np.exp(t);qwsmall=np.diff(te)*q
le=np.linspace(np.log(args.radius),12,101);lt=(le[:-1]+le[1:])/2;lw=np.exp(lt);lweight=np.diff(le)*np.exp(-s*lt)
ge=np.linspace(-10,12,111);gt=(ge[:-1]+ge[1:])/2;gr=np.exp(gt);gw=np.diff(ge)*np.exp(-s*gt)
cache=[]
for i,zi in enumerate(z):
    scale=max(1.,abs(zi));eps=scale*args.epsilon;w=scale*marks
    diff=w[:,None]-w[None,:];band=val(zi+diff)-v0[i]-(0. if args.raw_point_gauge else diff[...,None]*dz[i])
    qlo=eps*(1+s*q/a)**(-1/s);qhi=eps*(1+s*q/A)**(-1/s)
    x=qlo[:,None]+(qhi-qlo)[:,None]*level[:,0];y=qlo[:,None]+(qhi-qlo)[:,None]*level[:,1]
    bd=val(zi+x-y)+val(zi-x+y)-2*v0[i];bs=val(zi+x+y)+val(zi-x-y)-2*v0[i]
    large=val(zi+scale*lw)+val(zi-scale*lw)-2*v0[i]
    gl=a**(1/s);gh=A**(1/s);gu=gl+(gh-gl)*level[:,0];gv=gl+(gh-gl)*level[:,1]
    gd=gr[:,None]*(gu-gv);gs=gr[:,None]*(gu+gv)
    oldd=val(zi+gd)+val(zi-gd)-2*v0[i];olds=val(zi+gs)+val(zi-gs)-2*v0[i]
    oldind=(seed['contrast']-1)*(val(zi+gr)+val(zi-gr)-2*v0[i])
    cache.append({'old_d':oldd,'old_s':olds,'old_ind':np.stack([oldind,np.zeros_like(oldind)],axis=1),'scale':scale,'band':band,'small_d':bd,'small_s':bs,'small_w':eps**(-s)*qwsmall,
                  'large':np.stack([2*a*large,2*A*large],axis=1),'large_w':scale**(-s)*lweight})

scenarios=[{} for _ in z];oracle_pool=None
def run_oracle(payload):
    C,pmass,lower,upper,adaptive,limit,crt=payload
    if args.one_switch_oracle_step:
        count=len(pmass);patterns=[]
        for j in sorted(set(range(0,count+1,args.one_switch_oracle_step))|{count}):
            patterns.extend([np.r_[np.full(j,upper),np.full(count-j,lower)],np.r_[np.full(j,lower),np.full(count-j,upper)]])
        best=None;best_am=None
        for am in patterns:
            left=am*pmass;right=lower*pmass;lm=np.r_[padding-2*sum(left),np.tile(left,2)];rm=np.r_[padding-2*sum(right),np.tile(right,2)]
            result=linprog(C.ravel(),A_eq=PA,b_eq=np.r_[lm,rm],bounds=(0,None),method='highs')
            if not result.success:raise RuntimeError(result.message)
            if best is None or result.fun>best:best=float(result.fun);best_am=am
        return {'value':best,'solver_upper':best,'nodes':0,'status':0,'success':True,'selected_mass_coefficients':np.c_[best_am,np.full(count,lower)].tolist(),'group_potentials':list(best_am-lower-.00001)+[-1.]*count}
    if args.constant_pair_oracle:
        lm=np.r_[padding-2*upper*sum(pmass),upper*np.tile(pmass,2)]
        rm=np.r_[padding-2*lower*sum(pmass),lower*np.tile(pmass,2)]
        result=linprog(C.ravel(),A_eq=PA,b_eq=np.r_[lm,rm],bounds=(0,None),method='highs')
        if not result.success:raise RuntimeError(result.message)
        return {'value':float(result.fun),'solver_upper':float(result.fun),'nodes':0,'status':0,'success':True,'selected_mass_coefficients':[[upper,lower]]*len(pmass),'group_potentials':[1.]*len(pmass)+[-1.]*len(pmass)}
    try:
        return adaptive_dual_milp(C,pmass,lower,upper,time_limit=limit,c_transform_bounds=crt) if adaptive else dual_milp(C,pmass,lower,upper)
    except RuntimeError as exc:
        nn=len(pmass)
        return {'value':None,'solver_upper':None,'nodes':-1,'group_potentials':[0.]*(2*nn),'selected_mass_coefficients':None,'error':str(exc),'message':str(exc),'success':False,'status':-1}
def oracle_and_policies(prof,add=True):
    constraints=[];outside=[];reports=[];allplans=[]
    payload=[(D['band']@prof,mu,a,A,args.adaptive_oracle,args.oracle_time_limit,None if args.c_transform_bounds=='off' else args.c_transform_bounds) for D in cache]
    oracle_values=list(map(run_oracle,payload)) if oracle_pool is None else list(oracle_pool.map(run_oracle,payload))
    for i,zi in enumerate(z):
        D=cache[i];C=D['band']@prof
        oracle=oracle_values[i]
        upper_bound=oracle.get('solver_upper')
        if upper_bound is None or not np.isfinite(upper_bound):
            if not args.old_alternative:raise RuntimeError('No finite global physical-oracle upper bound')
            oracle['solver_upper']=float('inf');oracle['error']=oracle.get('message','No finite global upper bound')
        if args.adaptive_oracle:
            selected=oracle.get('selected_mass_coefficients')
            mc=np.array(selected if selected is not None else [[a,a]]*args.bins);bits=np.r_[mc[:,0]>a,mc[:,1]>a]
        else:
            gp=np.array(oracle['group_potentials']);bits=gp>=0
        key=''.join('1' if x else '0' for x in bits)
        if add:scenarios[i][key]=bits
        bd=D['small_d'];bs=D['small_s'];small=np.where((bs@prof<bd@prof)[...,None],bs,bd)
        B=np.concatenate([small,D['large']],axis=0) if small.shape[1]==D['large'].shape[1] else None
        # Keep two max-block arrays separately because their adversary widths differ.
        blocks=[(small,D['small_w']),(D['large'],D['large_w'])]
        ext=sum(float(np.max(Q@prof,axis=1)@wt) for Q,wt in blocks)
        j=int((exact[i]@prof).argmin());floor=exact[i,j];floor_label={'exact_index':j}
        if fixed[i]@prof<floor@prof:floor=fixed[i];floor_label={'source_floor_plan':int(sel[i])}
        base=transport[i]+c*floor;plans=[]
        total=float(base@prof+ext+D['scale']**(-s)*oracle['solver_upper']);kind='physical'
        if args.old_alternative:
            oi=float((transport[i]+floor)@prof+np.max(D['old_ind']@prof,axis=1)@gw)
            oq=np.where((D['old_s']@prof<D['old_d']@prof)[...,None],D['old_s'],D['old_d'])
            qv=float(base@prof+np.max(oq@prof,axis=1)@gw)
            if min(oi,qv)<total:
                if oi<=qv:total=oi;kind='old_independent';blocks=[(D['old_ind'],gw)];base=transport[i]+floor
                else:total=qv;kind='whole_qsr';blocks=[(oq,gw)]
        if kind!='physical':constraints.append((i,base))
        for skey,bits in (scenarios[i].items() if kind=='physical' else []):
            am=np.where(bits,a+(A-a),a)*np.tile(mu,2);left=np.tile(am[:args.bins],2);right=np.tile(am[args.bins:],2)
            lm=np.r_[padding-sum(left),left];rm=np.r_[padding-sum(right),right]
            lp=linprog(C.ravel(),A_eq=PA,b_eq=np.r_[lm,rm],bounds=(0,None),method='highs')
            if not lp.success:raise RuntimeError(lp.message)
            flow=lp.x.reshape(NP,NP)*D['scale']**(-s)
            lin=base+np.einsum('ij,ijb->b',flow,D['band'])
            constraints.append((i,lin));ii,jj=np.nonzero(flow>1e-13)
            plans.append({'mass_key':skey,'rows':ii.tolist(),'cols':jj.tolist(),'mass':flow[ii,jj].tolist()})
        outside.append(blocks);allplans.append({'floor':floor_label,'scenarios':plans})
        reports.append({'z':float(zi),'point_annulus_worst':None if oracle.get('value') is None else D['scale']**(-s)*oracle['value'],'oracle_error':oracle.get('error'),'oracle_status':oracle.get('status',0),'oracle_success':oracle.get('success',True),
                        'outside_sampled':ext,'total_point_generator':total,'selected_kind':kind,'scenario_count':len(scenarios[i]),'oracle_nodes':oracle['nodes']})
    return constraints,outside,reports,allplans

warm=json.loads(Path(args.warm_start).read_text()) if args.warm_start else seed
wc=np.array(warm['history'][-1]['coefficients']);wcent=np.array(warm['centers']);wh=warm['spline_step']
wA=wc[-1] if warm.get('tail_radius') is not None else 0.;wS=wc[:len(wcent)]
if len(wcent)==nspline and np.max(abs(wcent-cent))<1e-12 and abs(wh-h)<1e-12 and warm.get('tail_radius')==args.tail_radius:cp=wc.copy()
else:
    fit=np.sinh(np.linspace(min(cent)-2*h,max(cent)+2*h,1400));tt=abs((np.arcsinh(fit)[:,None]-wcent)/wh)
    WB=np.where(tt<1,2/3-tt*tt+tt**3/2,np.where(tt<2,(2-tt)**3/6,0))
    target=WB@wS
    if wA and warm.get('tail_radius')!=args.tail_radius:target-=wA*fit*(warm['tail_radius']**2+fit*fit)**(-(m+1)/2)
    cp=np.linalg.lstsq(val(fit)[:,1:1+nspline],target,rcond=None)[0]
    if args.tail_radius is not None:cp=np.r_[cp,wA if warm.get('tail_radius')==args.tail_radius else 0.]
if args.oracle_workers>1:
    oracle_pool=ProcessPoolExecutor(max_workers=args.oracle_workers,mp_context=multiprocessing.get_context('fork'))
history=[];weight=(1+z*z)**(-s/2)
for it in range(args.iterations):
    prof=np.r_[1.,cp];rows,outer,reports,plans=oracle_and_policies(prof)
    pre=-max(r['total_point_generator']/weight[i] for i,r in enumerate(reports));trial=prof.copy();cuts=[];wcuts=[]
    for inner in range(80):
        act=[];aw=[]
        for i,lin in rows:
            ext=np.zeros(nb+1)
            for B,wt in outer[i]:
                j=(B@trial).argmax(axis=1);ext+=wt@B[np.arange(len(wt)),j]
            act.append(lin+ext);aw.append(weight[i])
        cuts.extend(act);wcuts.extend(aw);C=np.array(cuts);ww=np.array(wcuts)
        lp=linprog(np.r_[np.zeros(nb),-1.],A_ub=np.c_[C[:,1:]/ww[:,None],np.ones(len(C))],b_ub=-C[:,0]/ww,
                   bounds=[(-args.coefficient_bound,args.coefficient_bound)]*nspline+([(0,args.tail_bound)] if args.tail_radius is not None else [])+[(-500,100)],method='highs')
        if lp.x is None:raise RuntimeError(lp.message)
        trial=np.r_[1.,lp.x[:nb]];vv=[]
        for i,lin in rows:
            ext=sum(np.max(B@trial,axis=1)@wt for B,wt in outer[i]);vv.append((lin@trial+ext)/weight[i])
        violation=max(vv)+lp.x[nb]
        if violation<1e-6:break
    cp=trial[1:];margin=float(-max(vv))
    rec={'iteration':it,'pre_oracle_margin':float(pre),'frozen_policy_margin':margin,'inner_iterations':inner+1,
         'total_scenarios':sum(len(x) for x in scenarios),'coefficients':cp.tolist(),'elapsed_seconds':time.monotonic()-start}
    history.append(rec);print(json.dumps({k:v for k,v in rec.items() if k!='coefficients'}),flush=True)
    out={'status':'paired-mass physical POINT model with sampled retained small/large channels; no rectangle, tail quadrature, angle or arithmetic certificate',
         'adversary_scope':('ONE_SWITCH_FINITE_FAMILY_ONLY' if args.one_switch_oracle_step else 'FIXED_CONSTANT_PAIR_ONLY' if args.constant_pair_oracle else 'FULL_PAIRED_BIN_MASS_BOX'),
         'source':args.source,'settings':vars(args),'sigma':s,'contrast':seed['contrast'],'baseline':seed['baseline'],'reserve':c,
         'centers':cent.tolist(),'spline_step':h,'tail_radius':args.tail_radius,'spline_coefficient_count':nspline,'exact_controls':labels,'edges':seed['edges'],'collocation':z.tolist(),'physical_unit_edges':E.tolist(),
         'history':history,'pre_update_reports':reports,'pre_update_plans':plans,'mass_scenarios':[list(x) for x in scenarios]}
    save_json(out)
    if it>1 and abs(history[-1]['pre_oracle_margin']-history[-2]['pre_oracle_margin'])<1e-5 and abs(margin-pre)<2e-5:break
rows,outer,reports,plans=oracle_and_policies(np.r_[1.,cp]);out.update(final_reports=reports,final_plans=plans,
       final_point_margin=float(-max(r['total_point_generator']/weight[i] for i,r in enumerate(reports))),elapsed_seconds=time.monotonic()-start)
save_json(out);print('FINAL',out['final_point_margin'],flush=True)
if oracle_pool is not None:oracle_pool.shutdown()
