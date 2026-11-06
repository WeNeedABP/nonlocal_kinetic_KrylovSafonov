"""Finite rank-transport diagnostic for constant-amplitude remainders.

Uses unequal exact dq cell masses, product off-diagonal couplings, and
same-rank QSR diagonals. Neither a robust kernel bound nor a certificate.
"""
import argparse, json, time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from spline_profile_tools_20261026b import Profile

p=argparse.ArgumentParser();p.add_argument('source')
p.add_argument('--angles',default='-3,-2,-1,0,1,2,3')
p.add_argument('--reserves',default='.125,.5,.875')
p.add_argument('--cells',type=int,default=64)
p.add_argument('--signed',action='store_true')
p.add_argument('--order',type=int,default=4)
p.add_argument('--check-order',type=int,default=12)
p.add_argument('--rmin',type=float,default=.025)
p.add_argument('--rmax',type=float,default=40.)
p.add_argument('--output',default='whole_rank_transport_probe_20261026b.json')
args=p.parse_args();start=time.monotonic();P=Profile(args.source)
s=P.sigma;N=args.cells;contrast=P.data['contrast'];base=P.data['baseline']
angles=[float(x) for x in args.angles.split(',')]
reserves=[float(x) for x in args.reserves.split(',')]
qe=np.geomspace(args.rmax**(-s)/s,args.rmin**(-s)/s,N+1)
mass=np.diff(qe);total=mass.sum();normmass=mass/total
NN=2*N if args.signed else N
allmass=np.tile(mass,2) if args.signed else mass
total=allmass.sum();normmass=allmass/total
rows=np.repeat(np.arange(NN),NN);cols=np.tile(np.arange(NN),NN);ind=np.arange(NN*NN)
Aeq=coo_matrix((np.ones(2*NN*NN),(np.r_[rows,NN+cols],np.r_[ind,ind])),shape=(2*NN,NN*NN)).tocsr()
def matrix(z,k0,k1,order):
    nodes,w=leggauss(order);u=(nodes+1)/2;w=w/2
    q=qe[:-1,None]+mass[:,None]*u
    x0=(k0/(s*q))**(1/s);x1=(k1/(s*q))**(1/s);g=P.g(z)
    d=x0[:,None,:,None]-x1[None,:,None,:]
    sm=x0[:,None,:,None]+x1[None,:,None,:]
    cost=np.minimum(P.g(z+d)+P.g(z-d)-2*g,P.g(z+sm)+P.g(z-sm)-2*g)
    C=np.einsum('a,b,ijab->ij',w,w,cost)
    d=x0-x1;sm=x0+x1
    diag=np.minimum(P.g(z+d)+P.g(z-d)-2*g,P.g(z+sm)+P.g(z-sm)-2*g)@w
    np.fill_diagonal(C,diag)
    if args.signed:
        sx0=np.r_[x0,-x0];sx1=np.r_[x1,-x1]
        diff=sx0[:,None,:,None]-sx1[None,:,None,:]
        C=np.einsum('a,b,ijab->ij',w,w,P.g(z+diff)-g)
        for e0 in [0,1]:
            for e1 in [0,1]:
                same=P.g(z+(-1)**e0*x0-(-1)**e1*x1)-g
                C[np.arange(N)+e0*N,np.arange(N)+e1*N]=same@w
    return C,diag
def qsr_outer(z,k0,k1):
    # Two radial intervals outside the reassigned band, plus signed tiny-rank
    # leading term. Large-tail/radial errors remain unverified diagnostics.
    ans=0.;l=k0**(1/s);h=k1**(1/s);g=P.g(z)
    for a,b in [(-12,np.log(args.rmin)),(np.log(args.rmax),12)]:
        e=np.linspace(a,b,max(2,int(np.ceil((b-a)/.02))+1));t=(e[:-1]+e[1:])/2;r=np.exp(t)
        d=(l-h)*r;sm=(l+h)*r
        f=np.minimum(P.g(z+d)+P.g(z-d)-2*g,P.g(z+sm)+P.g(z-sm)-2*g)
        ans+=f@(np.diff(e)*np.exp(-s*t))
    gpp=P.g(z,2);c=(l-h)**2 if gpp>=0 else (l+h)**2
    ans+=c*gpp*np.exp(-12*(2-s))/(2-s)
    return float(ans)

records=[]
for c in reserves:
    a=1-base-c;A=contrast-base-c
    amps=np.linspace(a,A,3)
    for k0,k1 in [(x,y) for i,x in enumerate(amps) for y in amps[i:]]:
      for z in angles:
        C,diag=matrix(z,k0,k1,args.order)
        lp=linprog(C.ravel(),A_eq=Aeq,b_eq=np.r_[normmass,normmass],bounds=(0,None),method='highs')
        if not lp.success:raise RuntimeError(lp.message)
        flow=lp.x.reshape(NN,NN)*total
        Ccheck,dcheck=matrix(z,k0,k1,args.check_order)
        qsr=float(mass@dcheck);cost=float(np.sum(flow*Ccheck));outside=qsr_outer(z,k0,k1)
        drift=float(z-z*z/P.m*P.g(z,1));capture=c*P.capture(z)
        residual=float(max(np.max(abs(flow.sum(0)-allmass)),np.max(abs(flow.sum(1)-allmass))))
        rec={'z':z,'reserve':c,'amplitude0':float(k0),'amplitude1':float(k1),
             'qsr_band':qsr,'assignment_band_lp':float(lp.fun*total),'assignment_band_checked':cost,
             'assignment_gain_checked':qsr-cost,'outside_band_qsr_approx':outside,
             'capture':capture,'transport':drift,'qsr_generator_approx':drift+capture+outside+qsr,
             'assignment_generator_approx':drift+capture+outside+cost,
             'flow_marginal_residual':residual,'offdiagonal_mass':float(flow.sum()-np.trace(flow)),
             'elapsed_seconds':time.monotonic()-start}
        records.append(rec);print(json.dumps(rec),flush=True)
        out={'status':'constant-radial-amplitude floating rank-transport diagnostic; not a uniform-kernel bound or numerical certificate',
             'source':args.source,'settings':vars(args),'records':records,'elapsed_seconds':time.monotonic()-start}
        Path(args.output).write_text(json.dumps(out,indent=2))
