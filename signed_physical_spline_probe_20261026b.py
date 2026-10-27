"""Current-spline paired-even-mass physical-bin minimax probe.

Reports point matrices and mathematically grid-enclosed rectangle
matrices separately. Floating evaluations/MILP bounds are not certified.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from signed_mass_box_duality_probe_20261026b import dual_milp, adaptive_dual_milp
from spline_profile_tools_20261026b import Profile

p=argparse.ArgumentParser();p.add_argument('source')
p.add_argument('--angles',default='-2,-1,0,1,2');p.add_argument('--reserves',default='0,.5')
p.add_argument('--bins',type=int,default=6);p.add_argument('--epsilon',type=float,default=.05)
p.add_argument('--radius',type=float,default=25.);p.add_argument('--cost-step',type=float,default=.005)
p.add_argument('--sync',action='store_true');p.add_argument('--adaptive-sync',action='store_true')
p.add_argument('--output',default='signed_physical_spline_probe_20261026b.json')
args=p.parse_args()
def save_json(data):
    target=Path(args.output);tmp=target.with_name(target.name+'.tmp')
    tmp.write_text(json.dumps(data,indent=2));tmp.replace(target)
start=time.monotonic();P=Profile(args.source);s=P.sigma;eps=args.epsilon;R=args.radius
edges=np.geomspace(eps,R,args.bins+1);mu=(edges[:-1]**(-s)-edges[1:]**(-s))/s
positive=(edges[1:]**(1-s)-edges[:-1]**(1-s))/(1-s)/mu
marks=np.r_[0.,positive,-positive]
low=np.r_[0.,edges[:-1],-edges[1:]];high=np.r_[0.,edges[1:],-edges[:-1]]

def matrix(z,enclosed):
    g=P.g(z);gauge=P.g(z,1)
    if not enclosed:
        d=marks[:,None]-marks[None,:]
        return P.g(z+d)-g-gauge*d
    C=np.empty((len(low),len(low)))
    for i in range(len(low)):
      for j in range(len(low)):
        a=low[i]-high[j];b=high[i]-low[j]
        if a==b:C[i,j]=P.g(z+a)-g-gauge*a;continue
        nn=max(1,int(np.ceil((b-a)/args.cost_step)));x=np.linspace(a,b,nn+1)
        # Linear interpolation with |h''|<=H2: every cell maximum is
        # <= max endpoint samples + H2 * spacing^2/8.
        C[i,j]=np.max(P.g(z+x)-g-gauge*x)+P.H2*((b-a)/nn)**2/8
    C[0,0]=0.
    return C

def exterior(z,a,A):
    D=A**(1/s)-a**(1/s)
    xx=np.linspace(z-eps,z+eps,1025);localH2=float(np.max(abs(P.g(xx,2)))+P.H3*eps/1024)
    sync=localH2*eps**(2-s)*min(2*A/(2-s),2*D**s/(s*(2-s)))
    xx=np.linspace(z-2*eps,z+2*eps,2049);upp=float(np.max(P.g(xx,2))+P.H3*eps/1024)
    reflection=None if upp>=0 else 4*a*upp*eps**(2-s)/(2-s)
    small=sync if reflection is None else min(sync,reflection)
    # g(x)<=m log(1+|x|)+max|coefficient|. For r>=R>=1+|z|,
    # the displayed logarithmic majorant is increasing. It must start
    # nonnegative to dominate the positive part under this formula.
    c0=2*(float(abs(P.coeff).max())+(abs(P.tail_coefficient)*P.tail_radius**(-P.m) if P.tail_radius is not None else 0.))-2*float(P.g(z));B=1+abs(z)
    condition=R>=B and 2*P.m*np.log(R)+c0+2*P.m*B/R>=0
    if not condition:raise ValueError('Increase R for the explicit far-tail bound')
    large=2*A*R**(-s)*((2*P.m*np.log(R)+c0)/s+2*P.m/s**2+2*P.m*B/(R*(s+1)))
    return {'small_sync_upper':float(sync),'small_reflection_upper':reflection,'small_selected_upper':float(small),
            'local_H2_upper':localH2,'local_gpp_upper_for_reflection':upp,'large_tail_upper':float(large)}

records=[]
for z in [float(x) for x in args.angles.split(',')]:
    matrices={'point':matrix(z,False),'rectangle':matrix(z,True)}
    for c in [float(x) for x in args.reserves.split(',')]:
        a=1-P.data['baseline']-c;A=P.data['contrast']-P.data['baseline']-c
        ext=exterior(z,a,A);drift=float(z-z*z/P.m*P.g(z,1));capture=0. if c==0 else c*P.capture(z)
        outcomes={}
        for kind,C in matrices.items():
            try:
                d=adaptive_dual_milp(C,mu,a,A) if args.adaptive_sync else dual_milp(C,mu,a,A,sync=args.sync)
                upper=d.get('solver_upper')
                d['total_generator_using_solver_upper']=None if upper is None or not np.isfinite(upper) else drift+capture+ext['small_selected_upper']+ext['large_tail_upper']+upper
                outcomes[kind]=d
            except Exception as exc:outcomes[kind]={'error':str(exc)}
        rec={'z':z,'reserve':c,'lower':a,'upper':A,'transport':drift,'capture':capture,'exterior':ext,'outcomes':outcomes,'elapsed_seconds':time.monotonic()-start}
        records.append(rec);print(json.dumps(rec),flush=True)
        save_json({'status':'paired-even-mass physical-bin diagnostic; rectangle interpolation errors included but floating evaluations and MILP bounds not interval-certified',
             'source':args.source,'settings':vars(args),'edges':edges.tolist(),'stable_bin_masses':mu.tolist(),
             'derivative_bounds':{'H2':P.H2,'H3':P.H3},'records':records,'elapsed_seconds':time.monotonic()-start})
