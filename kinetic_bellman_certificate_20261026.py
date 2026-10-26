#!/usr/bin/env python3
"""Exact-rational residual certificate for a FINITE grid maximum bracket.

Every input float is interpreted as its exact dyadic rational. This certifies
the explicitly specified finite stencil, not a continuum approximation bound.
No rounded solver dual bound is used. Rational residual barriers establish
both a universal upper bound and existence of a nearby feasible lower witness.
"""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from kinetic_spacetime_milp_20261026 import Model


def rational(value):return Q(float(value))
def qrecord(value):return {'numerator':str(value.numerator),'denominator':str(value.denominator),'decimal':float(value)}


def model_fixed():
    model=Model(9,2,6,1,.25,4,.75,0,'smooth','smooth',.25,'smooth')
    fixed=np.flatnonzero(model.base_lower==model.base_upper)
    ii=np.where(fixed<model.n_f,(fixed//model.nv)%model.nx,(fixed-model.n_f)%model.nx)
    model.base_lower[fixed]=model.base_upper[fixed]=.5+.5*np.tanh(4*model.x[ii])
    return model,fixed


def exact_residuals(model,values,mode,coefficients=None):
    """Independent rational array arithmetic, not the sparse assembly."""
    vals=[rational(v) for v in values]
    weights=[rational(w) for w in model.weights]
    dt,dx=rational(model.dt),rational(model.dx)
    lam,upper=rational(model.lam),rational(model.upper)
    residuals=[]
    for row,(n,i,j) in enumerate(model.bases):
        base=vals[model.fid(n,i,j)]
        v=rational(model.v[j])
        transport=(base-vals[model.fid(n-1,i,j)])/dt
        if v>0:transport+=v*(base-vals[model.fid(n,i-1,j)])/dx
        elif v<0:transport+=v*(vals[model.fid(n,i+1,j)]-base)/dx
        ds=[]
        for k in model.ks:
            left=vals[model.fid(n,i,j-k)] if j-k>=0 else vals[model.eid(n,i)]
            right=vals[model.fid(n,i,j+k)] if j+k<model.nv else vals[model.eid(n,i)]
            ds.append(left+right-2*base)
        ds.append(2*(vals[model.eid(n,i)]-base))
        if mode=='upper':a=[upper if d>0 else lam for d in ds]
        elif mode=='lower':a=[lam if d>0 else upper for d in ds]
        else:
            a=[rational(x) for x in coefficients[row]]
            assert all(lam<=x<=upper for x in a)
        collision=sum(w*k*d for w,k,d in zip(weights,a,ds))
        residuals.append(transport-collision)
    return residuals,vals


def main():
    model,fixed=model_fixed();envelopes=[];histories=[]
    for sign in (1,-1):
        current=model.fixed_policy_solution(model.lam);history=[]
        for iteration in range(100):
            differences=model.diff_values(current.x)
            coefficient=np.where(sign*differences>1e-13,model.upper,model.lam)
            next_value=model.fixed_policy_solution(coefficient)
            change=float(np.max(abs(next_value.x-current.x)))
            history.append({'iteration':iteration,'maximum_change':change})
            current=next_value
            if change<1e-12:break
        envelopes.append(current);histories.append(history)
    U,L=envelopes
    path=Path('kinetic_bellman_envelope_m2_c16_20261026.npz')
    np.savez_compressed(path,upper=U.x,lower=L.x,upper_kernel=U.coefficient,
                        lower_kernel=L.coefficient,boundary=model.base_lower[fixed],
                        fixed_indices=fixed,weights=model.weights)
    # Boundary values are checked as exact doubles, hence exact dyadic rationals.
    assert np.array_equal(U.x[fixed],model.base_lower[fixed])
    assert np.array_equal(L.x[fixed],model.base_lower[fixed])
    ru,uq=exact_residuals(model,U.x,'upper')
    rl,lq=exact_residuals(model,L.x,'lower')
    eu=max(Q(0),-min(ru));el=max(Q(0),max(rl))
    hi=model.fid(model.nt,(model.nx-1)//2+1,2*model.vm)
    lo=model.fid(model.nt,(model.nx-1)//2,2*model.vm)
    horizon=rational(model.dt)*model.nt
    universal_upper=uq[hi]-lq[lo]+(eu+el)*horizon
    witness_path=Path('kinetic_global_fixed_m2_c16_run2_20261026_incumbent_0001.npz')
    witness=np.load(witness_path)
    values=np.r_[witness['f'].ravel(),witness['far'].ravel()]
    coefficients=witness['selected_kernel']
    assert np.array_equal(values[fixed],model.base_lower[fixed])
    rw,wq=exact_residuals(model,values,'policy',coefficients)
    ew=max(map(abs,rw))
    feasible_lower=wq[hi]-wq[lo]-2*ew*horizon
    certificate={
        'scope':'Exact finite-stencil rational bracket; input floats are exact dyadic rationals. No continuum claim.',
        'configuration':dict(nx=9,vm=2,nt=6,lam=.25,upper=4.,sigma=1.,horizon=.75,
                             fixed_profile='g_i is the stored binary64 value of (1+tanh(4*x_i))/2'),
        'universal_objective_upper':qrecord(universal_upper),
        'existing_feasible_objective_lower':qrecord(feasible_lower),
        'relative_bracket_width':qrecord((universal_upper-feasible_lower)/feasible_lower),
        'upper_barrier_slope':qrecord(eu),'lower_barrier_slope':qrecord(el),
        'witness_residual_barrier_slope':qrecord(ew),
        'upper_residual_min':qrecord(min(ru)),'upper_residual_max':qrecord(max(ru)),
        'lower_residual_min':qrecord(min(rl)),'lower_residual_max':qrecord(max(rl)),
        'exact_boundary_equalities':True,'policy_iterations':histories,
        'weights_as_exact_rationals':[qrecord(rational(w)) for w in model.weights],
        'envelope_npz_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'witness_npz_sha256':hashlib.sha256(witness_path.read_bytes()).hexdigest(),
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'model_sha256':hashlib.sha256(Path('kinetic_spacetime_milp_20261026.py').read_bytes()).hexdigest()}
    Path('kinetic_bellman_certificate_20261026.json').write_text(json.dumps(certificate,indent=2)+'\n')
    print(json.dumps({k:certificate[k] for k in ('universal_objective_upper',
          'existing_feasible_objective_lower','relative_bracket_width','upper_barrier_slope',
          'lower_barrier_slope','witness_residual_barrier_slope')}),flush=True)


if __name__=='__main__':main()
