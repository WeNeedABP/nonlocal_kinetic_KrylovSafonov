"""Changed whole-remainder rank-assignment angular Bellman diagnostic.

All rank cells here use representative points during optimization. The
result is not an actual-product evaluation or a mathematical certificate.
"""
from pathlib import Path
import json,time,argparse
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('--cells',type=int,default=20)
p.add_argument('--levels',type=int,default=3);p.add_argument('--iterations',type=int,default=10)
p.add_argument('--angle-stride',type=int,default=1);p.add_argument('--band-log-radius',type=float,default=3.)
p.add_argument('--signed',action='store_true');p.add_argument('--fresh-floor',action='store_true');p.add_argument('--warm-start')
p.add_argument('--output',default='whole_rank_spline_policy_probe_20261026b.json')
args=p.parse_args();start=time.monotonic();seed=json.loads(Path(args.source).read_text())
s=seed['sigma'];m=1+s;contrast=seed['contrast'];base=seed['baseline'];cent=np.array(seed['centers']);step=seed['spline_step'];nb=len(cent)
allz=np.array(seed['collocation']);chosen=np.unique(np.r_[np.arange(0,len(allz),args.angle_stride),np.argmin(abs(allz))]);z=allz[chosen];n=len(z)
def val(x):
    x=np.asarray(x);u=np.maximum(1-x*x/9,0);g=m/2*np.log(x*x+u**4)
    t=abs((np.arcsinh(x)[...,None]-cent)/step)
    B=np.where(t<1,2/3-t*t+t**3/2,np.where(t<2,(2-t)**3/6,0))
    return np.concatenate([g[...,None],B],axis=-1)
def der(x):
    x=np.asarray(x);u=np.maximum(1-x*x/9,0);P=x*x+u**4;gp=m/2*(2*x-8*x/9*u**3)/P
    t=(np.arcsinh(x)[...,None]-cent)/step;a=abs(t)
    B=np.where(a<1,-2*a+1.5*a*a,np.where(a<2,-(2-a)**2/2,0))*np.sign(t)/(step*np.sqrt(1+x*x)[...,None])
    return np.concatenate([gp[...,None],B],axis=-1)
v0=val(z);dz=der(z);transport=-z[:,None]**2/m*der(z);transport[:,0]+=z
exact=[np.zeros((n,nb+1))];labels=[['sync']]
for target in [-32,-24,-16,-12,-8,-6,-4,-3,-2,-1,0,1,2,3,4,6,8,12,16,24,32]:
    d=z-target;rate=np.where(abs(d)>.2,np.maximum(abs(d),.2)**(-s)*2**s/s,0)
    exact.append(rate[:,None]*(val(target)+val(2*z-target)-2*v0));labels.append(['kp6',target])
for k in [2,3,4,6,8,12,20,32,64,128,256,512]:
  for a in np.r_[-np.geomspace(.05,64,20),np.geomspace(.05,64,20)]:
    rate=2**(1+s)/s*abs(a)**(-s)*((k-1)**(-s)-k**(-s))
    exact.append(rate*((k-1)*(val(z-a)-v0)+val(z+(k-1)*a)-v0));labels.append(['cycle',k,float(a)])
exact=np.stack(exact,axis=1)
# Reuse each source angle's actual floor-product plan as an additional
# candidate, while also reoptimizing over the exact KP6/KP13 controls.
nodes,w=leggauss(8);u=(nodes+1)/2;w=w/2;edges=np.array(seed['edges'])
pos=(edges[:-1,None]**(-s)*(1-u)+edges[1:,None]**(-s)*u)**(-1/s);samples=np.r_[-pos[::-1,::-1],pos]
fixed=[]
for i,j in enumerate(chosen):
    pl=seed['final_plans'][j]
    if 'exact_index' in pl:fixed.append(np.zeros(nb+1));continue
    ii=np.array(pl['rows']);jj=np.array(pl['cols']);mass=np.array(pl['mass']);ok=ii!=jj;ii=ii[ok];jj=jj[ok];mass=mass[ok]
    d=samples[ii,:,None]-samples[jj,None,:]
    fixed.append(np.einsum('l,a,b,labc->c',mass,w,w,val(z[i]+d)-v0[i]))
fixed=np.array(fixed)
floormass=(edges[:-1]**(-s)-edges[1:]**(-s))/s;floormass=np.r_[floormass[::-1],floormass];NF=len(floormass)
fi=np.arange(NF*NF);fr=np.repeat(np.arange(NF),NF);fc=np.tile(np.arange(NF),NF)
FA=coo_matrix((np.ones(2*NF*NF),(np.r_[fr,NF+fc],np.r_[fi,fi])),shape=(2*NF,NF*NF)).tocsr()
fdiff=samples[:,None,:,None]-samples[None,:,None,:]
def scalarval(x,prof):
    x=np.asarray(x);u=np.maximum(1-x*x/9,0);out=m/2*np.log(x*x+u**4)
    t=(np.arcsinh(x)-cent[0])/step;k=np.floor(t).astype(int)
    for off in [-1,0,1,2]:
        j=k+off;valid=(j>=0)&(j<nb);a=abs(t-j)
        B=np.where(a<1,2/3-a*a+a**3/2,np.where(a<2,(2-a)**3/6,0))
        out+=prof[1:][np.clip(j,0,nb-1)]*valid*B
    return out
N=args.cells;ids=np.arange(N*N);rr=np.repeat(np.arange(N),N);cc=np.tile(np.arange(N),N)
Aeq=coo_matrix((np.ones(2*N*N),(np.r_[rr,N+cc],np.r_[ids,ids])),shape=(2*N,N*N)).tocsr()
NS=2*N;si=np.arange(NS*NS);sr=np.repeat(np.arange(NS),NS);sc=np.tile(np.arange(NS),NS)
SA=coo_matrix((np.ones(2*NS*NS),(np.r_[sr,NS+sc],np.r_[si,si])),shape=(2*NS,NS*NS)).tocsr()
reserves=[0.,.125,.5,.875];levels=np.linspace(0,1,args.levels);pair=np.array([(x,y) for x in levels for y in levels])
tedges=np.linspace(-10,12,111);tr=(tedges[:-1]+tedges[1:])/2;rad=np.exp(tr);rw=np.diff(tedges)*np.exp(-s*tr)
cache=[]
for i,zi in enumerate(z):
    scale=max(1.,abs(zi));lo=scale*np.exp(-args.band_log_radius);hi=scale*np.exp(args.band_log_radius)
    qe=np.geomspace(hi**(-s)/s,lo**(-s)/s,N+1);mass=np.diff(qe);r=(s*((qe[1:]+qe[:-1])/2))**(-1/s)
    keep=(rad<lo)|(rad>hi);ro=rad[keep];wo=rw[keep]
    # Outside integration is midpoint diagnostic; band edges are not forced
    # to coincide with this grid, so there is also a boundary-cell error.
    old=(val(zi+rad)+val(zi-rad)-2*v0[i])*(contrast-1)
    cache.append((qe,mass,r,ro,wo,old))

def rank_arrays(i,c):
    zi=z[i];qe,mass,r,ro,wo,old=cache[i];l=(1-base-c)**(1/s);h=(contrast-base-c)**(1/s)
    u=l+(h-l)*pair[:,0];v=l+(h-l)*pair[:,1]
    x=r[:,None,None]*u;y=r[None,:,None]*v
    d=x-y;sm=x+y
    bd=val(zi+d)+val(zi-d)-2*v0[i];bs=val(zi+sm)+val(zi-sm)-2*v0[i]
    od=ro[:,None]*(u-v);os=ro[:,None]*(u+v)
    outd=val(zi+od)+val(zi-od)-2*v0[i];outs=val(zi+os)+val(zi-os)-2*v0[i]
    return bd,bs,outd,outs

def policy(prof):
    selected=[];plans=[];gens=[]
    for i,zi in enumerate(z):
        qe,mass,r,ro,wo,old=cache[i];ex=exact[i]@prof;j=int(ex.argmin());ctrl=exact[i,j];clabel={'exact_index':j}
        if fixed[i]@prof<ex[j]:ctrl=fixed[i];clabel={'source_floor_plan':int(chosen[i])}
        if args.fresh_floor:
            FC=np.einsum('a,b,ijab->ij',w,w,scalarval(zi+fdiff,prof)-scalarval(zi,prof));np.fill_diagonal(FC,0.)
            flp=linprog(FC.ravel(),A_eq=FA,b_eq=np.r_[floormass,floormass],bounds=(0,None),method='highs')
            if not flp.success:raise RuntimeError(flp.message)
            if flp.fun<ctrl@prof:
                ff=flp.x.reshape(NF,NF);ii,jj=np.nonzero((ff>1e-12)&(~np.eye(NF,dtype=bool)));fm=ff[ii,jj]
                dd=samples[ii,:,None]-samples[jj,None,:]
                ctrl=np.einsum('l,a,b,labc->c',fm,w,w,val(zi+dd)-v0[i]);clabel={'fresh_floor_rows':ii.tolist(),'fresh_floor_cols':jj.tolist(),'fresh_floor_mass':fm.tolist()}
        oldgen=float(ctrl@prof+np.maximum(old@prof,0)@rw)
        best=(oldgen,ctrl,old[:,None,:],rw,{'reserve':1.,'old_scheme':True,'floor':clabel})
        for c in reserves:
            bd,bs,od,os=rank_arrays(i,c)
            br=np.where((bs@prof<bd@prof)[...,None],bs,bd)
            outer=np.where((os@prof<od@prof)[...,None],os,od)
            C=(br@prof).max(axis=2);tot=mass.sum()
            lp=linprog(C.ravel(),A_eq=Aeq,b_eq=np.r_[mass/tot,mass/tot],bounds=(0,None),method='highs')
            if not lp.success:raise RuntimeError(lp.message)
            flow=lp.x.reshape(N,N)*tot;ii,jj=np.nonzero(flow>1e-13);fm=flow[ii,jj]
            blocks=np.concatenate([br[ii,jj],outer]);weights=np.r_[fm,wo]
            gen=float(c*(ctrl@prof)+np.max(blocks@prof,axis=1)@weights)
            if gen<best[0]:
                best=(gen,c*ctrl,blocks,weights,{'reserve':c,'old_scheme':False,'kind':'central','floor':clabel,'rows':ii.tolist(),'cols':jj.tolist(),'mass':fm.tolist(),'q_edges':qe.tolist()})
            if args.signed:
                l=(1-base-c)**(1/s);h=(contrast-base-c)**(1/s);ur=l+(h-l)*pair[:,0];vr=l+(h-l)*pair[:,1]
                rsigned=np.r_[r,-r];diff=rsigned[:,None,None]*ur-rsigned[None,:,None]*vr
                SB=val(zi+diff)-v0[i]-diff[...,None]*dz[i]
                SC=(SB@prof).max(axis=2);smass=np.tile(mass,2);stot=smass.sum()
                slp=linprog(SC.ravel(),A_eq=SA,b_eq=np.r_[smass/stot,smass/stot],bounds=(0,None),method='highs')
                if not slp.success:raise RuntimeError(slp.message)
                sf=slp.x.reshape(NS,NS)*stot;sii,sjj=np.nonzero(sf>1e-13);sfm=sf[sii,sjj]
                sblocks=np.concatenate([SB[sii,sjj],outer]);sweights=np.r_[sfm,wo]
                sg=float(c*(ctrl@prof)+np.max(sblocks@prof,axis=1)@sweights)
                if sg<best[0]:best=(sg,c*ctrl,sblocks,sweights,{'reserve':c,'old_scheme':False,'kind':'signed','floor':clabel,'rows':sii.tolist(),'cols':sjj.tolist(),'mass':sfm.tolist(),'q_edges':qe.tolist()})
        g,ctrl,blocks,weights,pl=best
        if pl['old_scheme']:
            blocks=np.concatenate([blocks,np.zeros_like(blocks)],axis=1)
        selected.append((transport[i]+ctrl,blocks,weights));plans.append(pl);gens.append(g+transport[i]@prof)
    return selected,plans,np.array(gens)

cp=np.array((json.loads(Path(args.warm_start).read_text()) if args.warm_start else seed)['history'][-1]['coefficients']);history=[];weight=(1+z*z)**(-s/2)
for it in range(args.iterations):
    prof=np.r_[1.,cp];blocks,plans,gen=policy(prof);cuts=[];trial=prof.copy()
    for inner in range(80):
        act=[]
        for lin,B,wg in blocks:
            k=(B@trial).argmax(axis=1);act.append(lin+wg@B[np.arange(len(wg)),k])
        cuts.append(np.array(act));C=np.concatenate(cuts);ww=np.tile(weight,len(cuts))
        lp=linprog(np.r_[np.zeros(nb),-1.],A_ub=np.c_[C[:,1:]/ww[:,None],np.ones(len(C))],b_ub=-C[:,0]/ww,bounds=[(-100,100)]*nb+[(-500,100)],method='highs')
        if lp.x is None:raise RuntimeError(lp.message)
        trial=np.r_[1.,lp.x[:nb]]
        exactgen=np.array([lin@trial+np.max(B@trial,axis=1)@wg for lin,B,wg in blocks]);violation=float(max(exactgen/weight+lp.x[nb]))
        if violation<1e-6:break
    cp=trial[1:];margin=float(-max(exactgen/weight))
    rec={'iteration':it,'margin_frozen_policy':margin,'inner_iterations':inner+1,'pre_update_margin':float(-max(gen/weight)),
         'signed_angles':sum(x.get('kind')=='signed' for x in plans),'assignment_angles':sum(not x['old_scheme'] for x in plans),'zero_reserve_angles':sum(x['reserve']==0 for x in plans),
         'coefficients':cp.tolist(),'elapsed_seconds':time.monotonic()-start}
    history.append(rec);print(json.dumps({k:v for k,v in rec.items() if k!='coefficients'}),flush=True)
    out={'status':'finite representative-rank robust transport policy; not product-cell or continuum certified','source':args.source,'settings':vars(args),
         'sigma':s,'contrast':contrast,'baseline':base,'centers':cent.tolist(),'spline_step':step,'collocation':z.tolist(),'exact_controls':labels,'history':history,'plans_for_preceding_profile':plans}
    Path(args.output).write_text(json.dumps(out,indent=2))
    if it>0 and abs(history[-1]['margin_frozen_policy']-history[-2]['margin_frozen_policy'])<1e-9:break
blocks,plans,gen=policy(np.r_[1.,cp]);out.update(final_plans=plans,final_generators=gen.tolist(),final_sampled_margin=float(-max(gen/weight)),elapsed_seconds=time.monotonic()-start)
Path(args.output).write_text(json.dumps(out,indent=2));print('FINAL',out['final_sampled_margin'],flush=True)
