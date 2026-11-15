#!/usr/bin/env python3
"""Sharpen an audited real-Fourier grid norm by the exact secant inequality.

This is a NORM-ONLY refinement.  It verifies the exact input hash, real
Fourier controls and grid degree, then reuses the parent certificate's
already certified grid maximum and full source upper bound.  It does not
claim to independently recompute that grid or the source leaf payload.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import lag_full_cauchy_fourier_residual_certificate as frc
import lag_cauchy_piecewise_time_support_certificate as piecewise


def secant_factor(degree_u,degree_v,grid_u,grid_v):
    if min(degree_u,degree_v)<0 or grid_u<=2*degree_u or grid_v<=2*degree_v:
        raise ValueError('Each positive grid size must exceed twice its Fourier degree')
    cosine_u=frc.phase(Fraction(degree_u,grid_u)).re if degree_u else frc.I.exact(1)
    cosine_v=frc.phase(Fraction(degree_v,grid_v)).re if degree_v else frc.I.exact(1)
    if min(cosine_u.lo,cosine_v.lo)<=0:
        raise ValueError('Cosine positivity needs a finer arithmetic precision')
    factor=Fraction(frc.SCALE*frc.SCALE,cosine_u.lo*cosine_v.lo)
    return factor,cosine_u,cosine_v


def exact_control_degrees(spec):
    if 'time_pieces' in spec:
        pieces,_=piecewise.validate_time_pieces(spec)
        controls=[series for piece in pieces for series in piece['levels']]
    else:
        profile=spec['f']
        if profile.get('kind','fourier')!='fourier':
            raise ValueError('This norm-only validator accepts exact real Fourier controls')
        controls=[piecewise.exact_series(series) for series in profile['levels']]
    if not controls:
        raise ValueError('At least one exact control polynomial is required')
    keys=set().union(*(set(series) for series in controls))
    return max((abs(k) for k,m in keys),default=0),max((abs(m) for k,m in keys),default=0),len(controls)


def scaled_record(record,bits):
    if int(record['scale_bits'])!=bits:
        raise ValueError('The parent certificate mixes scale precisions')
    return int(record['scaled_integer'])


def refine(input_raw,parent_raw):
    spec=json.loads(input_raw,parse_float=str)
    parent=json.loads(parent_raw,parse_float=str)
    if parent.get('input_sha256')!=hashlib.sha256(input_raw).hexdigest():
        raise ValueError('The parent certificate does not bind these exact input bytes')
    bits=int(parent['bits']);frc.configure(bits)
    if int(spec.get('bits',128))!=bits:
        raise ValueError('Input and parent certificate precisions disagree')
    degree_u,degree_v,control_count=exact_control_degrees(spec)
    grid=parent['norm_grid'];grid_u=int(grid['nu']);grid_v=int(grid['nv'])
    if degree_u>int(grid['spatial_degree']) or degree_v>int(grid['velocity_degree']):
        raise ValueError('The recorded grid does not cover the exact input degrees')
    counted=grid.get('time_control_polynomials_checked',grid.get('control_polynomials_checked'))
    if counted is not None and int(counted)!=control_count:
        raise ValueError('The recorded grid does not cover every input time control')
    factor,cosine_u,cosine_v=secant_factor(degree_u,degree_v,grid_u,grid_v)
    grid_maximum=scaled_record(grid['grid_maximum'],bits)
    if grid_maximum<0:
        raise ValueError('An absolute grid norm must be nonnegative')
    secant_upper=frc.ceildiv(grid_maximum*factor.numerator,factor.denominator)
    original_upper=scaled_record(parent['solution_sup_upper'],bits)
    source_upper=scaled_record(parent['optimal_source_sup_upper_on_Q'],bits)
    oscillation_lower=scaled_record(parent['oscillation_lower'],bits)
    if min(original_upper,source_upper,oscillation_lower)<0:
        raise ValueError('Parent bounds must have their stated nonnegative signs')
    solution_upper=min(original_upper,secant_upper)
    denominator=solution_upper+source_upper
    normalized=Fraction(oscillation_lower,denominator) if denominator else Fraction(0)
    return {
        'status':'REAL_TRIGONOMETRIC_NORM_REFINEMENT_OF_AUDITED_PARENT',
        'scope':'Reuses the explicitly bound parent grid maximum and complete source certificate; no independent grid/source recomputation',
        'bits':bits,
        'input_sha256':hashlib.sha256(input_raw).hexdigest(),
        'parent_certificate_sha256':hashlib.sha256(parent_raw).hexdigest(),
        'parent_certifier_sha256':parent.get('certifier_sha256'),
        'parent_source_status':parent.get('status'),
        'real_control_polynomials_verified':control_count,
        'spatial_degree':degree_u,'velocity_degree':degree_v,
        'norm_grid':{'nu':grid_u,'nv':grid_v,
                     'certified_grid_maximum_reused':grid['grid_maximum']},
        'cosine_interval_scaled':{
            'position':[str(cosine_u.lo),str(cosine_u.hi)],
            'velocity':[str(cosine_v.lo),str(cosine_v.hi)]},
        'exact_rational_upper_for_secant_product':str(factor),
        'secant_product_upper_decimal':frc.decimal_of(factor),
        'original_solution_sup_upper':parent['solution_sup_upper'],
        'secant_grid_solution_sup_upper':frc.bound_record(secant_upper),
        'solution_sup_upper':frc.bound_record(solution_upper),
        'optimal_source_sup_upper_on_Q':parent['optimal_source_sup_upper_on_Q'],
        'oscillation_lower':parent['oscillation_lower'],
        'distance_upper':parent['distance_upper'],
        'points':spec['points'],
        'normalized_oscillation_lower_exact':str(normalized),
        'normalized_oscillation_lower_decimal':frc.decimal_of(normalized,False)}


def self_test():
    frc.configure(96)
    factor,_,_=secant_factor(0,0,1,1)
    assert factor==1
    # A translated product cosine attains the tensor norming factor on
    # grids whose periods have sixteen samples per oscillation.
    factor,cu,cv=secant_factor(3,4,48,64)
    grid=(cu*cv).hi
    upper=frc.ceildiv(grid*factor.numerator,factor.denominator)
    assert frc.SCALE<=upper<=frc.SCALE+1000
    assert factor<Fraction(64,49)
    for degrees in ((1,0,2,1),(0,2,1,4),(-1,0,8,1)):
        try:secant_factor(*degrees)
        except ValueError:pass
        else:raise AssertionError('An invalid grid/degree combination was accepted')
    return {'status':'PASSED','checks':[
        'degree-zero factor is exactly one',
        'sharp translated tensor cosine norm enclosed at ninety-six bits',
        'invalid Nyquist and negative-degree inputs rejected',
        'new exact factor is smaller than the old Fejer factor on the actual calibration grid'],
        'calibration_secant_product_upper':frc.decimal_of(factor),
        'sharp_tensor_cosine_norm_upper':frc.bound_record(upper)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path)
    parser.add_argument('--parent',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if args.self_test:
        result=self_test()
    else:
        if args.input is None or args.parent is None:
            parser.error('Both exact input and parent certificate are required')
        result=refine(args.input.read_bytes(),args.parent.read_bytes())
        result['parent_certificate_path']=str(args.parent)
        result['input_path']=str(args.input)
    result['norm_refiner_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['frc_backend_sha256']=hashlib.sha256(Path(frc.__file__).read_bytes()).hexdigest()
    encoded=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(encoded)
    else:print(encoded,end='')


if __name__=='__main__':main()
