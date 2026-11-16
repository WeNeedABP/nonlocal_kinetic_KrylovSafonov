#!/usr/bin/env python3
"""Outward tensor-Bernstein ranges for the frozen source Taylor polynomial.

Only the finite Taylor-polynomial enclosure is tightened.  The inherited
full-mark support, exact C1 time validation, physical derivative remainder,
complete adaptive cover, receiving norm, and oscillation bound are unchanged.
The old and new polynomial intervals are intersected on every fixed box.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
from functools import lru_cache
import hashlib
import itertools
import json
from math import comb,factorial
from pathlib import Path
import signal
import sys
import time

ROOT=Path(__file__).resolve().parents[3]
OLD=ROOT/'research/2026-11-15-continuation/code'
sys.path.insert(0,str(OLD))
import lag_full_cauchy_fourier_residual_certificate as frc
import lag_cauchy_support_specific_remainder_certificate as remainder
import lag_cauchy_budgeted_complete_support_certificate as budgeted


def times_rational(interval,weight):
    """Exact rational scaling with one outward integer rounding."""
    n,d=weight.numerator,weight.denominator
    left,right=(interval.lo*n,interval.hi*n) if n>=0 else (interval.hi*n,interval.lo*n)
    return frc.I(left//d,frc.ceildiv(right,d))


@lru_cache(maxsize=24)
def transform_weights(order,degree):
    if not 0<=order<=degree:raise ValueError('Tensor degree must contain the Taylor degree')
    alpha=tuple(a for a in itertools.product(range(order+1),repeat=3) if sum(a)<=order)
    one={}
    for a in range(order+1):
        for i in range(degree+1):
            one[a,i]=sum((Fraction(comb(a,l)*(-1)**(a-l)*2**l*comb(i,l),comb(degree,l))
                          for l in range(min(a,i)+1)),Fraction(0))
    rows=[]
    for gamma in itertools.product(range(degree+1),repeat=3):
        row=[]
        for j,a in enumerate(alpha):
            q=one[a[0],gamma[0]]*one[a[1],gamma[1]]*one[a[2],gamma[2]]
            if q:row.append((j,q.numerator,q.denominator))
        rows.append(tuple(row))
    return alpha,tuple(rows)


def polynomial_range(derivatives,radii,order,degree):
    """Enclose sum D^alpha g(0) x^alpha/alpha! on |x_i|<=r_i.

    A derivative entry is an outward dyadic interval.  The identity
    (2u-1)^a=sum_i b_i^(a,D) B_i^D(u), with the exact rational b_i
    in transform_weights, gives a tensor Bernstein representation.  Its
    nonnegative basis functions sum to one, so all values lie between
    the smallest lower and largest upper coefficient endpoints.
    """
    alpha,rows=transform_weights(order,degree);scaled=[]
    for a in alpha:
        weight=Fraction(1)
        for k,r in zip(a,radii):weight*=r**k/factorial(k)
        scaled.append(times_rational(derivatives.get(a,frc.I.exact(0)),weight))
    lower=None;upper=None
    for row in rows:
        lo=hi=0
        for j,n,d in row:
            q=scaled[j]
            left,right=(q.lo*n,q.hi*n) if n>=0 else (q.hi*n,q.lo*n)
            lo+=left//d;hi+=frc.ceildiv(right,d)
        lower=lo if lower is None else min(lower,lo)
        upper=hi if upper is None else max(upper,hi)
    return frc.I(lower,upper)


class TensorBernsteinEngine(remainder.SupportRemainderEngine):
    def __init__(self,spec,piece):
        super().__init__(spec,piece)
        self.tensor_degree=int(self.options.get('tensor_bernstein_degree',2*self.order))
        if not self.order<=self.tensor_degree<=20:
            raise ValueError('Tensor degree must lie between Taylor order and 20')
        self._tensor_records=[]

    def center_derivatives(self,values,v,multipliers):
        self._tensor_records=[]
        return super().center_derivatives(values,v,multipliers)

    def bound_branch(self,derivatives,radii):
        old,interval,rem,scores=super().bound_branch(derivatives,radii)
        bern=polynomial_range(derivatives,radii,self.order,self.tensor_degree)
        intersection=frc.I(max(interval.lo,bern.lo),min(interval.hi,bern.hi))
        if intersection.lo>intersection.hi:raise ArithmeticError('Two valid polynomial ranges do not intersect')
        self._tensor_records.append({'tensor_degree_each_axis':self.tensor_degree,
            'coefficient_count':(self.tensor_degree+1)**3,
            'old_termwise_polynomial_lower':frc.bound_record(interval.lo,False),
            'old_termwise_polynomial_upper':frc.bound_record(interval.hi),
            'tensor_polynomial_lower':frc.bound_record(bern.lo,False),
            'tensor_polynomial_upper':frc.bound_record(bern.hi),
            'chosen_polynomial_lower':frc.bound_record(intersection.lo,False),
            'chosen_polynomial_upper':frc.bound_record(intersection.hi),
            'unchanged_remainder_upper':frc.bound_record(rem),
            'same_box_upper_improvement':frc.bound_record(interval.hi-intersection.hi,False)})
        return intersection.hi+rem,intersection,rem,scores

    def leaf(self,bounds,depth):
        answer=super().leaf(bounds,depth)
        if len(self._tensor_records)!=2:raise RuntimeError('Expected both exact support branches')
        for name,record in zip(('plus_B_minus_d_ell','minus_B_minus_d_ell'),self._tensor_records):
            answer.record['branches'][name]['tensor_bernstein_polynomial']=record
        answer.record['bound_reason']+='; exact tensor-Bernstein Taylor-polynomial enclosure intersected with original range'
        return answer


def certificate(spec,progress=False,wall_time_seconds=None,stop_requested=None):
    original=budgeted.PhysicalTimeEngine
    budgeted.PhysicalTimeEngine=TensorBernsteinEngine
    try:
        result=budgeted.certificate(spec,progress,wall_time_seconds,stop_requested)
    finally:
        budgeted.PhysicalTimeEngine=original
    result['tensor_bernstein_refinement']={
        'polynomial_identity':'exact rational degree-elevated tensor Bernstein representation on the complete centered box',
        'enclosure':'convex hull of outward coefficient intervals, intersected with old termwise interval',
        'remainder':'unchanged audited fixed-support, physical-time remainder',
        'same_box_improvement_only':True,'factory_restored':budgeted.PhysicalTimeEngine is original}
    return result


def self_test():
    frc.configure(96);checks=[]
    # A mixed quadratic tests interactions that the termwise range ignores.
    derivatives={(2,0,0):frc.I.exact(-2),(1,1,0):frc.I.exact(2),(0,2,0):frc.I.exact(-2)}
    ranges={str(d):polynomial_range(derivatives,(Fraction(1),)*3,2,d) for d in (2,4,8)}
    assert ranges['8'].hi<ranges['2'].hi
    assert all(r.lo<=-4*frc.SCALE and r.hi>=0 for r in ranges.values())
    checks.append({'polynomial':'-(x-y)^2','ranges':{d:[frc.bound_record(r.lo,False),frc.bound_record(r.hi)] for d,r in ranges.items()}})
    # Reconstruct every monomial at exact rational points from its exact
    # Bernstein coefficients; this is an algebra check, not numerical sampling.
    algebra=0
    for order,degree in ((0,0),(2,4),(3,5)):
        alpha,rows=transform_weights(order,degree)
        gammas=list(itertools.product(range(degree+1),repeat=3))
        for point in [(Fraction(0),Fraction(1,3),Fraction(1)),(Fraction(2,5),Fraction(3,7),Fraction(5,8))]:
            basis=[]
            for gamma in gammas:
                value=Fraction(1)
                for i,u in zip(gamma,point):value*=comb(degree,i)*u**i*(1-u)**(degree-i)
                basis.append(value)
            for j,a in enumerate(alpha):
                actual=Fraction(0)
                for row,b in zip(rows,basis):
                    actual+=b*sum((Fraction(n,d) for k,n,d in row if k==j),Fraction(0))
                expected=Fraction(1)
                for power,u in zip(a,point):expected*=(2*u-1)**power
                assert actual==expected;algebra+=1
    checks.append({'exact_monomial_bernstein_identities':algebra})
    # Rational scaling must reverse endpoints for negative weights.
    q=frc.I(-7,11);r=times_rational(q,Fraction(-2,3))
    assert r.lo<=Fraction(-22,3) and r.hi>=Fraction(14,3)
    checks.append({'negative_rational_endpoint_order':[r.lo,r.hi]})
    return {'status':'PASSED_EXACT_ALGEBRA_CALIBRATION','checks':checks,
            'scope':'Checks arithmetic implementation; uniform polynomial enclosure follows from the Bernstein identity and positivity.'}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',nargs='?',type=Path);ap.add_argument('--output',type=Path)
    ap.add_argument('--self-test',action='store_true');ap.add_argument('--progress',action='store_true')
    ap.add_argument('--wall-time-seconds',type=float);args=ap.parse_args()
    if args.self_test:result=self_test()
    else:
        if args.input is None:ap.error('An exact rational input is required')
        raw=args.input.read_bytes();spec=json.loads(raw);frc.configure(int(spec.get('bits',128)))
        stopped=[False]
        def request_stop(*unused):stopped[0]=True
        signal.signal(signal.SIGTERM,request_stop);signal.signal(signal.SIGINT,request_stop)
        result=certificate(spec,args.progress,args.wall_time_seconds,lambda:stopped[0])
        result['input_sha256']=hashlib.sha256(raw).hexdigest();result['input_path']=str(args.input)
    result['code_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['dependency_sha256']={Path(module.__file__).name:hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest()
        for module in (frc,remainder,budgeted,budgeted.piecewise,budgeted.local)}
    text=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(text)
    else:print(text)


if __name__=='__main__':main()
