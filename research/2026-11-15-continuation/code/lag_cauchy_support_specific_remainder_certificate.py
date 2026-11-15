#!/usr/bin/env python3
"""Exact fixed-support/time-restricted remainders for complete C1 certificates.

The frozen piecewise wrapper supplies validation, physical-time boxes,
complete adaptive cover, norm and point certificates.  This separate engine
only tightens each Taylor remainder by retaining its actual signed support
multiplier and its restricted Bernstein time controls.  Every chosen bound
is the minimum of this bound and the frozen uniform-Lambda bound.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from functools import lru_cache
import hashlib
import itertools
import json
from math import comb, factorial
from pathlib import Path

import lag_full_cauchy_fourier_residual_certificate as frc
import lag_cauchy_local_support_certificate as local
import lag_cauchy_piecewise_time_support_certificate as piecewise


def split_controls(levels, position):
    """de Casteljau split, including both endpoint control arrays."""
    position=frc.rat(position)
    if not 0<=position<=1:
        raise ValueError('A Bernstein split must lie in its parameter interval')
    work=levels
    left=[work[0]];right=[work[-1]]
    while len(work)>1:
        following=[]
        for first,second in zip(work,work[1:]):
            series={}
            frc.series_add(series,first,frc.I.exact(1-position))
            frc.series_add(series,second,frc.I.exact(position))
            following.append(series)
        work=following
        left.append(work[0]);right.append(work[-1])
    return left,list(reversed(right))


def restrict_controls(levels,left,right):
    """Same polynomial on [left,right], now parameterized by [0,1]."""
    if not 0<=left<right<=1:
        raise ValueError('Invalid positive Bernstein restriction interval')
    if right!=1:
        levels=split_controls(levels,right)[0]
    if left:
        levels=split_controls(levels,left/right)[1]
    return levels


class SupportRemainderEngine(piecewise.PhysicalTimeEngine):
    def __init__(self,spec,piece):
        super().__init__(spec,piece)
        self._current_bounds=None
        self._current_multipliers=None
        self._branch_number=0
        self._branch_remainder_records=[]

    @lru_cache(maxsize=128)
    def restricted_derivative_controls(self,a,physical_left,physical_right,degree):
        # self.td[a] ALREADY represents d_t^a f, including h^(-a).
        # Restrict its values; do not differentiate a restricted parameter.
        left=(physical_left-self.left)/self.length
        right=(physical_right-self.left)/self.length
        levels=restrict_controls(self.td[a],left,right)
        if len(levels)-1!=degree:
            levels=frc.elevate(levels,degree)
        return levels

    def exact_support_remainder_bounds(self,sign,multipliers,bounds):
        if sign not in (-1,1):
            raise ValueError('A branch sign must be plus or minus one')
        physical_left,physical_right=bounds[0]
        velocity_center=sum(bounds[2])/2
        velocity_radius=(bounds[2][1]-bounds[2][0])/2
        diagonal={m:self.abs_m[m]*(self.mid*sign)-multipliers[m]*self.half
                  for m in range(self.max_m+1)}
        coefficient_factor={key:frc.C(diagonal[abs(key[1])],frc.I.exact(0))
                            +self.freq_x[key]*(sign*velocity_center)
                            for key in self.keys}
        zero=frc.C.exact()
        chosen={};details=[]
        for alpha in self.remainder_indices:
            a,b,c=alpha
            degree=max(len(self.td[a]),len(self.td[a+1]))-1
            first=self.restricted_derivative_controls(a,physical_left,physical_right,degree)
            next_time=self.restricted_derivative_controls(a+1,physical_left,physical_right,degree)
            centered_norm=transport_norm=0
            for first_series,next_series in zip(first,next_time):
                centered_sum=transport_sum=0
                for key in self.keys:
                    value=first_series.get(key,zero)
                    next_value=next_series.get(key,zero)
                    factor=self.factors[b,c][key]
                    coefficient=(next_value*sign+value*coefficient_factor[key])*factor
                    if c:
                        coefficient=coefficient+value*self.freq_x[key]*self.factors[b,c-1][key]*(sign*c)
                    centered_sum+=coefficient.norm_upper()
                    transport_sum+=(value*self.freq_x[key]*factor).norm_upper()
                centered_norm=max(centered_norm,centered_sum)
                transport_norm=max(transport_norm,transport_sum)
            combined=centered_norm+local.rat_upper(transport_norm,velocity_radius)
            original=self.remainders[alpha]
            bound=min(original,combined)
            chosen[alpha]=bound
            details.append([a,b,c,str(bound),str(combined),str(original)])
        return chosen,details

    def center_derivatives(self,values,v,multipliers):
        result=super().center_derivatives(values,v,multipliers)
        self._current_multipliers=multipliers
        self._branch_number=0
        self._branch_remainder_records=[]
        return result

    def bound_branch(self,derivatives,radii):
        if self._branch_number not in (0,1) or self._current_bounds is None:
            raise RuntimeError('A fixed-support bound needs its current complete leaf')
        sign=1 if self._branch_number==0 else -1
        chosen,details=self.exact_support_remainder_bounds(
            sign,self._current_multipliers,self._current_bounds)
        original=self.remainders
        self.remainders=chosen
        try:
            result=super().bound_branch(derivatives,radii)
        finally:
            self.remainders=original
        self._branch_remainder_records.append(details)
        self._branch_number+=1
        return result

    def leaf(self,bounds,depth):
        self._current_bounds=bounds
        leaf=super().leaf(bounds,depth)
        if self._branch_number!=2:
            raise RuntimeError('The two fixed-support branches were not both bounded')
        leaf.record['bound_reason']=(f'full-mark support and centered total-order-{self.order} Taylor; '
            'remainder uses actual support, physical-velocity center, and exact restricted '
            'Bernstein time controls, capped by the audited uniform-Lambda bound')
        for name,details in zip(('plus_B_minus_d_ell','minus_B_minus_d_ell'),
                                self._branch_remainder_records):
            branch=leaf.record['branches'][name]
            branch['remainder_derivative_bounds_columns']=[
                'time_order','normalized_position_order','physical_velocity_order',
                'chosen_scaled_bound','support_time_scaled_bound','uniform_scaled_bound']
            branch['remainder_derivative_bounds']=details
        return leaf


def certificate(spec,progress=False):
    # The wrapper's factory is module-local.  One sequential certificate is
    # evaluated in this process, and the frozen class is restored on EVERY
    # exit.  No wrapper/back-end file is edited or silently overwritten.
    original=piecewise.PhysicalTimeEngine
    piecewise.PhysicalTimeEngine=SupportRemainderEngine
    try:
        result=piecewise.certificate(spec,progress=progress)
    finally:
        piecewise.PhysicalTimeEngine=original
    result['remainder_refinement']={
        'method':'actual fixed-support multipliers and exact restricted/elevated physical-time Bernstein controls',
        'physical_velocity_remainder':'radius_v times the derivative Fourier norm of f_x',
        'coarse_bound_cap':'each derivative bound is min(new exact bound, frozen uniform-Lambda bound)',
        'time_derivatives':'formed and physically scaled BEFORE restriction; no local-time derivative substitution',
        'frozen_wrapper_restored':piecewise.PhysicalTimeEngine is original}
    return result


def evaluate_controls(levels,parameter,key):
    degree=len(levels)-1
    answer=frc.C.exact()
    for j,series in enumerate(levels):
        weight=Fraction(comb(degree,j))*parameter**j*(1-parameter)**(degree-j)
        answer=answer+series.get(key,frc.C.exact())*weight
    return answer


def self_test():
    spec=piecewise.calibration_spec()
    # Add t^3 cos(2pi u+2pi v/R), in exact physical cubic controls.
    for raw in spec['time_pieces']:
        left,right=frc.rat(raw['left']),frc.rat(raw['right']);h=right-left
        controls=[left**3,left**3+h*left**2,right**3-h*right**2,right**3]
        for series,amplitude in zip(raw['f']['levels'],controls):
            series.extend([[1,2,str(amplitude/2),'0'],[-1,-2,str(amplitude/2),'0']])
    pieces,_=piecewise.validate_time_pieces(spec)
    checked_derivatives=checked_restrictions=0
    for raw in pieces:
        engine=SupportRemainderEngine(spec,raw)
        left=engine.left+engine.length/4
        right=engine.left+3*engine.length/4
        bounds=((left,right),(Fraction(1,8),Fraction(3,8)),(Fraction(-3,4),Fraction(1,4)))
        for a in range(5):
            levels=engine.restricted_derivative_controls(a,left,right,len(engine.td[a])-1)
            for parameter in (Fraction(0),Fraction(1,3),Fraction(1)):
                physical_time=left+(right-left)*parameter
                expected=(Fraction(factorial(3),2*factorial(3-a))*physical_time**(3-a)
                          if a<=3 else Fraction(0))
                value=evaluate_controls(levels,parameter,(1,2)).re
                exact=frc.I.exact(expected)
                assert value.lo<=exact.lo and exact.hi<=value.hi
                checked_restrictions+=1
        center=tuple((a+b)/2 for a,b in bounds)
        values=engine.time_values(*center)
        coefficients=engine.center_mark_polynomial(values)
        cells,_=local.mark_support(coefficients,engine.radius,64,Fraction(1,128),Fraction(1,10**8))
        multipliers=engine.support_multipliers(cells)
        plus,_=engine.exact_support_remainder_bounds(1,multipliers,bounds)
        minus,_=engine.exact_support_remainder_bounds(-1,multipliers,bounds)
        old_indices=engine.indices;old_order=engine.order
        engine.indices=engine.remainder_indices
        # Center tests now use order p+1, hence also the stored d_t^(p+2)
        # coefficient array. The production center uses only order p.
        engine.order=old_order+1
        try:
            for point in itertools.product(*[(a,(a+b)/2,b) for a,b in bounds]):
                values=engine.time_values(*point)
                dp,dm,_=engine.center_derivatives(values,point[2],multipliers)
                for alpha in engine.remainder_indices:
                    assert dp[alpha].abs_upper()<=plus[alpha]
                    assert dm[alpha].abs_upper()<=minus[alpha]
                    checked_derivatives+=2
        finally:
            engine.indices=old_indices
            engine.order=old_order
        refined=engine.leaf(bounds,0)
        coarse=piecewise.PhysicalTimeEngine(spec,raw).leaf(bounds,0)
        assert refined.upper<=coarse.upper
        for key in ('plus_B_minus_d_ell','minus_B_minus_d_ell'):
            assert int(refined.record['branches'][key]['absolute_remainder_upper']['scaled_integer'])<=int(
                coarse.record['branches'][key]['absolute_remainder_upper']['scaled_integer'])
    calibration=certificate(piecewise.calibration_spec())
    assert calibration['adaptive']['requested_target_met']
    assert calibration['remainder_refinement']['frozen_wrapper_restored']
    return {'status':'PASSED','checks':[
        'exact de Casteljau restriction of physical derivatives of t^3 across unequal pieces',
        'branch-specific remainder dominates every sampled full mixed derivative on complete test boxes',
        'refined remainder and same-leaf bound never exceed the audited uniform bound',
        'complete C1 mixed-profile certificate meets its target with the frozen wrapper restored'],
        'exact_restriction_values_checked':checked_restrictions,
        'mixed_derivative_interval_checks':checked_derivatives,
        'calibration_source_upper':calibration['optimal_source_sup_upper_on_Q'],
        'calibration_adaptive':calibration['adaptive']}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',nargs='?',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--progress',action='store_true')
    args=parser.parse_args()
    if args.self_test:
        result=self_test()
    else:
        if args.input is None:parser.error('An exact C1 piecewise input is required')
        raw=args.input.read_bytes()
        result=certificate(json.loads(raw,parse_float=str),progress=args.progress)
        result['input_sha256']=hashlib.sha256(raw).hexdigest()
    result['certifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['piecewise_wrapper_sha256']=hashlib.sha256(Path(piecewise.__file__).read_bytes()).hexdigest()
    result['local_support_backend_sha256']=hashlib.sha256(Path(local.__file__).read_bytes()).hexdigest()
    result['frc_backend_sha256']=hashlib.sha256(Path(frc.__file__).read_bytes()).hexdigest()
    encoded=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(encoded)
    else:print(encoded,end='')


if __name__=='__main__':main()
