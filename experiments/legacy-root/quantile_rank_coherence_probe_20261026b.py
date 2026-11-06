"""QRC finite-state rank-coherence diagnostic; all arithmetic is floating."""
import argparse,json,time
from pathlib import Path
import numpy as np
from spline_profile_tools_20261026b import Profile

p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--angles',default='-3,-2,-1,0,1,2,3');p.add_argument('--reserves',default='.125,.5,.875');p.add_argument('--cells',type=int,default=48);p.add_argument('--step',type=float,default=.1);p.add_argument('--radius',type=float,default=8.);p.add_argument('--output',default='quantile_rank_coherence_probe_20261026b.json');args=p.parse_args()
started=time.monotonic();profile=Profile(args.source);s=profile.sigma;contrast=profile.data['contrast'];baseline=profile.data['baseline'];N=args.cells
angles=[float(x) for x in args.angles.split(',')];reserves=[float(x) for x in args.reserves.split(',')]
vedges=np.linspace(args.radius,-args.radius,int(np.ceil(2*args.radius/args.step))+1);dv=vedges[0]-vedges[1];dt=s*dv;decay=np.exp(-dt);rhi=np.exp(vedges[:-1]);rlo=np.exp(vedges[1:]);rm=np.sqrt(rhi*rlo);qmass=(rlo**(-s)-rhi**(-s))/s
records=[]
for c in reserves:
    a=1-baseline-c;A=contrast-baseline-c;l=a**(1/s);h=A**(1/s);D=h-l
    ub=np.linspace(l,h,N+1);be=np.sort(ub**(-s));bc=(be[:-1]+be[1:])/2;uc=bc**(-1/s)
    jlo=decay*be[:-1]+(1-decay)/A;jhi=decay*be[1:]+(1-decay)/a
    lo=np.maximum(0,np.searchsorted(be,jlo,side='right')-1);hi=np.minimum(N,np.searchsorted(be,jhi,side='left')+1)
    hull_lo=np.minimum(be[:-1],jlo);hull_hi=np.maximum(be[1:],jhi)
    umin=hull_hi**(-1/s);umax=hull_lo**(-1/s)
    def reachable(V):
        rows=np.stack([V[lo[i]:hi[i],:].max(axis=0) for i in range(N)])
        return np.stack([rows[:,lo[j]:hi[j]].max(axis=1) for j in range(N)],axis=1)
    for z in angles:
        g=float(profile.g(z));V=np.zeros((N,N));U=np.zeros((N,N));independent=0.;independent_upper=0.
        for k in range(len(rm)-1,-1,-1):
            x=rm[k]*uc
            d=x[:,None]-x[None,:];ss=x[:,None]+x[None,:]
            stage=np.minimum(profile.g(z+d)+profile.g(z-d)-2*g,profile.g(z+ss)+profile.g(z-ss)-2*g)*qmass[k]
            low=rlo[k]*umin;high=rhi[k]*umax;center=(low+high)/2;half=(high-low)/2
            dc=center[:,None]-center[None,:];sc=center[:,None]+center[None,:]
            lipschitz=min(2*profile.H1,4*profile.H2*h*rhi[k])
            stageup=(np.minimum(profile.g(z+dc)+profile.g(z-dc)-2*g,profile.g(z+sc)+profile.g(z-sc)-2*g)+lipschitz*(half[:,None]+half[None,:]))*qmass[k]
            V=stage+reachable(V);U=stageup+reachable(U);independent+=float(stage.max());independent_upper+=float(stageup.max())
        Rsmall=rlo[-1];Rlarge=rhi[0];gpp=float(profile.g(z,2))
        small=(D*D if gpp>=0 else 4*l*l)*gpp*Rsmall**(2-s)/(2-s)+profile.H3*(2*h)**3*Rsmall**(3-s)/(3*(3-s))
        tail=Rlarge**(-s)*((2*profile.m*np.log(D*Rlarge)+2*np.abs(profile.coeff).sum()+2*profile.m-2*g)/s+2*profile.m/s**2+2*profile.m*(1+abs(z))/(D*Rlarge*s))
        tail=max(tail,0.);capture=profile.capture(z)*c;transport=z-z*z/profile.m*float(profile.g(z,1))
        rec={'z':z,'reserve':c,'nominal_dp':float(V.max()),'nominal_independent_rank':independent,'stage_enclosed_dp':float(U.max()),'stage_enclosed_independent_rank':independent_upper,'small_rank_upper':float(small),'large_rank_upper':float(tail),'capture':capture,'transport':transport,'nominal_generator':float(transport+capture+V.max()+small+tail),'stage_enclosed_generator':float(transport+capture+U.max()+small+tail),'elapsed_seconds':time.monotonic()-started}
        records.append(rec);print(json.dumps(rec),flush=True)
        out={'status':'floating QRC diagnostic; nominal DP is not a bound; stage-enclosed DP follows QRC3 but arithmetic/profile/flow evaluation is not interval-certified','source':args.source,'settings':vars(args),'derivative_bounds':{'H1':profile.H1,'H2':profile.H2,'H3':profile.H3},'records':records,'elapsed_seconds':time.monotonic()-started}
        Path(args.output).write_text(json.dumps(out,indent=2))
