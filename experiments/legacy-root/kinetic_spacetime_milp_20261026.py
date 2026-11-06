#!/usr/bin/env python3
"""Finite spacetime Pucci-stencil search, not a continuum certificate.

The unknown is f[n,x,v] in [0,1], with free bounded initial data,
spatial boundary data, and exterior-velocity data at every time/x.
Backward Euler in time and upwind transport are imposed at |x|<1,|v|<1.
A binary sign encodes each symmetric velocity second difference, making
the two discrete Pucci inequalities EXACT for this finite quadrature.
The objective is an adjacent spatial increment at t=3/4 and v=0.
"""
import argparse, json, math, pathlib, time
from types import SimpleNamespace
import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, linprog, milp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve


def add(d, key, value):
    d[key] = d.get(key, 0.0) + value


class Model:
    def __init__(self, nx, vm, nt, sigma, lam, upper, horizon, forcing,
                 exterior_mode='free', initial_mode='free', control_width=.25,
                 spatial_mode='free'):
        self.nx, self.vm, self.nt = nx, vm, nt
        self.sigma, self.lam, self.upper = sigma, lam, upper
        self.horizon, self.forcing = horizon, forcing
        self.x = np.linspace(-1, 1, nx)
        self.v = np.arange(-2*vm, 2*vm+1, dtype=float)/vm
        self.dx, self.dv, self.dt = 2/(nx-1), 1/vm, horizon/nt
        self.nv = len(self.v)
        self.n_f = (nt+1)*nx*self.nv
        self.n_e = (nt+1)*nx
        self.n_base = self.n_f+self.n_e
        self.base_lower=np.zeros(self.n_base)
        self.base_upper=np.ones(self.n_base)
        def fixed_value(mode,i):
            if mode=='constant': return .5
            if mode=='smooth': return .5+.5*np.tanh((self.x[i]-self.dx/2)/control_width)
            raise ValueError(mode)
        # Exterior controls at positive times are distinct from initial data.
        # A fixed smooth control has width independent of the grid scale.
        if exterior_mode!='free':
            for n in range(1,nt+1):
                for i in range(nx):
                    ids=[self.fid(n,i,j) for j,v in enumerate(self.v) if abs(v)>=1-1e-12]
                    ids.append(self.eid(n,i))
                    self.base_lower[ids]=self.base_upper[ids]=fixed_value(exterior_mode,i)
        if initial_mode!='free':
            for i in range(nx):
                ids=[self.fid(0,i,j) for j in range(self.nv)]+[self.eid(0,i)]
                self.base_lower[ids]=self.base_upper[ids]=fixed_value(initial_mode,i)
        if spatial_mode!='free':
            for n in range(1,nt+1):
                for i in (0,nx-1):
                    ids=[self.fid(n,i,j) for j,v in enumerate(self.v) if abs(v)<1-1e-12]
                    self.base_lower[ids]=self.base_upper[ids]=fixed_value(spatial_mode,i)
        self.ks = np.arange(1, 3*vm+1)
        lo = (self.ks-0.5)*self.dv
        hi = (self.ks+0.5)*self.dv
        self.weights = (lo**(-sigma)-hi**(-sigma))/sigma
        self.weights[0] += (self.dv/2)**(2-sigma)/((2-sigma)*self.dv**2)
        self.tail_weight = ((self.ks[-1]+0.5)*self.dv)**(-sigma)/sigma
        self.weights = np.r_[self.weights,self.tail_weight]
        self.bases, self.transports, self.diffs = [], [], []
        for n in range(1,nt+1):
            for i in range(1,nx-1):
                for j,v in enumerate(self.v):
                    if abs(v)>=1-1e-12: continue
                    self.bases.append((n,i,j))
                    t={self.fid(n,i,j):1/self.dt, self.fid(n-1,i,j):-1/self.dt}
                    if v:
                        add(t,self.fid(n,i,j),abs(v)/self.dx)
                        add(t,self.fid(n,i-(1 if v>0 else -1),j),-abs(v)/self.dx)
                    self.transports.append(t)
                    ds=[]
                    for k in self.ks:
                        d={self.fid(n,i,j):-2.0}
                        for jj in (j-k,j+k):
                            add(d,self.fid(n,i,jj) if 0<=jj<self.nv else self.eid(n,i),1.0)
                        ds.append(d)
                    ds.append({self.eid(n,i):2.0,self.fid(n,i,j):-2.0})
                    self.diffs.append(ds)
        self.n_rows=len(self.bases)
        self.n_rad=len(self.weights)
        self.n_sign=self.n_rows*self.n_rad
        self.objective=np.zeros(self.n_base)
        center=(nx-1)//2
        j0=2*vm
        self.objective[self.fid(nt,center+1,j0)]=-1
        self.objective[self.fid(nt,center,j0)]=1

    def fid(self,n,i,j): return (n*self.nx+i)*self.nv+j
    def eid(self,n,i): return self.n_f+n*self.nx+i

    def sparse(self,rows,ncols):
        rr,cc,vv=[],[],[]
        for r,d in enumerate(rows):
            for c,v in d.items():
                if v: rr.append(r);cc.append(c);vv.append(v)
        return coo_matrix((vv,(rr,cc)),shape=(len(rows),ncols)).tocsc()

    def fixed_policy_solution(self,coefficient):
        """Exact linear-policy optimization via a sparse adjoint, in floating point.

        Initial and boundary variables are free in [0,1]. The upwind implicit
        matrix is an M-matrix. Its adjoint gives the sign of every boundary
        control, hence the global optimum for this FIXED kernel policy.
        This is not a global optimization over variable kernels.
        """
        if np.isscalar(coefficient):
            coefficient=np.full((self.n_rows,self.n_rad),coefficient)
        rows=[]
        for r,(t,ds) in enumerate(zip(self.transports,self.diffs)):
            row=dict(t)
            for a,(w,d) in enumerate(zip(self.weights,ds)):
                for k,v in d.items(): add(row,k,-coefficient[r,a]*w*v)
            rows.append(row)
        a=self.sparse(rows,self.n_base)
        interior=np.array([self.fid(*base) for base in self.bases])
        boundary=np.setdiff1d(np.arange(self.n_base),interior)
        mat=a[:,interior].tocsc();bc=a[:,boundary].tocsc()
        adjoint=spsolve(mat.T.tocsc(),self.objective[interior])
        boundary_gradient=self.objective[boundary]-bc.T@adjoint
        bvalues=np.where(boundary_gradient<0,self.base_upper[boundary],self.base_lower[boundary])
        rhs=-bc@bvalues
        if self.forcing:
            rhs-=self.forcing*np.sign(adjoint)
        uvalues=spsolve(mat,rhs)
        values=np.zeros(self.n_base);values[interior]=uvalues;values[boundary]=bvalues
        residual=a@values
        return SimpleNamespace(success=True,status=0,message='Fixed-policy sparse adjoint optimum (floating point)',
                               x=values,fun=float(self.objective@values),adjoint=adjoint,
                               linear_residual=float(np.max(np.abs(residual))),coefficient=coefficient,
                               boundary_dual_value=float((boundary_gradient*bvalues).sum()
                                                         -self.forcing*np.abs(adjoint).sum()))

    def diff_values(self,values):
        return np.array([[sum(values[k]*v for k,v in d.items()) for d in ds] for ds in self.diffs])

    def optimize_policy(self,iterations=30,seed=0):
        rng=np.random.default_rng(seed)
        policy=np.full((self.n_rows,self.n_rad),self.lam) if seed==0 else rng.uniform(self.lam,self.upper,(self.n_rows,self.n_rad))
        current=self.fixed_policy_solution(policy)
        history=[{'iteration':0,'objective':-current.fun,'step':0.,'linear_residual':current.linear_residual}]
        for iteration in range(1,iterations+1):
            d=self.diff_values(current.x)
            gradient=current.adjoint[:,None]*self.weights[None,:]*d
            target=np.where(gradient<0,self.upper,self.lam)
            accepted=None
            for step in [1.,.5,.25,.125,.0625,.03125,.015625]:
                proposal=policy+step*(target-policy)
                candidate=self.fixed_policy_solution(proposal)
                if candidate.fun<current.fun-1e-9:
                    accepted=(step,proposal,candidate);break
            if accepted is None:break
            step,policy,current=accepted
            history.append({'iteration':iteration,'objective':-current.fun,'step':step,
                            'linear_residual':current.linear_residual})
        return current,history

    def warm_start(self,values):
        differences=self.diff_values(values).ravel()
        return np.r_[values,np.maximum(differences,0),(differences>=0).astype(float)]

    def solve_highs_with_start(self,c,integrality,bounds,constraint,initial,time_limit,gap,logfile):
        # Bundled HiGHS binding inspected locally; scipy.optimize.milp has no x0.
        import scipy.optimize._highspy._core as h
        model=h.HighsLp();model.num_col_=len(c);model.num_row_=constraint.A.shape[0]
        model.col_cost_=c;model.col_lower_=bounds.lb;model.col_upper_=bounds.ub
        model.row_lower_=constraint.lb;model.row_upper_=constraint.ub
        model.integrality_=[h.HighsVarType.kInteger if i else h.HighsVarType.kContinuous for i in integrality]
        matrix=constraint.A.tocsc()
        model.a_matrix_.format_=h.MatrixFormat.kColwise
        model.a_matrix_.num_col_=matrix.shape[1];model.a_matrix_.num_row_=matrix.shape[0]
        model.a_matrix_.start_=matrix.indptr.astype(np.int32)
        model.a_matrix_.index_=matrix.indices.astype(np.int32)
        model.a_matrix_.value_=matrix.data
        solver=h._Highs();solver.setOptionValue('time_limit',float(time_limit))
        solver.setOptionValue('mip_rel_gap',float(gap));solver.setOptionValue('log_file',str(logfile))
        solver.passModel(model)
        solution=h.HighsSolution();solution.col_value=initial;solution.value_valid=True
        solver.setSolution(solution);solver.run()
        info=solver.getInfo();solution=solver.getSolution();status=solver.getModelStatus()
        return SimpleNamespace(success=status==h.HighsModelStatus.kOptimal,status=int(status),message=str(status),
                               x=np.array(solution.col_value) if solution.value_valid else None,
                               fun=float(info.objective_function_value) if solution.value_valid else None,
                               mip_gap=info.mip_gap,mip_node_count=info.mip_node_count,mip_dual_bound=info.mip_dual_bound)

    def build_milp(self):
        nvars=self.n_base+2*self.n_sign
        rows=[];lb=[];ub=[]
        p0=self.n_base;z0=p0+self.n_sign
        contrast=self.upper-self.lam
        for r,(t,ds) in enumerate(zip(self.transports,self.diffs)):
            plus=dict(t); minus={k:-v for k,v in t.items()}
            for a,(w,d) in enumerate(zip(self.weights,ds)):
                pid=p0+r*self.n_rad+a;zid=z0+r*self.n_rad+a
                for k,v in d.items():
                    add(plus,k,-self.lam*w*v)
                    add(minus,k,self.upper*w*v)
                add(plus,pid,-contrast*w)
                add(minus,pid,-contrast*w)
                # P=max(D,0), D in [-2,2], P in [0,2].
                rr={pid:1.0}
                for k,v in d.items():add(rr,k,-v)
                rows.append(rr);lb.append(0);ub.append(np.inf)
                rr=dict(rr);add(rr,zid,2.0)
                rows.append(rr);lb.append(-np.inf);ub.append(2.0)
                rows.append({pid:1,zid:-2});lb.append(-np.inf);ub.append(0)
            # Scale the PDE rows only; independent validation uses original units.
            scale=max(1.0,max(map(abs,plus.values())),max(map(abs,minus.values())))
            rows.extend([{k:v/scale for k,v in plus.items()},{k:v/scale for k,v in minus.items()}])
            lb.extend([-np.inf,-np.inf]);ub.extend([self.forcing/scale,self.forcing/scale])
        c=np.r_[self.objective,np.zeros(2*self.n_sign)]
        lower=np.zeros(nvars);upper=np.ones(nvars)
        lower[:self.n_base]=self.base_lower;upper[:self.n_base]=self.base_upper
        upper[p0:z0]=2
        integrality=np.zeros(nvars,dtype=np.uint8);integrality[z0:]=1
        matrix=self.sparse(rows,nvars)
        return c,integrality,Bounds(lower,upper),LinearConstraint(matrix,np.array(lb),np.array(ub))

    def validate(self,values):
        f=values[:self.n_f].reshape(self.nt+1,self.nx,self.nv)
        far=values[self.n_f:self.n_base].reshape(self.nt+1,self.nx)
        max_violation=0.;max_realization_error=0.;max_diff=0.
        coefficient=[];pde_residual=[]
        # Recompute from arrays, independently of sparse constraint assembly.
        for n,i,j in self.bases:
            v=self.v[j]
            transport=(f[n,i,j]-f[n-1,i,j])/self.dt
            if v>0:transport+=v*(f[n,i,j]-f[n,i-1,j])/self.dx
            elif v<0:transport+=v*(f[n,i+1,j]-f[n,i,j])/self.dx
            differences=[]
            for k in self.ks:
                left=f[n,i,j-k] if 0<=j-k<self.nv else far[n,i]
                right=f[n,i,j+k] if 0<=j+k<self.nv else far[n,i]
                differences.append(left+right-2*f[n,i,j])
            differences.append(2*(far[n,i]-f[n,i,j]))
            d=np.array(differences)
            positive=np.maximum(d,0);negative=np.minimum(d,0)
            lower=np.dot(self.weights,self.lam*positive+self.upper*negative)
            upper=np.dot(self.weights,self.upper*positive+self.lam*negative)
            max_violation=max(max_violation,transport-upper-self.forcing,lower-transport-self.forcing)
            midpoint=(lower+upper)/2;radius=(upper-lower)/2
            theta=np.clip((transport-midpoint)/radius,-1,1) if radius>1e-14 else 0.
            kval=(self.lam+self.upper)/2+(self.upper-self.lam)/2*theta*np.sign(d)
            realized=np.dot(self.weights,kval*d)
            pde_residual.append(transport-realized)
            max_realization_error=max(max_realization_error,max(abs(transport-realized)-self.forcing,0))
            max_diff=max(max_diff,abs(upper-lower))
            coefficient.append(kval)
        center=(self.nx-1)//2;j0=2*self.vm
        jumps=np.diff(f[-1,:,j0])
        interior=(self.x[:-1]>-0.5-1e-12)&(self.x[1:]<0.5+1e-12)
        return dict(objective=float(f[-1,center+1,j0]-f[-1,center,j0]),
                    max_pucci_violation=float(max_violation),
                    max_realization_error=float(max_realization_error),
                    max_abs_source_residual=float(np.max(np.abs(pde_residual))),
                    value_min=float(min(f.min(),far.min())),value_max=float(max(f.max(),far.max())),
                    max_late_interior_adjacent_jump=float(np.max(np.abs(jumps[interior]))),
                    final_spatial_total_variation_v0=float(np.sum(np.abs(jumps))),
                    max_kernel_interval_width=float(max_diff)),f,far,np.array(coefficient)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--nx',type=int,default=9)
    ap.add_argument('--vm',type=int,default=2)
    ap.add_argument('--nt',type=int,default=6)
    ap.add_argument('--sigma',type=float,default=1)
    ap.add_argument('--lam',type=float,default=.25)
    ap.add_argument('--upper',type=float,default=1)
    ap.add_argument('--horizon',type=float,default=.75)
    ap.add_argument('--continue-to',type=float,default=1.)
    ap.add_argument('--forcing',type=float,default=0)
    ap.add_argument('--exterior-mode',choices=['free','constant','smooth'],default='free')
    ap.add_argument('--initial-mode',choices=['free','constant','smooth'],default='free')
    ap.add_argument('--spatial-mode',choices=['free','constant','smooth'],default='free')
    ap.add_argument('--control-width',type=float,default=.25)
    ap.add_argument('--time-limit',type=float,default=60)
    ap.add_argument('--gap',type=float,default=.02)
    ap.add_argument('--lp-only',action='store_true')
    ap.add_argument('--policy-only',action='store_true')
    ap.add_argument('--policy-iterations',type=int,default=30)
    ap.add_argument('--policy-seed',type=int,default=0)
    ap.add_argument('--output',required=True)
    args=ap.parse_args()
    if args.nx%2!=1 or args.nx<5:raise ValueError('nx must be odd and >=5')
    if args.forcing!=0:
        raise ValueError('This adjoint policy implementation supports h=0 only; a nonzero source needs additional state-bound optimization.')
    if not (args.vm>=2 and args.nt>=1 and 0<args.sigma<2 and 0<args.lam<=args.upper and args.control_width>0):
        raise ValueError('Require vm>=2, nt>=1, 0<sigma<2, 0<lambda<=upper, width>0')
    start=time.monotonic()
    model=Model(args.nx,args.vm,args.nt,args.sigma,args.lam,args.upper,args.horizon,args.forcing,
                args.exterior_mode,args.initial_mode,args.control_width,args.spatial_mode)
    lp=model.fixed_policy_solution(args.lam)
    report={'configuration':vars(args),'scipy_version':scipy.__version__,
            'grid':{'dx':model.dx,'dv':model.dv,'dt':model.dt,'interior_pde_rows':model.n_rows,
                    'base_variables':model.n_base,'sign_binaries':model.n_sign},
            'constant_lambda_lp':{'success':bool(lp.success),'status':int(lp.status),'message':str(lp.message)}}
    if not lp.success: raise RuntimeError(lp.message)
    report['constant_lambda_lp']['validation']=model.validate(lp.x)[0]
    values=lp.x;chosen='constant_lambda_lp'
    if not args.lp_only and args.upper>args.lam:
        policy,history=model.optimize_policy(args.policy_iterations,args.policy_seed)
        report['policy_iteration']={'history':history,'validation':model.validate(policy.x)[0],
                                    'boundary_dual_value':policy.boundary_dual_value}
        if policy.fun<lp.fun: values=policy.x;chosen='policy_iteration'
    if not args.lp_only and not args.policy_only and args.upper>args.lam:
        c,integrality,bounds,constraint=model.build_milp()
        print(json.dumps({'event':'solve_start','grid':report['grid'],'variables':len(c),
                          'constraints':constraint.A.shape[0],'lp_objective':-lp.fun}),flush=True)
        result=model.solve_highs_with_start(c,integrality,bounds,constraint,model.warm_start(values),
                                            args.time_limit,args.gap,pathlib.Path(args.output).with_suffix('.log'))
        report['milp']={'success':bool(result.success),'status':int(result.status),'message':str(result.message),
                        'fun':None if result.fun is None else float(result.fun),
                        'mip_gap':None if getattr(result,'mip_gap',None) is None else float(result.mip_gap),
                        'mip_node_count':None if getattr(result,'mip_node_count',None) is None else int(result.mip_node_count),
                        'mip_dual_bound':None if getattr(result,'mip_dual_bound',None) is None else float(result.mip_dual_bound)}
        if result.x is not None:
            report['milp']['validation']=model.validate(result.x)[0]
            if -result.fun>=-(model.objective@values)-1e-8:values=result.x[:model.n_base];chosen='milp'
    validation,f,far,coefficient=model.validate(values)
    report['chosen_candidate']=chosen;report['validation']=validation
    selected_coefficient=(policy.coefficient if chosen=='policy_iteration' else
                          np.full_like(coefficient,args.lam) if chosen=='constant_lambda_lp' else coefficient)
    continuation={}
    if args.continue_to>args.horizon:
        duration=args.continue_to-args.horizon
        more_steps=max(1,int(math.ceil(duration/model.dt)))
        follow=Model(args.nx,args.vm,more_steps,args.sigma,args.lam,args.upper,duration,0.)
        # Freeze all spatial/exterior values at the attained final profile and
        # evolve the interior with the constant lambda kernel. This explicitly
        # extends every saved candidate past the observation time to t=1.
        for n in range(more_steps+1):
            for i in range(args.nx):
                for j,v in enumerate(follow.v):
                    if n==0 or i in (0,args.nx-1) or abs(v)>=1-1e-12:
                        idx=follow.fid(n,i,j)
                        follow.base_lower[idx]=follow.base_upper[idx]=f[-1,i,j]
                idx=follow.eid(n,i)
                follow.base_lower[idx]=follow.base_upper[idx]=far[-1,i]
        follow_solution=follow.fixed_policy_solution(args.lam)
        follow_validation,follow_f,follow_far,_=follow.validate(follow_solution.x)
        report['continuation']={'end_time':args.continue_to,'steps':more_steps,
                                'kernel_coefficient':args.lam,'validation':follow_validation}
        continuation={'f_continuation':follow_f,'far_continuation':follow_far,
                      'time_continuation':np.linspace(args.horizon,args.continue_to,more_steps+1)}
    report['elapsed_seconds']=time.monotonic()-start
    out=pathlib.Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.with_suffix('.json').write_text(json.dumps(report,indent=2)+'\n')
    np.savez_compressed(out.with_suffix('.npz'),f=f,far=far,kernel=coefficient,
                        selected_kernel=selected_coefficient,x=model.x,v=model.v,
                        time=np.linspace(0,args.horizon,args.nt+1),weights=model.weights,
                        pde_bases=np.array(model.bases,dtype=int),**continuation)
    print(json.dumps(report),flush=True)


if __name__=='__main__':main()
