#!/usr/bin/env python3
"""Exact time Bernstein controls with a spatial/velocity Taylor remainder.

This calibration-only module bounds the same fixed-support source branches
as TBE26.  Physical time is kept polynomial-exact; only(u,v) are expanded.
It does not modify any running certificate engine or assert a global cover.
"""
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import itertools
import json
from math import comb,factorial
from pathlib import Path
import time
import challenge_tensor_bernstein_source_certificate as tensor
frc=tensor.frc


@lru_cache(maxsize=16)
def weights_2d(order,degree):
    if not 0<=order<=degree:raise ValueError('The tensor degree must contain the Taylor polynomial')
    alpha=tuple(a for a in itertools.product(range(order+1),repeat=2) if sum(a)<=order)
    one={(a,i):sum((F(comb(a,l)*(-1)**(a-l)*2**l*comb(i,l),comb(degree,l))
                    for l in range(min(a,i)+1)),F(0))
         for a in range(order+1) for i in range(degree+1)}
    rows=[]
    for gamma in itertools.product(range(degree+1),repeat=2):
        row=[]
        for j,a in enumerate(alpha):
            value=one[a[0],gamma[0]]*one[a[1],gamma[1]]
            if value:row.append((j,value.numerator,value.denominator))
        rows.append(tuple(row))
    return alpha,tuple(rows)


def range_2d(derivatives,radii,order,degree):
    alpha,rows=weights_2d(order,degree);scaled=[]
    for a in alpha:
        weight=F(1)
        for k,r in zip(a,radii):weight*=r**k/factorial(k)
        scaled.append(tensor.times_rational(derivatives[a],weight))
    lower=None;upper=None
    for row in rows:
        lo=hi=0
        for j,n,d in row:
            value=scaled[j]
            left,right=(value.lo*n,value.hi*n) if n>=0 else (value.hi*n,value.lo*n)
            lo+=left//d;hi+=frc.ceildiv(right,d)
        lower=lo if lower is None else min(lower,lo)
        upper=hi if upper is None else max(upper,hi)
    return frc.I(lower,upper)


def exact_time_branch(engine,bounds,multipliers,sign,degree=10):
    if sign not in(-1,1):raise ValueError('A branch sign is required')
    order=engine.order
    if order<1:raise ValueError('The affine-velocity remainder formula here uses order at least one')
    tleft,tright=bounds[0];u=sum(bounds[1])/2;v=sum(bounds[2])/2
    ru=(bounds[1][1]-bounds[1][0])/2;rv=(bounds[2][1]-bounds[2][0])/2
    time_degree=max(len(engine.td[0]),len(engine.td[1]))-1
    first=engine.restricted_derivative_controls(0,tleft,tright,time_degree)
    derivative=engine.restricted_derivative_controls(1,tleft,tright,time_degree)
    phases={key:frc.phase((2*key[0]*u+F(key[1],1)*v/engine.radius)%2) for key in engine.keys}
    diagonal={m:engine.abs_m[m]*(engine.mid*sign)-multipliers[m]*engine.half
              for m in range(engine.max_m+1)}
    alpha,_=weights_2d(order,degree);zero=frc.C.exact();records=[];branch_upper=None
    for j,(f,ft) in enumerate(zip(first,derivative)):
        coefficients={};transport={}
        for key in engine.keys:
            value=f.get(key,zero)
            factor=frc.C(diagonal[abs(key[1])],frc.I.exact(0))+engine.freq_x[key]*(sign*v)
            coefficients[key]=ft.get(key,zero)*sign+value*factor
            transport[key]=value*engine.freq_x[key]*sign
        derivatives={}
        for a,b in alpha:
            value=frc.C.exact()
            for key in engine.keys:
                term=coefficients[key]*engine.factors[a,b][key]
                if b:term=term+transport[key]*engine.factors[a,b-1][key]*b
                value=value+term*phases[key]
            derivatives[a,b]=value.re
        polynomial=range_2d(derivatives,(ru,rv),order,degree)
        remainder=0
        for key in engine.keys:
            # R bounds |k_u h_u+k_v h_v| on the whole real box.
            radius=frc.I.exact(F(engine.freq_u[key].norm_upper(),frc.SCALE))*ru+\
                   frc.I.exact(F(engine.freq_v[key].norm_upper(),frc.SCALE))*rv
            r=radius.hi
            remainder+=frc.ceildiv(coefficients[key].norm_upper()*r**(order+1),
                                   frc.SCALE**(order+1)*factorial(order+1))
            remainder+=frc.ceildiv(rv.numerator*transport[key].norm_upper()*r**order,
                                   rv.denominator*frc.SCALE**order*factorial(order))
        upper=polynomial.hi+remainder
        branch_upper=upper if branch_upper is None else max(branch_upper,upper)
        records.append({'time_control_index':j,'polynomial_lower':frc.bound_record(polynomial.lo,False),
                        'polynomial_upper':frc.bound_record(polynomial.hi),
                        'spatial_velocity_remainder_upper':frc.bound_record(remainder),
                        'control_upper':frc.bound_record(upper)})
    return branch_upper,{'physical_time_interval':[str(tleft),str(tright)],
                        'time_bernstein_degree':time_degree,'space_velocity_taylor_order':order,
                        'spatial_tensor_degree_each_axis':degree,'controls':records,
                        'branch_upper':frc.bound_record(branch_upper)}


def self_test():
    frc.configure(96);checked=0
    for order,degree in ((0,0),(2,4),(5,10)):
        alpha,rows=weights_2d(order,degree);gammas=list(itertools.product(range(degree+1),repeat=2))
        for point in [(F(1,3),F(4,7)),(F(0),F(1))]:
            basis=[comb(degree,i)*point[0]**i*(1-point[0])**(degree-i)*
                   comb(degree,j)*point[1]**j*(1-point[1])**(degree-j) for i,j in gammas]
            for index,a in enumerate(alpha):
                actual=sum((value*sum((F(n,d) for k,n,d in row if k==index),F(0))
                            for value,row in zip(basis,rows)),F(0))
                assert actual==(2*point[0]-1)**a[0]*(2*point[1]-1)**a[1];checked+=1
    return {'status':'PASSED_EXACT_2D_BERNSTEIN_IDENTITIES','identities_checked':checked}


def main():
    root=Path(__file__).resolve().parents[3]
    source=root/'research/2026-11-15-continuation/results/piecewise_v4_time_f32_augmented_pool_certificate_input.json'
    raw=source.read_bytes();spec=json.loads(raw);spec['bits']=96
    spec['local_support'].update(taylor_order=5,tensor_bernstein_degree=10,
                                  max_mark_cells=128,min_mark_width='1/1024')
    checks=self_test();pieces,_=tensor.budgeted.validate_time_pieces(spec)
    boxes=[((F(7,8),F(1)),(F(0),F(1,16)),(F(-1),F(-3,4))),
           ((F(5,8),F(3,4)),(F(0),F(1,16)),(F(0),F(1,4))),
           ((F(3,4),F(7,8)),(F(1,4),F(5,16)),(F(1,2),F(3,4))),
           ((F(15,16),F(1)),(F(0),F(1,32)),(F(-1),F(-7,8)))]
    records=[]
    for bounds in boxes:
        piece=next(p for p in pieces if p['left']<=bounds[0][0] and bounds[0][1]<=p['right'])
        engine=tensor.TensorBernsteinEngine(spec,piece)
        begun=time.monotonic();old=engine.leaf(bounds,0);old_seconds=time.monotonic()-begun
        bands=old.record['mark_support']['bands_theta_over_pi']
        cells=[{'left':F(a),'right':F(b),'sign':s} for a,b,s in bands]
        multipliers=engine.support_multipliers(cells);begun=time.monotonic();branches={}
        for sign,name in ((1,'plus'),(-1,'minus')):
            upper,record=exact_time_branch(engine,bounds,multipliers,sign)
            branches[name]=record
        fresh=max(0,*(int(b['branch_upper']['scaled_integer']) for b in branches.values()))
        chosen=min(old.upper,fresh)
        assert old.point_lower<=chosen
        records.append({'bounds':[[str(x) for x in pair] for pair in bounds],
                        'old_tensor_source_upper':frc.bound_record(old.upper),
                        'exact_time_source_upper':frc.bound_record(fresh),
                        'chosen_source_upper':frc.bound_record(chosen),
                        'old_seconds':old_seconds,'additional_exact_time_seconds':time.monotonic()-begun,
                        'exact_time_branches':branches,'old_complete_leaf':old.record})
        print(json.dumps({k:records[-1][k] for k in ('bounds','old_tensor_source_upper','exact_time_source_upper',
                           'chosen_source_upper','old_seconds','additional_exact_time_seconds')}),flush=True)
    result={'status':'EXACT_TIME_BERNSTEIN_SAME_BOX_CALIBRATION_NOT_GLOBAL',
            'profile_path':str(source.relative_to(root)),'profile_sha256':hashlib.sha256(raw).hexdigest(),
            'options':spec['local_support'],'algebra_checks':checks,'boxes':records,
            'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'tensor_code_sha256':hashlib.sha256(Path(tensor.__file__).read_bytes()).hexdigest(),
            'scope':'Four specified complete boxes only; no global source upper or modified active certificate.'}
    path=root/'research/2026-11-16-continuation/results/challenge_exact_time_bernstein_same_box_calibration.json'
    path.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
