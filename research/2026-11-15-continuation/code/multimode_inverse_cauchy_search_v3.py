#!/usr/bin/env python3
"""Floating-point search for explicit NONSTATIONARY multi-spatial-mode fields.

This is a candidate finder, not a continuum certificate.  The full wrapped
Cauchy singularity is cancelled analytically before positive Gauss quadrature
of a finite cosine polynomial.  At each sampled phase the optimal admissible
absolute-mark norm is minorized by its exact supporting linear functional,
then a linear program improves the finite Fourier/Bernstein field.  This
retains BOTH collision endpoint rows; it does not freeze the scalar clipping
coefficient at an already feasible field.  A separate, finer grid evaluates
the optimized full-class residual.
The output can be read by lag_full_cauchy_inverse_residual_certificate.py.

The norm constraints act on every Bernstein coefficient's trigonometric
polynomial, not only on sampled times.  SCM's exact Fejer reproducing bound
gives a uniform norm upper bound from these coefficient grids (up to ordinary
floating-point error, so this program still makes no rigorous certificate).
The source constraints remain sampled.  Every putative improvement must pass
the separate exact interval tool before being used mathematically.
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import json
from math import comb, pi
from pathlib import Path
import time
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import sparse
from scipy.optimize import linprog

LP_METHOD='highs-ipm'
LP_TIME_LIMIT=180.


def bernstein(degree, t):
    t = np.asarray(t)
    b = np.stack([comb(degree, j)*t**j*(1-t)**(degree-j)
                  for j in range(degree+1)], axis=-1)
    if degree == 0:
        return b, np.zeros_like(b)
    lower = np.stack([comb(degree-1, j)*t**j*(1-t)**(degree-1-j)
                      for j in range(degree)], axis=-1)
    db = degree*(np.pad(lower, ((0, 0), (1, 0)))
                 -np.pad(lower, ((0, 0), (0, 1))))
    return b, db


@dataclass
class Space:
    mx: int
    mv: int
    degree: int
    frequency: int
    radius: float
    target_kind: str = 'space'
    time_gap: str = '1/16'

    def __post_init__(self):
        self.modes = [(0, m) for m in range(self.mv+1)]
        self.modes += [(n, m) for n in range(1, self.mx+1)
                       for m in range(-self.mv, self.mv+1)]
        self.n = np.array([p[0] for p in self.modes])
        self.m = np.array([p[1] for p in self.modes])
        self.abs_m = np.abs(self.m)
        self.nb = len(self.modes)
        self.nc = self.nb*(self.degree+1)
        self.k = 2*pi*self.frequency

    def phase_basis(self, phase, v):
        angle = np.asarray(phase)[:, None]*self.n + pi*np.asarray(v)[:, None]*self.m/self.radius
        return np.cos(angle), -self.k*self.n*np.sin(angle)

    def rows(self, t, phase, v):
        b, db = bernstein(self.degree, t)
        cs, dx = self.phase_basis(phase, v)
        values = (b[:, :, None]*cs[:, None, :]).reshape(-1, self.nc)
        transport = (db[:, :, None]*cs[:, None, :]
                     +b[:, :, None]*(np.asarray(v)[:, None]*dx)[:, None, :]).reshape(-1, self.nc)
        return b, cs, values, transport

    def oscillation_row(self):
        if self.target_kind=='time':
            gap=float(Fraction(self.time_gap))
            t=np.array([.75+gap/2,.75-gap/2]);phase=np.zeros(2)
        else:t = np.array([.75, .75]); phase = np.array([0., pi])
        v = np.zeros(2)
        return self.rows(t, phase, v)[2][0]-self.rows(t, phase, v)[2][1]


def source_grid(nt, nx, nv):
    # Include endpoint limits; h is measured on the open cylinder.
    t = (1-np.cos(np.linspace(0, pi, nt)))/2
    phase = np.arange(nx)*2*pi/nx
    v = np.linspace(-1, 1, nv)
    tt, xx, vv = np.meshgrid(t, phase, v, indexing='ij')
    return tt.ravel(), xx.ravel(), vv.ravel()


def quadrature(mv, nq):
    x, weights = leggauss(nq)
    theta = (x+1)*pi/2; weights = weights*pi/2
    fejer = np.zeros((nq, mv+1))
    for m in range(1, mv+1):
        fejer[:, m] = m
        for j in range(1, m):
            fejer[:, m] += 2*(m-j)*np.cos(j*theta)
    # This is a diagnostic for the analytic full Cauchy symbol.
    symbol_error = np.max(np.abs(weights@fejer-pi*np.arange(mv+1)))
    assert symbol_error < 1e-9, symbol_error
    return weights, fejer, float(symbol_error)


def optimal_row(space, coefficients, b, cs, tr, weights, fejer, lower, upper):
    levels = coefficients.reshape(space.degree+1, space.nb)
    local = (b@levels)*cs
    grouped = np.zeros((len(b), space.mv+1))
    for m in range(space.mv+1):
        grouped[:, m] = local[:, space.abs_m == m].sum(axis=1)
    poly = grouped@fejer.T
    l0 = -(pi/space.radius)*(grouped@np.arange(space.mv+1))
    absolute = (np.abs(poly)@weights)/space.radius
    c, d = (lower+upper)/2, (upper-lower)/2
    defect = tr@coefficients-c*l0
    radius = d*absolute
    xi = np.divide(defect, radius, out=np.zeros_like(defect), where=radius>1e-14)
    xi = np.clip(xi, -1, 1)
    q = c-d*xi[:, None]*np.sign(poly)
    residual = np.maximum(np.abs(defect)-radius, 0)
    return q, residual, absolute, np.sign(poly)


def norm_constraints(space, nx, nv):
    assert nx > 2*space.mx and nv > 2*space.mv
    factor = (1-2*space.mx/nx)*(1-2*space.mv/nv)
    if factor <= 0:
        raise ValueError('Norm grid is too coarse for the Fejer reproducing bound')
    pp, vv = np.meshgrid(np.arange(nx)*2*pi/nx,
                         -space.radius+np.arange(nv)*2*space.radius/nv,
                         indexing='ij')
    cs = space.phase_basis(pp.ravel(), vv.ravel())[0]
    a = sparse.block_diag([cs]*(space.degree+1), format='csr')
    both = sparse.vstack([a, -a], format='csr')
    # Variable M is the complete norm upper estimate, not merely grid max.
    return sparse.hstack([both, -factor*np.ones((both.shape[0], 1)),
                          sparse.csr_matrix((both.shape[0], 1))], format='csr'), factor


def frozen_lp(space, b, cs, tr, weights, fejer, q, norm_a, zero_initial):
    band_integrals = q@(weights[:, None]*fejer)
    lq = -(cs*band_integrals[:, space.abs_m])/space.radius
    source = tr-(b[:, :, None]*lq[:, None, :]).reshape(-1, space.nc)
    sr = sparse.csr_matrix(np.vstack([source, -source]))
    sr = sparse.hstack([sr, sparse.csr_matrix((sr.shape[0], 1)),
                        -np.ones((sr.shape[0], 1))], format='csr')
    aub = sparse.vstack([norm_a, sr], format='csr')
    eq = [np.r_[space.oscillation_row(), 0., 0.]]
    rhs = [1.]
    if zero_initial:
        for j in range(space.nb):
            row = np.zeros(space.nc+2); row[j] = 1
            eq.append(row); rhs.append(0.)
    objective = np.r_[np.zeros(space.nc), 1., 1.]
    result = linprog(objective, A_ub=aub, b_ub=np.zeros(aub.shape[0]),
                     A_eq=np.array(eq), b_eq=np.array(rhs),
                     bounds=[(None, None)]*space.nc+[(0, None), (0, None)],
                     method=LP_METHOD, options={'dual_feasibility_tolerance':1e-8,
                                             'primal_feasibility_tolerance':1e-8,
                                             'time_limit':LP_TIME_LIMIT})
    if not result.success:
        raise RuntimeError(result.message)
    return result.x[:space.nc], float(result.x[-2]), float(result.x[-1]), result


def minorized_lp(space, b, cs, tr, weights, fejer, sign_poly,
                  norm_a, zero_initial, lower, upper):
    # A[f] >= integral sign(P_old) P_f / R, with equality at f_old.
    # Therefore BOTH +/-B minus this lower support are sufficient source
    # constraints. This is a difference-of-convex inner approximation.
    c, d = (lower+upper)/2, (upper-lower)/2
    l0 = -cs*(pi*space.abs_m/space.radius)
    defect = tr-c*(b[:, :, None]*l0[:, None, :]).reshape(-1, space.nc)
    moments = sign_poly@(weights[:, None]*fejer)
    support = d*cs*moments[:, space.abs_m]/space.radius
    support = (b[:, :, None]*support[:, None, :]).reshape(-1, space.nc)
    sr = sparse.csr_matrix(np.vstack([defect-support, -defect-support]))
    sr = sparse.hstack([sr, sparse.csr_matrix((sr.shape[0], 1)),
                        -np.ones((sr.shape[0], 1))], format='csr')
    aub = sparse.vstack([norm_a, sr], format='csr')
    eq = [np.r_[space.oscillation_row(), 0., 0.]];rhs=[1.]
    if zero_initial:
        for j in range(space.nb):
            row=np.zeros(space.nc+2);row[j]=1;eq.append(row);rhs.append(0.)
    result=linprog(np.r_[np.zeros(space.nc),1.,1.],A_ub=aub,
                   b_ub=np.zeros(aub.shape[0]),A_eq=np.array(eq),b_eq=np.array(rhs),
                   bounds=[(None,None)]*space.nc+[(0,None),(0,None)],method=LP_METHOD,
                   options={'dual_feasibility_tolerance':1e-8,
                            'primal_feasibility_tolerance':1e-8,
                            'time_limit':LP_TIME_LIMIT})
    if not result.success:raise RuntimeError(result.message)
    return result.x[:space.nc],float(result.x[-2]),float(result.x[-1]),result


def evaluate(space, coefficients, nt, nx, nv, nq, lower, upper):
    weights, fejer, symbol_error = quadrature(space.mv, nq)
    ts, phases, velocities = source_grid(nt, nx, nv)
    maximum = 0.; worst = None; max_abs = 0.
    # Chunking keeps validation memory modest.
    for start in range(0, len(ts), 4096):
        sl = slice(start, min(start+4096, len(ts)))
        b, cs, values, tr = space.rows(ts[sl], phases[sl], velocities[sl])
        _, residual, absolute, _ = optimal_row(space, coefficients, b, cs, tr,
                                             weights, fejer, lower, upper)
        j = int(residual.argmax())
        if residual[j] > maximum:
            maximum = float(residual[j]); index = start+j
            worst = [float(ts[index]), float(phases[index]), float(velocities[index])]
        max_abs = max(max_abs, float(absolute.max()))
    return {'sampled_source_sup':maximum, 'worst_t_phase_v':worst,
            'max_absolute_mark_integral':max_abs,
            'grid':{'nt':nt,'nx':nx,'nv':nv,'nq':nq},
            'constant_symbol_quadrature_error':symbol_error}


def exact_profile(space, coefficients, lower, upper):
    levels = []
    for row in coefficients.reshape(space.degree+1, space.nb):
        series = {}
        for value, (n, m) in zip(row, space.modes):
            value = Fraction(format(float(value), '.17g'))
            if n == 0 and m == 0:
                series[(0, 0)] = series.get((0, 0), Fraction(0))+value
            else:
                for key in [(n, m), (-n, -m)]:
                    series[key] = series.get(key, Fraction(0))+value/2
        levels.append([[n,m,str(value),'0'] for (n,m),value in sorted(series.items()) if value])
    if space.target_kind=='time':
        gap=Fraction(space.time_gap)
        points=[[str(Fraction(3,4)+gap/2),'0','0'],[str(Fraction(3,4)-gap/2),'0','0']]
    else:points=[['3/4','0','0'],['3/4',str(Fraction(1,2*space.frequency)),'0']]
    return {'bits':128, 'velocity_radius':str(space.radius),
            'position_period':str(Fraction(1, space.frequency)),
            'normalized_bounds':[str(lower),str(upper)], 'mode':'full_class',
            'source_grid':{'nt':8,'nx':16,'nv':32},
            'mark_integral_tolerance':'1/1000000000','max_mark_cells':512,
            'f':{'kind':'fourier','levels':levels},
            'points':points}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mx',type=int,default=3);ap.add_argument('--mv',type=int,default=4)
    ap.add_argument('--degree',type=int,default=6);ap.add_argument('--frequency',type=int,default=2)
    ap.add_argument('--radius',type=float,default=4.)
    ap.add_argument('--lower',type=float,default=1.);ap.add_argument('--upper',type=float,default=16.)
    ap.add_argument('--nt',type=int,default=9);ap.add_argument('--nx',type=int,default=24)
    ap.add_argument('--nv',type=int,default=25);ap.add_argument('--nq',type=int,default=96)
    ap.add_argument('--norm-nx',type=int,default=48);ap.add_argument('--norm-nv',type=int,default=64)
    ap.add_argument('--iterations',type=int,default=12);ap.add_argument('--seed',type=int,default=0)
    ap.add_argument('--warmstart',type=Path)
    ap.add_argument('--warm-velocity-scale',type=int,default=1)
    ap.add_argument('--target-kind',choices=['space','time'],default='space')
    ap.add_argument('--time-gap',default='1/16')
    ap.add_argument('--lp-method',choices=['highs-ipm','highs-ds','highs'],default='highs-ipm')
    ap.add_argument('--lp-time-limit',type=float,default=180.)
    ap.add_argument('--zero-initial',action='store_true')
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args(); started=time.monotonic()
    global LP_METHOD,LP_TIME_LIMIT
    LP_METHOD=args.lp_method;LP_TIME_LIMIT=args.lp_time_limit
    if args.frequency < 2 or not 0 < args.lower <= args.upper or args.radius <= 2:
        raise ValueError('Invalid structural parameters or noninterior target pair')
    if not 0<float(Fraction(args.time_gap))<.5:raise ValueError('Time target must remain strictly interior')
    space=Space(args.mx,args.mv,args.degree,args.frequency,args.radius,args.target_kind,args.time_gap)
    t,phase,v=source_grid(args.nt,args.nx,args.nv)
    b,cs,values,tr=space.rows(t,phase,v)
    weights,fejer,symbol_error=quadrature(space.mv,args.nq)
    norm_a,norm_factor=norm_constraints(space,args.norm_nx,args.norm_nv)
    sign_poly=None
    if args.warmstart:
        previous=json.loads(args.warmstart.read_text())
        old=np.array(previous['coefficients']);old_degree=len(old)-1
        if old_degree>space.degree:raise ValueError('Warmstart time degree exceeds new degree')
        elevated=np.zeros((space.degree+1,old.shape[1]))
        for j in range(space.degree+1):
            for l in range(max(0,j-space.degree+old_degree),min(old_degree,j)+1):
                elevated[j] += old[l]*comb(old_degree,l)*comb(space.degree-old_degree,j-l)/comb(space.degree,j)
        initial=np.zeros((space.degree+1,space.nb))
        for j,(n,m) in enumerate(previous['basis']):
            key=(n,m*args.warm_velocity_scale)
            if key in space.modes:initial[:,space.modes.index(key)]+=elevated[:,j]
            elif np.max(np.abs(elevated[:,j]))>1e-8:
                raise ValueError('Warmstart mode outside new basis: '+str(key))
        q,_,_,sign_poly=optimal_row(space,initial.ravel(),b,cs,tr,weights,fejer,args.lower,args.upper)
    elif args.seed:
        rng=np.random.default_rng(args.seed)
        initial=rng.normal(size=space.nc)
        q,_,_,sign_poly=optimal_row(space,initial,b,cs,tr,weights,fejer,args.lower,args.upper)
    else:q=np.full((len(t),args.nq),(args.lower+args.upper)/2)
    history=[];best=None;stop_reason='iteration_budget'
    args.output.parent.mkdir(parents=True,exist_ok=True)
    params={k:str(v) if isinstance(v,Path) else v for k,v in vars(args).items()}
    for iteration in range(args.iterations+1):
        try:
            if sign_poly is None:
                coefficients,m,h,result=frozen_lp(space,b,cs,tr,weights,fejer,q,norm_a,args.zero_initial)
            else:
                coefficients,m,h,result=minorized_lp(space,b,cs,tr,weights,fejer,sign_poly,
                                                     norm_a,args.zero_initial,args.lower,args.upper)
        except RuntimeError as error:
            stop_reason=str(error)
            print(json.dumps({'iteration':iteration,'lp_stop':stop_reason,'elapsed_seconds':time.monotonic()-started}),flush=True)
            if best is None:
                args.output.write_text(json.dumps({'status':'SEARCH_LP_STOPPED_WITHOUT_PROFILE','parameters':params,'stop_reason':stop_reason,'elapsed_seconds':time.monotonic()-started},indent=2)+'\n')
                return
            break
        q,residual,absolute,sign_poly=optimal_row(space,coefficients,b,cs,tr,weights,fejer,args.lower,args.upper)
        current={'iteration':iteration,'frozen_cost':m+h,'norm_upper_estimate':m,
                 'frozen_sample_source':h,'optimal_sample_source':float(residual.max()),
                 'optimal_sample_cost':m+float(residual.max()),
                 'lp_iterations':int(result.nit),'elapsed_seconds':time.monotonic()-started}
        history.append(current);print(json.dumps(current),flush=True)
        best=coefficients,m,h
        progress={'status':'UNVALIDATED_FLOATING_SEARCH_CHECKPOINT','parameters':params,
                  'basis':space.modes,'coefficients':coefficients.reshape(space.degree+1,space.nb).tolist(),
                  'history':history,'norm_upper_estimate':m,'sample_source':float(residual.max()),
                  'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
        args.output.with_name(args.output.stem+'_progress.json').write_text(json.dumps(progress,indent=2)+'\n')
        if iteration>2 and abs(history[-2]['optimal_sample_cost']-current['optimal_sample_cost'])<1e-7:
            stop_reason='discrete_objective_stagnation'
            break
    coefficients,m,h=best
    refined=evaluate(space,coefficients,2*args.nt-1,2*args.nx,2*args.nv-1,
                      2*args.nq,args.lower,args.upper)
    mark_check=evaluate(space,coefficients,args.nt,args.nx,args.nv,
                         4*args.nq,args.lower,args.upper)
    levels=coefficients.reshape(space.degree+1,space.nb)
    mode_sizes={str(n):float(np.abs(levels[:,space.n==n]).sum()) for n in range(space.mx+1)}
    spec=exact_profile(space,coefficients,args.lower,args.upper)
    output={'status':'FLOATING_POINT_CANDIDATE_SEARCH_NOT_A_PROOF',
            'parameters':params,'stop_reason':stop_reason,
            'basis':space.modes,'coefficients':levels.tolist(),'history':history,
            'validation':refined,'mark_refinement_only':mark_check,
            'bernstein_control_norm_factor':norm_factor,'norm_upper_estimate':m,
            'coefficient_time_variation':float(np.max(np.ptp(levels,axis=0))),
            'time_derivative_l1_upper_estimate':float(space.degree*np.max(np.sum(np.abs(np.diff(levels,axis=0)),axis=1))) if space.degree else 0.,
            'spatial_mode_l1_sizes':mode_sizes,
            'sample_normalized_oscillation_lower_estimate':1/(m+refined['sampled_source_sup']),
            'interior_distance':float(Fraction(space.time_gap)) if space.target_kind=='time' else 1/(2*args.frequency),
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'elapsed_seconds':time.monotonic()-started,
            'constant_symbol_quadrature_error':symbol_error}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    spec_path=args.output.with_name(args.output.stem+'_certificate_input.json')
    spec_path.write_text(json.dumps(spec,indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'certificate_input':str(spec_path),
                      'validation':refined,'norm_upper_estimate':m,
                      'mode_sizes':mode_sizes,'elapsed_seconds':output['elapsed_seconds']}),flush=True)


if __name__=='__main__':main()
