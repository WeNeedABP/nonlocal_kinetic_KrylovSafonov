#!/usr/bin/env python3
"""Sparse, adaptive candidate search with exact full-Cauchy band symbols.

Version 4: audited v3 algebra on a pool augmented by continuous peak witnesses.
The extra deterministic/random samples are still not a continuum certificate.
Diagnostic floating arithmetic only.  A fixed finite band library is used in
each run, and its size must grow in an asymptotic experiment.  Cubic Hermite
time pieces share nodal values and physical slopes, so their rational export
is EXACTLY C1. Source constraints are sampled and augmented by a finer grid;
the separate exact support certificate is required for continuum claims.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from math import comb, pi
from pathlib import Path
import time
import numpy as np
from scipy import sparse
from scipy.optimize import linprog


def bernstein(degree,t):
    t=np.asarray(t)
    b=np.stack([comb(degree,j)*t**j*(1-t)**(degree-j)
                for j in range(degree+1)],axis=-1)
    if not degree:return b,np.zeros_like(b)
    a=np.stack([comb(degree-1,j)*t**j*(1-t)**(degree-1-j)
                for j in range(degree)],axis=-1)
    return b,degree*(np.pad(a,((0,0),(1,0)))-np.pad(a,((0,0),(0,1))))


class Space:
    def __init__(self,args):
        self.args=args;self.knot_count=args.pieces;self.radius=args.radius
        self.ns=list(range(1,args.mx+1))
        if args.odd_spatial:self.ns=[n for n in self.ns if n%2]
        self.modes=[(0,m) for m in range(args.mv+1)]
        self.modes += [(n,m) for n in self.ns for m in range(-args.mv,args.mv+1)]
        self.n=np.array([x[0] for x in self.modes]);self.m=np.array([x[1] for x in self.modes])
        self.am=np.abs(self.m);self.nb=len(self.modes);self.nf=2*(args.pieces+1)
        self.nc=self.nf*self.nb;self.k=2*pi*args.frequency

    def time_data(self,t):
        t=np.asarray(t);index=np.minimum((t*self.knot_count).astype(int),self.knot_count-1)
        local=t*self.knot_count-index;b,db=bernstein(3,local)
        weights=np.stack([b[:,0]+b[:,1],b[:,1],b[:,2]+b[:,3],-b[:,2]],axis=1)
        dweights=self.knot_count*np.stack([db[:,0]+db[:,1],db[:,1],db[:,2]+db[:,3],-db[:,2]],axis=1)
        ids=2*index[:,None]+np.arange(4)
        return ids,weights,dweights

    def phase_data(self,phase,v):
        angle=np.asarray(phase)[:,None]*self.n+pi*np.asarray(v)[:,None]*self.m/self.radius
        cs=np.cos(angle);dx=-self.k*self.n*np.sin(angle)
        return cs,dx

    def data(self,points):
        t,phase,v=points.T;ids,b,db=self.time_data(t);cs,dx=self.phase_data(phase,v)
        value=b[:,:,None]*cs[:,None,:]
        tr=db[:,:,None]*cs[:,None,:]+b[:,:,None]*(v[:,None]*dx)[:,None,:]
        return ids,b,db,cs,dx,value,tr

    def matrix(self,data,ids):
        indices=(ids[:,:,None]*self.nb+np.arange(self.nb)).reshape(-1)
        ptr=np.arange(len(ids)+1)*(4*self.nb)
        answer=sparse.csr_matrix((data.reshape(-1),indices,ptr),shape=(len(ids),self.nc))
        answer.eliminate_zeros()
        return answer

    def target(self):
        if self.args.target_kind=='time':
            gap=Fraction(self.args.time_gap)
            exact=[[Fraction(3,4)+gap/2,Fraction(0),Fraction(0)],
                   [Fraction(3,4)-gap/2,Fraction(0),Fraction(0)]]
        else:
            exact=[[Fraction(3,4),Fraction(0),Fraction(0)],
                   [Fraction(3,4),Fraction(1,2*self.args.frequency),Fraction(0)]]
        points=np.array([[float(t),float(x)*self.k,float(v)] for t,x,v in exact])
        ids,_,_,_,_,value,_=self.data(points)
        rows=self.matrix(value,ids)
        return np.array((rows[0]-rows[1]).toarray()[0]),exact

    def norm_constraints(self):
        nx,nv=self.args.norm_nx,self.args.norm_nv
        if nx<=2*self.args.mx or nv<=2*self.args.mv:raise ValueError('Insufficient norm grid')
        factor=(1-2*self.args.mx/nx)*(1-2*self.args.mv/nv)
        pp,vv=np.meshgrid(np.arange(nx)*2*pi/nx,
                          -self.radius+np.arange(nv)*2*self.radius/nv,indexing='ij')
        cs=self.phase_data(pp.ravel(),vv.ravel())[0]
        maps=[]
        # Every shared endpoint, plus both interior Bernstein controls.
        for j in range(self.knot_count+1):
            row={2*j:1.};maps.append(row)
        for j in range(self.knot_count):
            maps += [{2*j:1.,2*j+1:1.},{2*j+2:1.,2*j+3:-1.}]
        rm=[];cm=[];dm=[]
        for i,row in enumerate(maps):
            for j,w in row.items():rm.append(i);cm.append(j);dm.append(w)
        control=sparse.csr_matrix((dm,(rm,cm)),shape=(len(maps),self.nf))
        a=sparse.kron(control,sparse.csr_matrix(cs),format='csr')
        both=sparse.vstack([a,-a],format='csr')
        return sparse.hstack([both,-factor*np.ones((both.shape[0],1)),
                              sparse.csr_matrix((both.shape[0],1))],format='csr'),factor


def band_symbols(mv,bands,radius):
    theta=np.linspace(0,pi,bands+1);out=np.zeros((bands,mv+1))
    for m in range(1,mv+1):
        out[:,m]=m*np.diff(theta)
        for k in range(1,m):
            out[:,m] += 2*(m-k)*np.diff(np.sin(k*theta))/k
        out[:,m]/=radius
    minimum=float(out.min());error=float(np.max(np.abs(out.sum(axis=0)-pi*np.arange(mv+1)/radius)))
    if minimum < -1e-11 or error>1e-10:raise ArithmeticError('Band symbol sanity failure')
    # A tiny negative rounding error is reported rather than silently used as
    # a positive quadrature weight. Actual exact band symbols are nonnegative.
    return out,{'minimum_float_band_symbol':minimum,'full_symbol_sum_error':error}


def evaluate(space,coefficients,points,symbols,chunk=4096,return_sign=False):
    values=[];signs=[];levels=coefficients.reshape(space.nf,space.nb)
    c=(space.args.lower+space.args.upper)/2;d=(space.args.upper-space.args.lower)/2
    for start in range(0,len(points),chunk):
        p=points[start:start+chunk];ids,b,db,cs,dx,_,_=space.data(p)
        local=np.sum(b[:,:,None]*levels[ids],axis=1)
        local_t=np.sum(db[:,:,None]*levels[ids],axis=1)
        amplitudes=local*cs
        grouped=np.zeros((len(p),space.args.mv+1))
        for m in range(space.args.mv+1):grouped[:,m]=amplitudes[:,space.am==m].sum(axis=1)
        pb=grouped@symbols.T
        l0=-(pi/space.radius)*(grouped@np.arange(space.args.mv+1))
        transport=(local_t*cs+p[:,2,None]*local*dx).sum(axis=1)
        defect=transport-c*l0
        values.append(np.maximum(np.abs(defect)-d*np.abs(pb).sum(axis=1),0))
        if return_sign:signs.append(np.sign(pb))
    return np.concatenate(values),np.concatenate(signs) if return_sign else None


class NormOracle:
    """Complete Fejer grid, with only selected constraints assembled for LP.

    Every reported norm uses the COMPLETE control/grid pool, irrespective
    of which constraints were active during optimization. No sampled-in-time
    norm is substituted for the convex Bernstein control bound.
    """
    def __init__(self,space):
        self.space=space;self.nx=space.args.norm_nx;self.nv=space.args.norm_nv
        if self.nx<=2*space.args.mx or self.nv<=2*space.args.mv:
            raise ValueError('Insufficient Fejer norm grid')
        self.factor=(1-2*space.args.mx/self.nx)*(1-2*space.args.mv/self.nv)
        pp,vv=np.meshgrid(np.arange(self.nx)*2*pi/self.nx,
                         -space.radius+np.arange(self.nv)*2*space.radius/self.nv,indexing='ij')
        self.cs=space.phase_data(pp.ravel(),vv.ravel())[0];self.ng=len(self.cs)
        ids=[];weights=[]
        for j in range(space.knot_count+1):ids.append([2*j,0]);weights.append([1.,0.])
        for j in range(space.knot_count):
            ids.extend([[2*j,2*j+1],[2*j+2,2*j+3]])
            weights.extend([[1.,1.],[1.,-1.]])
        self.ids=np.array(ids);self.weights=np.array(weights);self.ncontrols=len(ids)
        self.half=self.ncontrols*self.ng;self.size=2*self.half

    def initial(self):
        # A subset only initializes the optimizer. Complete pool evaluation
        # and exact continuum certification remain separate obligations.
        ix=np.arange(self.nx)[:,None];iv=np.arange(self.nv)[None,:]
        sx=max(1,self.nx//max(8,2*self.space.args.mx+2))
        sv=max(1,self.nv//max(16,2*self.space.args.mv+2))
        grid=((ix%sx==0)&(iv%sv==0)).ravel()
        return np.tile(grid,2*self.ncontrols)

    def values(self,coefficients):
        fields=coefficients.reshape(self.space.nf,self.space.nb)
        controls=np.sum(fields[self.ids]*self.weights[:,:,None],axis=1)
        values=(controls@self.cs.T).ravel()
        return np.r_[values,-values]

    def matrix(self,selected):
        index=np.flatnonzero(selected);sign=np.where(index<self.half,1.,-1.)
        local=index%self.half;ci=local//self.ng;gi=local%self.ng
        ids=self.ids[ci];weights=self.weights[ci]
        data=(sign[:,None,None]*weights[:,:,None]*self.cs[gi,None,:]).reshape(-1)
        columns=(ids[:,:,None]*self.space.nb+np.arange(self.space.nb)).reshape(-1)
        ptr=np.arange(len(index)+1)*(2*self.space.nb)
        a=sparse.csr_matrix((data,columns,ptr),shape=(len(index),self.space.nc))
        a.eliminate_zeros()
        return sparse.hstack([a,-self.factor*np.ones((len(index),1)),
                              sparse.csr_matrix((len(index),1))],format='csr')


def inner_lp(space,points,signs,symbols,norm_a,args):
    ids,b,db,cs,dx,value,tr=space.data(points)
    c=(args.lower+args.upper)/2;d=(args.upper-args.lower)/2
    moments=np.zeros((len(points),args.mv+1)) if signs is None else signs@symbols
    core=c*pi*space.am/space.radius
    support=d*moments[:,space.am]
    plus=tr+value*(core[None,None,:]-support[:,None,:])
    minus=-tr+value*(-core[None,None,:]-support[:,None,:])
    a=sparse.vstack([space.matrix(plus,ids),space.matrix(minus,ids)],format='csr')
    a=sparse.hstack([a,sparse.csr_matrix((a.shape[0],1)),-np.ones((a.shape[0],1))],format='csr')
    aub=sparse.vstack([norm_a,a],format='csr')
    target,_=space.target();eq=sparse.csr_matrix(np.r_[target,0.,0.][None,:]);beq=[1.]
    if args.zero_initial:
        extra=sparse.hstack([sparse.eye(space.nb),sparse.csr_matrix((space.nb,space.nc+2-space.nb))],format='csr')
        eq=sparse.vstack([eq,extra],format='csr');beq += [0.]*space.nb
    result=linprog(np.r_[np.zeros(space.nc),1.,1.],A_ub=aub,b_ub=np.zeros(aub.shape[0]),
                   A_eq=eq,b_eq=np.array(beq),bounds=[(None,None)]*space.nc+[(0,None),(0,None)],
                   method='highs-ipm',options={'time_limit':args.lp_time_limit,
                   'dual_feasibility_tolerance':1e-8,'primal_feasibility_tolerance':1e-8})
    if not result.success:raise RuntimeError(result.message)
    return result.x[:space.nc],float(result.x[-2]),float(result.x[-1]),int(result.nit)


def export(space,coefficients,args):
    levels=coefficients.reshape(space.nf,space.nb)
    exact=[[Fraction(format(float(value),'.17g')) for value in row] for row in levels]
    def series(row):
        result={}
        for value,(n,m) in zip(row,space.modes):
            if n==0 and m==0:result[(0,0)]=result.get((0,0),Fraction(0))+value
            else:
                for key in [(n,m),(-n,-m)]:result[key]=result.get(key,Fraction(0))+value/2
        return [[n,m,str(value),'0'] for (n,m),value in sorted(result.items()) if value]
    pieces=[]
    for j in range(args.pieces):
        u,w,un,wn=exact[2*j:2*j+4]
        controls=[u,[x+y for x,y in zip(u,w)],
                  [x-y for x,y in zip(un,wn)],un]
        pieces.append({'left':str(Fraction(j,args.pieces)),'right':str(Fraction(j+1,args.pieces)),
                       'f':{'kind':'fourier','levels':[series(row) for row in controls]}})
    _,points=space.target()
    return {'bits':128,'velocity_radius':str(args.radius),'position_period':str(Fraction(1,args.frequency)),
            'normalized_bounds':[str(args.lower),str(args.upper)],'time_pieces':pieces,
            'points':[[str(x) for x in point] for point in points],
            'local_support':{'target_source_upper':'1','max_leaves':2048,'max_depth':20,
                             'taylor_order':3,'initial_grid':{'nt':1,'nu':4,'nv':4},
                             'max_mark_cells':max(64,8*args.mv),'min_mark_width':str(Fraction(1,max(256,64*args.mv))),
                             'norm_grid':{'nu':args.norm_nx,'nv':args.norm_nv}}}


def warmstart(space,path,scale):
    prior=json.loads(path.read_text());old_modes=prior['basis'];times=np.linspace(0,1,space.knot_count+1)
    if 'node_values' in prior:
        old_u=np.array(prior['node_values']);old_v=np.array(prior['node_slopes']);old_k=len(old_u)-1
        interval=np.minimum((times*old_k).astype(int),old_k-1);local=times*old_k-interval
        bs,db=bernstein(3,local)
        controls=np.stack([old_u[interval],old_u[interval]+old_v[interval]/(3*old_k),
                           old_u[interval+1]-old_v[interval+1]/(3*old_k),old_u[interval+1]],axis=1)
        u=np.sum(bs[:,:,None]*controls,axis=1);v=np.sum(old_k*db[:,:,None]*controls,axis=1)
    else:
        old=np.array(prior['coefficients']);bs,db=bernstein(len(old)-1,times)
        u=bs@old;v=db@old
    initial=np.zeros((space.nf,space.nb))
    for j,(n,m) in enumerate(old_modes):
        key=(n,m*scale)
        if key in space.modes:
            k=space.modes.index(key);initial[::2,k]=u[:,j];initial[1::2,k]=v[:,j]/(3*space.knot_count)
        elif max(np.max(np.abs(u[:,j])),np.max(np.abs(v[:,j])))>1e-7:
            raise ValueError('Warm mode outside new basis: '+str(key))
    return initial.ravel()


def majorant_pair(space,old,new,points,symbols,chunk=1024):
    """Exact floating finite-band DC majorant on the COMPLETE point pool.

    Outputs B(old), A_B(old), B(new), ell_sign(old)(new).  The last
    support is linear and is a global minorant of A_B, including at
    any convex combination of the two coefficient vectors.
    """
    out=[[],[],[],[]];levels=[q.reshape(space.nf,space.nb) for q in [old,new]]
    c=(space.args.lower+space.args.upper)/2
    for start in range(0,len(points),chunk):
        p=points[start:start+chunk];ids,b,db,cs,dx,_,_=space.data(p)
        bb=[];pp=[]
        for level in levels:
            local=np.sum(b[:,:,None]*level[ids],axis=1)
            local_t=np.sum(db[:,:,None]*level[ids],axis=1)
            amplitudes=local*cs;grouped=np.zeros((len(p),space.args.mv+1))
            for m in range(space.args.mv+1):grouped[:,m]=amplitudes[:,space.am==m].sum(axis=1)
            pb=grouped@symbols.T
            l0=-(pi/space.radius)*(grouped@np.arange(space.args.mv+1))
            tr=(local_t*cs+p[:,2,None]*local*dx).sum(axis=1)
            bb.append(tr-c*l0);pp.append(pb)
        out[0].append(bb[0]);out[1].append(np.abs(pp[0]).sum(axis=1))
        out[2].append(bb[1]);out[3].append((np.sign(pp[0])*pp[1]).sum(axis=1))
    return tuple(np.concatenate(x) for x in out)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--frequency',type=int,default=8);ap.add_argument('--mx',type=int,default=3)
    ap.add_argument('--mv',type=int,default=4);ap.add_argument('--pieces',type=int,default=4)
    ap.add_argument('--radius',type=float,default=4.)
    ap.add_argument('--lower',type=float,default=1.);ap.add_argument('--upper',type=float,default=16.)
    ap.add_argument('--bands',type=int,default=0)
    ap.add_argument('--nt-local',type=int,default=5);ap.add_argument('--nx',type=int,default=24)
    ap.add_argument('--nv',type=int,default=17);ap.add_argument('--norm-nx',type=int,default=32)
    ap.add_argument('--norm-nv',type=int,default=64)
    ap.add_argument('--iterations',type=int,default=8);ap.add_argument('--cuts',type=int,default=1024)
    ap.add_argument('--norm-cuts',type=int,default=512);ap.add_argument('--initial-stride',type=int,default=4)
    ap.add_argument('--cut-tolerance',type=float,default=1e-5);ap.add_argument('--lp-time-limit',type=float,default=180.)
    ap.add_argument('--target-kind',choices=['space','time'],default='space');ap.add_argument('--time-gap',default='1/16')
    ap.add_argument('--seed',type=int,default=0);ap.add_argument('--odd-spatial',action='store_true')
    ap.add_argument('--line-search-steps',type=int,default=15);ap.add_argument('--resume-cuts',action='store_true')
    ap.add_argument('--extra-points',type=Path);ap.add_argument('--random-extra',type=int,default=0)
    ap.add_argument('--extra-seed',type=int,default=911)
    ap.add_argument('--zero-initial',action='store_true');ap.add_argument('--warmstart',type=Path)
    ap.add_argument('--warm-velocity-scale',type=int,default=1);ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args();started=time.monotonic()
    if not (args.frequency>=2 and args.radius>2 and 0<args.lower<=args.upper and args.pieces>=1 and args.nt_local>=2):
        raise ValueError('Invalid structural/mesh parameters')
    if not 0<float(Fraction(args.time_gap))<.5:raise ValueError('Time pair is not strictly interior')
    if not args.bands:args.bands=32*max(1,args.mv)
    space=Space(args);symbols,symbol_meta=band_symbols(args.mv,args.bands,args.radius)
    norm_oracle=NormOracle(space);norm_factor=norm_oracle.factor;norm_selected=norm_oracle.initial()
    nt=2*args.pieces*(args.nt_local-1)+1;nx=2*args.nx;nv=2*args.nv-1
    tt,pp,vv=np.meshgrid(np.linspace(0,1,nt),np.arange(nx)*2*pi/nx,np.linspace(-1,1,nv),indexing='ij')
    fine=np.stack([tt.ravel(),pp.ravel(),vv.ravel()],axis=1)
    ii,jj,kk=np.indices((nt,nx,nv));selected=((ii%args.initial_stride==0)&(jj%args.initial_stride==0)&(kk%args.initial_stride==0)).ravel()
    base_pool_size=len(fine);extra=[];extra_file_hash=None
    if args.extra_points:
        extra_bytes=args.extra_points.read_bytes();saved_extra=json.loads(extra_bytes)
        extra_file_hash=hashlib.sha256(extra_bytes).hexdigest()
        for witness in saved_extra['leading_witnesses']:
            t,phase,v=map(float,witness['point_t_phase_v'])
            extra.extend([[t,phase%(2*pi),v],[t,(-phase)%(2*pi),-v]])
    if args.random_extra<0:raise ValueError('Negative random sample count')
    if args.random_extra:
        rng=np.random.default_rng(args.extra_seed)
        random_points=rng.random((args.random_extra,3))
        random_points[:,1]*=2*pi;random_points[:,2]=2*random_points[:,2]-1
        extra.extend(random_points.tolist())
    extra=np.array(extra,dtype=float).reshape(-1,3)
    if len(extra):
        if not np.isfinite(extra).all():raise ValueError('Nonfinite extra point')
        if not ((extra[:,0]>=0)&(extra[:,0]<=1)&(extra[:,1]>=0)&(extra[:,1]<=2*pi)&(np.abs(extra[:,2])<=1)).all():
            raise ValueError('Extra point outside physical/phase pool')
        extra=np.unique(extra,axis=0)
        fine=np.vstack([fine,extra])
        # All continuous witnesses and random points remain in the FULL
        # evaluated pool. Only a deterministic subset initializes the LP.
        extra_selected=np.arange(len(extra))%max(1,args.initial_stride)==0
        if args.extra_points:
            for witness in saved_extra['leading_witnesses']:
                point=np.array(witness['point_t_phase_v'],dtype=float);point[1]%=2*pi
                extra_selected[np.argmin(np.linalg.norm(extra-point,axis=1))]=True
        selected=np.r_[selected,extra_selected]
    extra_pool_hash=hashlib.sha256(np.ascontiguousarray(extra).tobytes()).hexdigest()
    if not args.warmstart:raise ValueError('Version4 requires a full candidate warmstart')
    coefficients=warmstart(space,args.warmstart,args.warm_velocity_scale)
    target,_=space.target();target_value=float(target@coefficients)
    if abs(target_value)<1e-12:raise ValueError('Warmstart has zero target oscillation')
    coefficients/=target_value
    if args.resume_cuts:
        prior=json.loads(args.warmstart.read_text());par=prior['parameters']
        keys=['frequency','mx','mv','pieces','nx','nv','nt_local','norm_nx','norm_nv']
        if any(par.get(key)!=getattr(args,key) for key in keys):raise ValueError('Incompatible constraint pools')
        if prior.get('extra_pool_sha256') not in (None,extra_pool_hash):
            raise ValueError('Incompatible extra sample pool')
        prior_indices=np.array(prior.get('active_source_indices',[]),dtype=int)
        if len(prior_indices) and (prior_indices.min()<0 or prior_indices.max()>=len(fine)):
            raise ValueError('Invalid resumed source index')
        selected[prior_indices]=True
        norm_selected[np.array(prior.get('active_norm_indices',[]),dtype=int)]=True
    params={k:str(v) if isinstance(v,Path) else v for k,v in vars(args).items()}
    args.output.parent.mkdir(parents=True,exist_ok=True);history=[];reason='iteration_budget'
    code_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    current_norm=norm_oracle.values(coefficients)
    current_residual,_=evaluate(space,coefficients,fine,symbols)
    m=float(current_norm.max()/norm_factor);h=float(current_residual.max());current_cost=m+h
    best=(current_cost,coefficients.copy(),m,h,-1,int(current_residual.argmax()))
    print(json.dumps({'initial_complete_pool_cost':current_cost,'initial_norm':m,'initial_source':h}),flush=True)
    contrast=(args.upper-args.lower)/2
    for iteration in range(args.iterations+1):
        points=fine[selected]
        signs=evaluate(space,coefficients,points,symbols,return_sign=True)[1]
        norm_a=norm_oracle.matrix(norm_selected)
        try:proposal,lp_m,lp_h,nit=inner_lp(space,points,signs,symbols,norm_a,args)
        except RuntimeError as error:
            reason=str(error);print(json.dumps({'iteration':iteration,'lp_stop':reason,'elapsed_seconds':time.monotonic()-started}),flush=True);break
        proposal_norm=norm_oracle.values(proposal)
        norm_violations=np.flatnonzero((~norm_selected)&(proposal_norm>norm_factor*lp_m+args.cut_tolerance))
        if len(norm_violations)>args.norm_cuts:
            norm_violations=norm_violations[np.argsort(proposal_norm[norm_violations])[-args.norm_cuts:]]
        b0,a0,b1,s1=majorant_pair(space,coefficients,proposal,fine,symbols)
        majorant=np.maximum(np.abs(b1)-contrast*s1,0.)
        violations=np.flatnonzero((~selected)&(majorant>max(0,lp_h)+args.cut_tolerance))
        if len(violations)>args.cuts:violations=violations[np.argsort(majorant[violations])[-args.cuts:]]
        chosen=0.;chosen_majorant=current_cost
        for j in range(args.line_search_steps+1):
            step=2.**(-j)
            bound=float(np.maximum(np.abs((1-step)*b0+step*b1)-contrast*((1-step)*a0+step*s1),0.).max())
            nm=float(((1-step)*current_norm+step*proposal_norm).max()/norm_factor)
            candidate_cost=nm+bound
            if candidate_cost<chosen_majorant-1e-9:
                chosen=step;chosen_majorant=candidate_cost
        coefficients=(1-chosen)*coefficients+chosen*proposal
        current_norm=(1-chosen)*current_norm+chosen*proposal_norm
        residual,_=evaluate(space,coefficients,fine,symbols)
        m=float(current_norm.max()/norm_factor);validation=float(residual.max());cost=m+validation
        if cost>current_cost+1e-6:raise ArithmeticError('Complete-pool objective increased beyond floating tolerance')
        current_cost=cost
        record={'iteration':iteration,'accepted_step':chosen,'norm_upper_estimate':m,
                'lp_norm_variable':lp_m,'lp_source_variable':lp_h,
                'proposal_majorant_source':float(majorant.max()),'accepted_majorant_cost':chosen_majorant,
                'norm_constraints':int(norm_selected.sum()),'added_norm_constraints':len(norm_violations),
                'validation_source':validation,'validation_cost':cost,'training_points':int(selected.sum()),
                'added_constraints':len(violations),'lp_iterations':nit,'elapsed_seconds':time.monotonic()-started}
        history.append(record);print(json.dumps(record),flush=True)
        if cost<best[0]:best=(cost,coefficients.copy(),m,validation,iteration,int(residual.argmax()))
        selected[violations]=True;norm_selected[norm_violations]=True
        nodes=coefficients.reshape(space.nf,space.nb)
        checkpoint={'status':'UNVALIDATED_FLOATING_SEARCH_CHECKPOINT','parameters':params,'basis':space.modes,
                    'node_values':nodes[::2].tolist(),'node_slopes':(3*args.pieces*nodes[1::2]).tolist(),
                    'history':history,'code_sha256':code_sha,'band_symbol_checks':symbol_meta,
                    'extra_pool_sha256':extra_pool_hash,'extra_source_file_sha256':extra_file_hash,
                    'base_pool_size':base_pool_size,'extra_pool_size':len(extra),
                    'active_source_indices':np.flatnonzero(selected).tolist(),
                    'active_norm_indices':np.flatnonzero(norm_selected).tolist()}
        args.output.with_name(args.output.stem+'_progress.json').write_text(json.dumps(checkpoint,indent=2)+'\n')
        if iteration>=3 and not len(violations) and not len(norm_violations) and chosen==0:
            reason='complete_pool_majorant_stationarity';break
    if best is None:
        args.output.write_text(json.dumps({'status':'SEARCH_STOPPED_WITHOUT_PROFILE','parameters':params,'stop_reason':reason,'history':history,'code_sha256':code_sha},indent=2)+'\n');return
    cost,coefficients,m,h,best_iteration,worst=best;nodes=coefficients.reshape(space.nf,space.nb)
    spec=export(space,coefficients,args);_,points=space.target()
    delta=float(sum((x-y)**2 for x,y in zip(points[0],points[1])))**.5
    output={'status':'FLOATING_POINT_CANDIDATE_SEARCH_NOT_A_PROOF','parameters':params,'basis':space.modes,
            'node_values':nodes[::2].tolist(),'node_slopes':(3*args.pieces*nodes[1::2]).tolist(),
            'history':history,'stop_reason':reason,'selected_iteration':best_iteration,
            'norm_upper_estimate':m,'fine_grid_source':h,'fine_grid_cost':cost,
            'fine_grid':{'nt':nt,'nx':nx,'nv':nv},'worst_t_phase_v':fine[worst].tolist(),
            'extra_pool_sha256':extra_pool_hash,'extra_source_file_sha256':extra_file_hash,
            'base_pool_size':base_pool_size,'extra_pool_size':len(extra),
            'interior_distance':delta,'sample_normalized_oscillation_estimate':1/cost,
            'norm_fejer_factor':1/norm_factor,'norm_pool_size':norm_oracle.size,
            'norm_pool_completely_evaluated':True,'band_symbol_checks':symbol_meta,'band_library_size':args.bands,
            'code_sha256':code_sha,'elapsed_seconds':time.monotonic()-started,
            'active_source_indices':np.flatnonzero(selected).tolist(),
            'active_norm_indices':np.flatnonzero(norm_selected).tolist()}
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    spec_path=args.output.with_name(args.output.stem+'_certificate_input.json');spec_path.write_text(json.dumps(spec,indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'certificate_input':str(spec_path),'best_iteration':best_iteration,
                      'norm_upper_estimate':m,'fine_grid_source':h,'elapsed_seconds':output['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
