#!/usr/bin/env python3
"""Independent floating algebra checks for the root candidate finder.

These checks do not certify a continuum source norm.  The audit note proves
the norm and discrete supporting-functional statements separately.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
from math import comb, pi
import sys
import numpy as np
from numpy.polynomial import polynomial as pol


def main():
    path=Path(__file__).with_name('multimode_inverse_cauchy_search.py')
    raw=path.read_bytes()
    spec=importlib.util.spec_from_file_location('_root_multimode_audit',path)
    module=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=module
    spec.loader.exec_module(module)
    rng=np.random.default_rng(874102)
    space=module.Space(2,3,3,3,4.)
    coefficients=rng.normal(size=(space.degree+1,space.nb))
    t=rng.uniform(.1,.9,23)
    phase=rng.uniform(0,2*pi,23)
    v=rng.uniform(-1,1,23)
    b,cs,values,tr=space.rows(t,phase,v)

    # Independently expand each Bernstein polynomial in ordinary powers,
    # differentiate that power series, and include the actual physical v.
    powers=np.zeros_like(coefficients)
    for j in range(space.degree+1):
        for r in range(space.degree-j+1):
            powers[j+r]+=comb(space.degree,j)*comb(space.degree-j,r)*(-1)**r*coefficients[j]
    manual_value=np.zeros(len(t));manual_transport=np.zeros(len(t))
    for index,(n,m) in enumerate(space.modes):
        amplitude=pol.polyval(t,powers[:,index])
        derivative=pol.polyval(t,pol.polyder(powers[:,index]))
        angle=n*phase+pi*m*v/space.radius
        manual_value+=amplitude*np.cos(angle)
        manual_transport+=derivative*np.cos(angle)-space.k*n*v*amplitude*np.sin(angle)
    value_error=float(np.max(np.abs(values@coefficients.ravel()-manual_value)))
    transport_error=float(np.max(np.abs(tr@coefficients.ravel()-manual_transport)))

    # An independently integrable nonconstant mark row.  For ell>=1,
    # int_0^pi cos(ell theta) D_m(theta)dtheta=pi(m-ell)_+.
    weights,fejer,symbol_error=module.quadrature(space.mv,80)
    nodes,_=np.polynomial.legendre.leggauss(80)
    theta=(nodes+1)*pi/2
    activity=.5*np.cos(phase+v)
    q=2+activity[:,None]*np.cos(theta)[None,:]
    quad_multipliers=-(q@(weights[:,None]*fejer))/space.radius
    exact_multipliers=-(pi/space.radius)*(2*np.arange(space.mv+1)[None,:]
                          +activity[:,None]*np.maximum(np.arange(space.mv+1)-1,0)[None,:])
    mark_error=float(np.max(np.abs(quad_multipliers-exact_multipliers)))

    # Positive-weight support legality for genuinely different profiles.
    _,_,absolute,sign_old=module.optimal_row(space,coefficients.ravel(),b,cs,tr,
                                              weights,fejer,1.,3.)
    local=(b@coefficients)*cs
    grouped=np.stack([local[:,space.abs_m==m].sum(axis=1)
                      for m in range(space.mv+1)],axis=1)
    old_poly=grouped@fejer.T
    support_old=(sign_old*old_poly)@weights/space.radius
    support_equality_error=float(np.max(np.abs(support_old-absolute)))
    gaps=[]
    for _ in range(40):
        other=rng.normal(size=coefficients.shape)
        local=(b@other)*cs
        grouped=np.stack([local[:,space.abs_m==m].sum(axis=1)
                          for m in range(space.mv+1)],axis=1)
        p=grouped@fejer.T
        gaps.append(float(np.min((np.abs(p)-sign_old*p)@weights/space.radius)))

    # Check the norm-grid algebra against an independent dense phase grid.
    norm_a,factor=module.norm_constraints(space,48,64)
    grid_phase,grid_v=np.meshgrid(np.arange(48)*2*pi/48,
                    -space.radius+np.arange(64)*2*space.radius/64,indexing='ij')
    grid_values=space.phase_basis(grid_phase.ravel(),grid_v.ravel())[0]@coefficients.T
    norm_bound=float(np.max(np.abs(grid_values))/factor)
    dense_phase,dense_v=np.meshgrid(np.arange(311)*2*pi/311,
                    -space.radius+np.arange(401)*2*space.radius/401,indexing='ij')
    dense_values=space.phase_basis(dense_phase.ravel(),dense_v.ravel())[0]@coefficients.T
    dense_max=float(np.max(np.abs(dense_values)))
    norm_constraint_slack=float(np.max(norm_a@np.r_[coefficients.ravel(),norm_bound,0.]))
    assert max(value_error,transport_error,mark_error,support_equality_error)<1e-10
    assert min(gaps)>-1e-12 and dense_max<=norm_bound and norm_constraint_slack<1e-10
    result={'status':'INDEPENDENT_FLOAT_ALGEBRA_CHECK_ONLY_NOT_CONTINUUM_CERTIFICATE',
        'root_code_sha256':hashlib.sha256(raw).hexdigest(),
        'audit_code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'power_expansion_value_error':value_error,'physical_transport_error':transport_error,
        'nonconstant_exact_mark_row_error':mark_error,'constant_symbol_error':symbol_error,
        'support_equality_at_old_error':support_equality_error,
        'minimum_support_gap_over_40_new_profiles':min(gaps),
        'norm_grid_factor':factor,'norm_grid_upper_estimate':norm_bound,
        'independent_dense_norm_sample':dense_max,'largest_norm_constraint_residual':norm_constraint_slack}
    output=Path(__file__).parent.parent/'results/lag_multimode_search_algebra_audit.json'
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
