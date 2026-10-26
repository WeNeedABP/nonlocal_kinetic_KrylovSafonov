"""Dense fixed-policy reevaluation; numerical diagnostics, not certification."""
from pathlib import Path
import json,time,argparse
import numpy as np
from numpy.polynomial.legendre import leggauss

p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--rank',type=int,default=96);p.add_argument('--angular-step',type=float,default=.05);p.add_argument('--radial-step',type=float,default=.08);p.add_argument('--product-order',type=int,default=20);p.add_argument('--scaled-capture',action='store_true');p.add_argument('--output',default='rankwise_spline_dense_check_20261026b.json');args=p.parse_args()
start=time.monotonic(); src=json.loads(Path(args.source).read_text())
sigma=src['sigma'];m=1+sigma;contrast=src['contrast'];baseline=src['baseline'];reserves=np.array(src['reserves'])
centers=np.array(src['centers']); step=src['spline_step']; coeff=np.array(src['history'][-1]['coefficients']); ncoef=len(coeff)
def evaluate(x,order=0):
    x=np.asarray(x); u0=np.maximum(1-x*x/9,0); chi=u0**4; cp=-8*x/9*u0**3; cpp=-8/9*u0**3+48*x*x/81*u0**2
    P=x*x+chi; Pp=2*x+cp; Ppp=2+cpp
    if order==0: out=(m/2)*np.log(P)
    elif order==1:out=(m/2)*Pp/P
    else:out=(m/2)*(Ppp/P-(Pp/P)**2)
    t=(np.arcsinh(x)-centers[0])/step; k=np.floor(t).astype(int)
    for off in [-1,0,1,2]:
        j=k+off; valid=(j>=0)&(j<ncoef); cj=coeff[np.clip(j,0,ncoef-1)]*valid
        a=t-j; u=np.abs(a)
        B=np.where(u<1,2/3-u*u+u**3/2,np.where(u<2,(2-u)**3/6,0))
        Bp=np.where(u<1,-2*u+1.5*u*u,np.where(u<2,-(2-u)**2/2,0))*np.sign(a)/step
        if order==0:out=out+cj*B
        elif order==1:out=out+cj*Bp/np.sqrt(1+x*x)
        else:
            Bpp=np.where(u<1,-2+3*u,np.where(u<2,2-u,0))/step**2
            out=out+cj*(Bpp/(1+x*x)-Bp*x/(1+x*x)**1.5)
    return out

zold=np.array(src['collocation']); schemes=np.array(src['final_schemes']);plans=src['final_plans'];labels=src['exact_controls']
grid=np.unique(np.r_[zold,np.sinh(np.arange(-6,6+args.angular_step/2,args.angular_step)),np.arange(-14,14+args.angular_step/2,args.angular_step)])
logedges=np.arange(-12,12+args.radial_step/2,args.radial_step); logr=(logedges[:-1]+logedges[1:])/2;r=np.exp(logr);rw=np.diff(logedges)*np.exp(-sigma*logr);rmin=np.exp(logedges[0]);rmax=np.exp(logedges[-1])
M=args.rank; ds=np.arange(M+1)/M; ss=np.arange(2*M+1)/(2*M); oid=np.minimum(np.arange(2*M+1),2*M-np.arange(2*M+1))
edges=np.array(src['edges']);nodes,qw=leggauss(args.product_order);un=(nodes+1)/2;qw=qw/2
pos=(edges[:-1,None]**(-sigma)*(1-un)+edges[1:,None]**(-sigma)*un)**(-1/sigma)
samples=np.r_[-pos[::-1,::-1],pos]
results=[]
abscoeff=float(np.abs(coeff).sum());cmax=float(np.abs(coeff).max())
padded=np.pad(coeff,(4,4)); D1=float(np.max(np.abs(np.diff(padded)))); D2=float(np.max(np.abs(np.diff(padded,n=2)))); D3=float(np.max(np.abs(np.diff(padded,n=3))))
H1=m+D1/step; H2=3*m+D2/step**2+D1/step; L3=40*m+D3/step**3+3*D2/step**2+D1/step
for idx,z in enumerate(grid):
    near=int(np.argmin(np.abs(zold-z))); scheme=int(schemes[near]); plan=plans[near]; g=float(evaluate(z)); gp=float(evaluate(z,1)); gpp=float(evaluate(z,2))
    capture_scale=1.
    if 'exact_index' in plan:
        lab=labels[plan['exact_index']]
        if lab[0]=='sync':capture=0.
        elif lab[0]=='kp6':
            a=z-lab[1]
            capture=0. if abs(a)<=.2 else 2**sigma/sigma*abs(a)**(-sigma)*(evaluate(z+a)+evaluate(z-a)-2*g)
        else:
            k,a=lab[1:]; rate=2**(1+sigma)/sigma*abs(a)**(-sigma)*((k-1)**(-sigma)-k**(-sigma))
            capture=rate*((k-1)*(evaluate(z-a)-g)+evaluate(z+(k-1)*a)-g)
    else:
        ii=np.array(plan['rows']);jj=np.array(plan['cols']);mass=np.array(plan['mass']); off=(ii!=jj);ii=ii[off];jj=jj[off];mass=mass[off]
        delta=samples[ii,:,None]-samples[jj,None,:]
        costs=np.einsum('a,b,lab->l',qw,qw,evaluate(z+delta)-g)
        capture=float(mass@costs)
        if args.scaled_capture and zold[near]!=0:
            theta=z/zold[near]
            if .5<=theta<=2:
                scaled=float(mass@np.einsum('a,b,lab->l',qw,qw,evaluate(z+theta*delta)-g))*theta**(-sigma)
                if scaled<capture:capture=scaled;capture_scale=float(theta)
    if scheme==0:
        arr=np.maximum(evaluate(z+r)+evaluate(z-r)-2*g,0)
        radial=(contrast-1)*float(arr@rw)
        core=(contrast-1)*max(gpp,0)*rmin**(2-sigma)/(2-sigma)
        core_error=(contrast-1)*L3*rmin**(3-sigma)/(3*(3-sigma))
        D=1.; tailmult=contrast-1
        rank_error=0.
    else:
        c=reserves[scheme];l=(1-baseline-c)**(1/sigma);h=(contrast-baseline-c)**(1/sigma);D=h-l
        dv=r[:,None]*D*ds[None,:]; sv=r[:,None]*(2*l+2*D*ss[None,:])
        dd=evaluate(z+dv)+evaluate(z-dv)-2*g; sd=evaluate(z+sv)+evaluate(z-sv)-2*g
        om=np.maximum.accumulate(np.maximum(dd,0),axis=1)
        envelope=np.max(np.minimum(sd,om[:,oid]),axis=1)
        radial=float(envelope@rw)
        core=(D*D if gpp>=0 else 4*l*l)*gpp*rmin**(2-sigma)/(2-sigma)
        core_error=L3*(2*h)**3*rmin**(3-sigma)/(3*(3-sigma))
        tailmult=1.
        rank_error=(D/M)*(4*H2*h)**(sigma-1)*(2*H1)**(2-sigma)*(1/(2-sigma)+1/(sigma-1))
    tail=tailmult*rmax**(-sigma)*((2*m*np.log(D*rmax)+2*abscoeff+2*m-2*g)/sigma+2*m/sigma**2+2*m*(1+abs(z))/(D*rmax*sigma))
    transport=z-z*z/m*gp
    gen=transport+reserves[scheme]*capture+radial+core
    upper_extra=core_error+max(tail,0)
    results.append({'z':float(z),'source_angle':float(zold[near]),'scheme':scheme,'capture_scale':capture_scale,'transport':float(transport),'capture':float(reserves[scheme]*capture),'rank_midpoint_integral':radial,'small_rank_leading':float(core),'analytic_core_error_bound':float(core_error),'analytic_far_tail_upper':float(max(tail,0)),'global_rank_grid_error_bound':float(rank_error),'generator_approx':float(gen),'plus_analytic_core_tail':float(gen+upper_extra),'plus_analytic_core_tail_rank':float(gen+upper_extra+rank_error)})
    if idx%100==0:print(json.dumps({'processed':idx,'total':len(grid),'elapsed_seconds':time.monotonic()-start}),flush=True)
weight=(1+grid*grid)**(-sigma/2);vals=np.array([a['generator_approx'] for a in results]);extras=np.array([a['plus_analytic_core_tail'] for a in results])
out={'status':'dense floating fixed-policy reevaluation; angle/radial/product/arithmetic errors remain unverified','source':args.source,'settings':vars(args),'derivative_bounds':{'H1':H1,'H2':H2,'H3':L3},'samples':results,'sampled_margin':float(-np.max(vals/weight)),'sampled_margin_with_analytic_core_tail':float(-np.max(extras/weight)),'sampled_margin_with_analytic_core_tail_rank':float(-np.max(np.array([x['plus_analytic_core_tail_rank'] for x in results])/weight)),'worst_indices':np.argsort(extras/weight)[-15:][::-1].tolist(),'elapsed_seconds':time.monotonic()-start}
Path(args.output).write_text(json.dumps(out,indent=2));print(json.dumps({k:out[k] for k in ['sampled_margin','sampled_margin_with_analytic_core_tail','sampled_margin_with_analytic_core_tail_rank','elapsed_seconds']}),flush=True)
