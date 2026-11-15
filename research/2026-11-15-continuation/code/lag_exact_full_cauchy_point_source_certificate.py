#!/usr/bin/env python3
"""Exact full-Cauchy inverse-source interval at one physical point.

Uses the frozen audited Fourier, full-mark, and C1 physical-time backends.
The point lower bound applies to EVERY admissible row for this profile.
It is not a global source upper bound or a regularity counterexample.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import lag_full_cauchy_fourier_residual_certificate as frc
import lag_cauchy_local_support_certificate as local
import lag_cauchy_piecewise_time_support_certificate as piecewise


def nearest_dyadic(value,bits):
    value=frc.rat(value)
    if bits<1:raise ValueError('A positive dyadic precision is required')
    numerator=value.numerator*(1<<bits);denominator=value.denominator
    return Fraction((2*numerator+denominator)//(2*denominator),1<<bits)


def interval_record(value):
    return {'lower':frc.bound_record(value.lo,False),'upper':frc.bound_record(value.hi)}


def certificate(spec,point,max_mark_cells=1024,min_mark_width=Fraction(1,1<<20),
                mark_tolerance=Fraction(1,1<<70)):
    point=tuple(map(frc.rat,point));t,x,v=point
    if not 0<t<=1 or not -1<x<1 or not -1<v<1:
        raise ValueError('A source witness must lie inside the target PDE cylinder')
    if max_mark_cells<1 or not 0<min_mark_width<=1 or mark_tolerance<=0:
        raise ValueError('Invalid full-mark integration budget')
    if 'time_pieces' in spec:
        wrapped=spec
    else:
        wrapped={key:value for key,value in spec.items() if key!='f'}
        wrapped['time_pieces']=[{'left':'0','right':'1','f':spec['f']}]
    pieces,_=piecewise.validate_time_pieces(wrapped)
    piece=next(raw for raw in pieces if raw['left']<=t<=raw['right'])
    engine=piecewise.PhysicalTimeEngine(wrapped,piece)
    u=x/engine.period
    values=engine.time_values(t,u,v)
    coefficients=engine.center_mark_polynomial(values)
    cells,absolute=local.mark_support(coefficients,engine.radius,max_mark_cells,
                                    min_mark_width,mark_tolerance)
    diffusion=frc.C.exact();transport=frc.C.exact()
    for key,value in values[0].items():
        diffusion=diffusion-value*engine.abs_m[abs(key[1])]
        transport=transport+values[1][key]+value*engine.freq_x[key]*v
    diffusion=diffusion.re;transport=transport.re
    centered=transport-diffusion*engine.mid
    radius=absolute*engine.half
    lower=max(0,centered.abs_lower()-radius.hi)
    upper=max(0,centered.abs_upper()-radius.lo)
    return {
        'status':'EXACT_FULL_CAUCHY_POINT_SOURCE_INTERVAL',
        'scope':'The lower bound applies to every admissible row for this exact profile; no global source upper claim',
        'bits':frc.BITS,
        'normalized_ellipticity':[str(engine.lower),str(engine.upper)],
        'physical_ellipticity':[f'({engine.lower})/pi',f'({engine.upper})/pi'],
        'physical_point':[str(coordinate) for coordinate in point],
        'physical_point_decimal':[frc.decimal_of(coordinate) for coordinate in point],
        'normalized_position':str(u),'time_piece_index':piece['index'],
        'time_piece':[str(piece['left']),str(piece['right'])],
        'Tf':interval_record(transport),'L0_f':interval_record(diffusion),
        'A_full_absolute_centered_increment':interval_record(absolute),
        'B_equals_Tf_minus_cL0':interval_record(centered),
        'optimal_point_source_lower':frc.bound_record(lower,False),
        'optimal_point_source_upper':frc.bound_record(upper),
        'mark_signs':[cell['sign'] for cell in cells],
        'mark_bands_theta_over_pi':[[str(cell['left']),str(cell['right']),cell['sign']]
                                  for cell in cells],
        'all_mark_cells_certified_nonnegative':all(cell['sign']==1 for cell in cells),
        'all_mark_cells_certified_nonpositive':all(cell['sign']==-1 for cell in cells),
        'mark_cells':len(cells),
        'arithmetic':'outward integer dyadic intervals with exact rational physical time, position and velocity'}


def self_test():
    spec={'bits':96,'velocity_radius':'4','position_period':'1','normalized_bounds':['1','3'],
          'f':{'kind':'fourier','levels':[[[0,1,'1/2','0'],[0,-1,'1/2','0']]]}}
    eigen=certificate(spec,['3/4','0','0'])
    exact=frc.pi()/4
    lo=int(eigen['optimal_point_source_lower']['scaled_integer'])
    hi=int(eigen['optimal_point_source_upper']['scaled_integer'])
    assert lo<=exact.lo and exact.hi<=hi
    assert eigen['all_mark_cells_certified_nonnegative']
    spec['f']['levels']=[[],[[1,0,'0','-1/2'],[-1,0,'0','1/2']]]
    transport=certificate(spec,['3/4','1/8','1/2'])
    assert int(transport['A_full_absolute_centered_increment']['upper']['scaled_integer'])==0
    assert transport['optimal_point_source_lower']==transport['Tf']['lower']
    assert transport['optimal_point_source_upper']==transport['Tf']['upper']
    for point in (['0','0','0'],['3/4','1','0'],['3/4','0','-1']):
        try:certificate(spec,point)
        except ValueError:pass
        else:raise AssertionError('A source point outside Q was accepted')
    return {'status':'PASSED','checks':[
        'full Cauchy eigenmode has exact minimal source pi/4 at its velocity maximum',
        'physical v f_x transport is retained in a velocity-independent profile',
        'PDE-cylinder boundary exclusions are enforced'],
        'eigenmode_source_interval':{
            'lower':eigen['optimal_point_source_lower'],'upper':eigen['optimal_point_source_upper']},
        'transport_source_interval':{
            'lower':transport['optimal_point_source_lower'],'upper':transport['optimal_point_source_upper']}}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',type=Path)
    parser.add_argument('--point',nargs=3)
    parser.add_argument('--dyadic-bits',type=int)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if args.self_test:
        result=self_test()
    else:
        if args.input is None or args.point is None:parser.error('Exact input and physical point are required')
        raw=args.input.read_bytes();spec=json.loads(raw,parse_float=str)
        point=([nearest_dyadic(x,args.dyadic_bits) for x in args.point]
               if args.dyadic_bits is not None else list(map(frc.rat,args.point)))
        result=certificate(spec,point)
        result['requested_point']=args.point
        result['point_selection_dyadic_bits']=args.dyadic_bits
        result['input_path']=str(args.input)
        result['input_sha256']=hashlib.sha256(raw).hexdigest()
    result['certifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['piecewise_wrapper_sha256']=hashlib.sha256(Path(piecewise.__file__).read_bytes()).hexdigest()
    result['local_support_sha256']=hashlib.sha256(Path(local.__file__).read_bytes()).hexdigest()
    result['frc_sha256']=hashlib.sha256(Path(frc.__file__).read_bytes()).hexdigest()
    encoded=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(encoded)
    else:print(encoded,end='')


if __name__=='__main__':main()
