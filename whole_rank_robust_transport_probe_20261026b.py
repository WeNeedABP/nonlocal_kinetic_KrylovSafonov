"""Sampled robust rectangle envelopes for whole-rank product transport.

Finite diagnostic. Sampled rectangle maxima and quadrature are not upper
bounds without their additional errors; this program makes no certificate.
"""
import argparse,json,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from spline_profile_tools_20261026b import Profile
p=argparse.ArgumentParser();p.add_argument('source')
p.add_argument('--angles',default='-3,-2,-1,0,1,2,3')
p.add_argument('--reserves',default='.125,.5,.875')
p.add_argument('--signed',action='store_true');p.add_argument('--gauge-offset',type=float,default=0.)
p.add_argument('--cells',type=int,default=40);p.add_argument('--levels',type=int,default=7)
p.add_argument('--order',type=int,default=2);p.add_argument('--check-levels',type=int,default=13)
p.add_argument('--check-order',type=int,default=4)
p.add_argument('--rmin',type=float,default=.025);p.add_argument('--rmax',type=float,default=40.)
p.add_argument('--output',default='whole_rank_robust_transport_probe_20261026b.json')
args=p.parse_args();start=time.monotonic();P=Profile(args.source);s=P.sigma;N=args.cells
qe=np.geomspace(args.rmax**(-s)/s,args.rmin**(-s)/s,N+1);mass=np.diff(qe);total=mass.sum()
NN=2*N if args.signed else N;allmass=np.tile(mass,2) if args.signed else mass;total=allmass.sum()
rows=np.repeat(np.arange(NN),NN);cols=np.tile(np.arange(NN),NN);ind=np.arange(NN*NN)
Aeq=coo_matrix((np.ones(2*NN*NN),(np.r_[rows,NN+cols],np.r_[ind,ind])),shape=(2*NN,NN*NN)).tocsr()
def rectangle(z,r0,r1,l,h,levels):
    # Broadcast the radius arrays; scan kernel-amplitude grid to avoid a
    # prohibitively large extra two-dimensional grid in memory.
    out=np.full(np.broadcast_shapes(np.shape(r0),np.shape(r1)),-np.inf);g=P.g(z)
    for u in np.linspace(l,h,levels):
      for v in np.linspace(l,h,levels):
        x=u*r0;y=v*r1;d=x-y;sm=x+y
        val=np.minimum(P.g(z+d)+P.g(z-d)-2*g,P.g(z+sm)+P.g(z-sm)-2*g)
        out=np.maximum(out,val)
    return out
def signed_rectangle(z,r0,r1,l,h,levels):
    out=np.full(np.broadcast_shapes(np.shape(r0),np.shape(r1)),-np.inf);g=P.g(z);gauge=P.g(z,1)+args.gauge_offset
    for u in np.linspace(l,h,levels):
      for v in np.linspace(l,h,levels):
        d=u*r0-v*r1;out=np.maximum(out,P.g(z+d)-g-gauge*d)
    return out
def matrix(z,l,h,order,levels):
    nodes,w=leggauss(order);u=(nodes+1)/2;w=w/2
    q=qe[:-1,None]+mass[:,None]*u;r=(s*q)**(-1/s)
    C=np.einsum('a,b,ijab->ij',w,w,rectangle(z,r[:,None,:,None],r[None,:,None,:],l,h,levels))
    diag=rectangle(z,r,r,l,h,levels)@w;np.fill_diagonal(C,diag)
    if args.signed:
        sr=np.r_[r,-r]
        C=np.einsum('a,b,ijab->ij',w,w,signed_rectangle(z,sr[:,None,:,None],sr[None,:,None,:],l,h,levels))
        for e0 in [0,1]:
            for e1 in [0,1]:
                sd=signed_rectangle(z,(-1)**e0*r,(-1)**e1*r,l,h,levels)@w
                C[np.arange(N)+e0*N,np.arange(N)+e1*N]=sd
    return C,diag
def outer(z,l,h,levels=33):
    ans=0.;g=P.g(z)
    for a,b in [(-12,np.log(args.rmin)),(np.log(args.rmax),12)]:
        e=np.linspace(a,b,max(2,int(np.ceil((b-a)/.02))+1));t=(e[:-1]+e[1:])/2;r=np.exp(t)
        ans+=rectangle(z,r,r,l,h,levels)@(np.diff(e)*np.exp(-s*t))
    gpp=P.g(z,2);c=(h-l)**2 if gpp>=0 else 4*l*l
    return float(ans+c*gpp*np.exp(-12*(2-s))/(2-s))
records=[]
for c in [float(x) for x in args.reserves.split(',')]:
    l=(1-P.data['baseline']-c)**(1/s);h=(P.data['contrast']-P.data['baseline']-c)**(1/s)
    for z in [float(x) for x in args.angles.split(',')]:
        C,diag=matrix(z,l,h,args.order,args.levels)
        lp=linprog(C.ravel(),A_eq=Aeq,b_eq=np.r_[allmass/total,allmass/total],bounds=(0,None),method='highs')
        if not lp.success:raise RuntimeError(lp.message)
        flow=lp.x.reshape(NN,NN)*total;Ccheck,dcheck=matrix(z,l,h,args.check_order,args.check_levels)
        outside=outer(z,l,h);drift=float(z-z*z/P.m*P.g(z,1));capture=c*P.capture(z)
        qsr=float(mass@dcheck);cost=float(np.sum(flow*Ccheck));ii,jj=np.nonzero(flow>1e-12)
        rec={'z':z,'reserve':c,'qsr_band_check':qsr,'transport_band_lp':float(lp.fun*total),'transport_band_check':cost,
             'gain_checked':qsr-cost,'outside_qsr_sampled':outside,'capture':capture,'drift':drift,
             'qsr_generator_sampled':drift+capture+outside+qsr,'transport_generator_sampled':drift+capture+outside+cost,
             'flow_rows':ii.tolist(),'flow_cols':jj.tolist(),'flow_mass':flow[ii,jj].tolist(),
             'marginal_residual':float(max(abs(flow.sum(0)-allmass).max(),abs(flow.sum(1)-allmass).max())),
             'elapsed_seconds':time.monotonic()-start}
        records.append(rec);print(json.dumps({k:v for k,v in rec.items() if not k.startswith('flow_')}),flush=True)
        Path(args.output).write_text(json.dumps({'status':'sampled robust rectangle transport; no certified rectangle/radial/cell/angle/arithmetic errors',
            'source':args.source,'settings':vars(args),'q_edges':qe.tolist(),'records':records,'elapsed_seconds':time.monotonic()-start},indent=2))
