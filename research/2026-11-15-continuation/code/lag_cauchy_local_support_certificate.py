#!/usr/bin/env python3
"""Exact adaptive continuum source bounds from local full-mark supports.

The input is the same explicit Fourier/Bernstein profile as IRC, with
`local_support` options.  Every live parameter box has a rigorous bound;
stopping at a budget preserves a valid global source certificate.  All
arithmetic affecting bounds is outward integer-dyadic arithmetic.  Floating
point is used only for elapsed-time/progress metadata.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import heapq
import itertools
import json
from math import comb, factorial, isqrt
from pathlib import Path
import sys
import time

import lag_full_cauchy_fourier_residual_certificate as frc
import lag_full_cauchy_inverse_residual_certificate as irc


def upper_times(a, b):
    """Product of nonnegative scaled upper bounds."""
    assert a >= 0 and b >= 0
    return frc.ceildiv(a*b, frc.SCALE)


def rat_upper(value, weight):
    weight=frc.rat(weight)
    assert weight >= 0
    return frc.ceildiv(value*weight.numerator, weight.denominator)


def multiindices(order, exact=False):
    for a in range(order+1):
        for b in range(order-a+1):
            for c in range(order-a-b+1):
                if not exact or a+b+c == order:
                    yield a,b,c


def ipower(value, exponent):
    ans=frc.C.exact(1)
    for _ in range(exponent):
        ans=ans*value
    return ans


def mark_cell(coeff,left,right):
    value=coeff[0]
    integral=coeff[0]*(frc.pi()*(right-left))
    for j,coefficient in enumerate(coeff[1:],1):
        value=value+coefficient*irc.cosine_interval(j*left,j*right)
        integral=integral+coefficient*(frc.sinpi(j*right)-frc.sinpi(j*left))/j
    if value.lo >= 0:
        sign=1
        low,high=max(0,integral.lo),max(0,integral.hi)
    elif value.hi <= 0:
        sign=-1
        low,high=max(0,-integral.hi),max(0,-integral.lo)
    else:
        sign=0
        low=integral.abs_lower()
        high=(frc.pi()*(right-left)*frc.I(0,value.abs_upper())).hi
    assert 0 <= low <= high
    return dict(left=left,right=right,sign=sign,low=low,high=high)


def mark_support(coeff,radius,max_cells,min_width,tolerance):
    """A complete exact band partition; unresolved center signs are zero."""
    first=mark_cell(coeff,Fraction(0),Fraction(1))
    leaves={0:first};heap=[];serial=0
    low,high=first['low'],first['high']
    if first['sign']==0:
        heapq.heappush(heap,(-(high-low),0))
    goal=frc.I.exact(tolerance*radius).lo
    while heap and len(leaves)<max_cells and high-low>goal:
        _,index=heapq.heappop(heap)
        cell=leaves[index]
        left,right=cell['left'],cell['right']
        if right-left <= min_width:
            continue
        del leaves[index]
        low-=cell['low'];high-=cell['high']
        middle=(left+right)/2
        for a,b in ((left,middle),(middle,right)):
            child=mark_cell(coeff,a,b);serial+=1;leaves[serial]=child
            low+=child['low'];high+=child['high']
            if child['sign']==0:
                heapq.heappush(heap,(-(child['high']-child['low']),serial))
    cells=sorted(leaves.values(),key=lambda q:q['left'])
    assert cells[0]['left']==0 and cells[-1]['right']==1
    assert all(a['right']==b['left'] for a,b in zip(cells,cells[1:]))
    absolute=frc.I(low,high)/radius
    return cells,absolute


def fejer_norm_bound(levels,nu,nv):
    keys=sorted(set().union(*(set(series) for series in levels)))
    degree_u=max((abs(k) for k,m in keys),default=0)
    degree_v=max((abs(m) for k,m in keys),default=0)
    if nu<1 or nv<1 or nu<=2*degree_u or nv<=2*degree_v:
        raise ValueError('Norm grids must exceed twice each Fourier degree')
    factor=Fraction(nu,nu-2*degree_u)*Fraction(nv,nv-2*degree_v)
    maximum=0
    for iu in range(nu):
        for iv in range(nv):
            phases={key:frc.phase((Fraction(2*key[0]*iu,nu)
                         +Fraction(2*key[1]*iv,nv))%2) for key in keys}
            for series in levels:
                value=sum((z*phases[key] for key,z in series.items()),frc.C.exact()).re
                maximum=max(maximum,value.abs_upper())
    return rat_upper(maximum,factor),dict(nu=nu,nv=nv,
            spatial_degree=degree_u,velocity_degree=degree_v,
            exact_reconstruction_factor=str(factor),grid_maximum=frc.bound_record(maximum))


@dataclass
class Leaf:
    bounds: tuple
    depth: int
    upper: int
    point_lower: int
    scores: tuple
    record: dict


class Engine:
    def __init__(self,spec):
        frc.configure(int(spec.get('bits',128)))
        self.radius=frc.rat(spec['velocity_radius'])
        self.period=frc.rat(spec['position_period'])
        if self.radius<=2 or not 0<self.period<=2:
            raise ValueError('Require R>2 and 0<L_x<=2')
        if spec.get('mode','full_class')!='full_class':
            raise ValueError('The local support certificate treats the full class')
        self.lower,self.upper=map(frc.rat,spec['normalized_bounds'])
        if not 0<self.lower<=self.upper:
            raise ValueError('Invalid fixed ellipticity tuple')
        self.mid=(self.lower+self.upper)/2
        self.half=(self.upper-self.lower)/2
        self.f,self.frange=frc.read_profile(spec['f'])
        self.options=spec.get('local_support',{})
        self.order=int(self.options.get('taylor_order',3))
        if not 0<=self.order<=6:
            raise ValueError('Taylor order must lie between zero and six')
        self.mark_max=int(self.options.get('max_mark_cells',64))
        self.mark_min=frc.rat(self.options.get('min_mark_width','1/256'))
        self.mark_tol=frc.rat(self.options.get('mark_tolerance','1/10000000000'))
        if self.mark_max<1 or not 0<self.mark_min<=1 or self.mark_tol<=0:
            raise ValueError('Invalid mark support budget')
        self.keys=sorted(set().union(*(set(series) for series in self.f)))
        self.max_m=max((abs(m) for k,m in self.keys),default=0)
        self.td=[self.f]
        for _ in range(self.order+2):
            self.td.append(frc.time_derivative(self.td[-1]))
        self.indices=list(multiindices(self.order))
        self.remainder_indices=list(multiindices(self.order+1,exact=True))
        self.freq_u={key:frc.C(frc.I.exact(0),frc.pi()*(2*key[0])) for key in self.keys}
        self.freq_v={key:frc.C(frc.I.exact(0),frc.pi()*Fraction(key[1],1)/self.radius)
                     for key in self.keys}
        self.freq_x={key:self.freq_u[key]*frc.I.exact(1/self.period) for key in self.keys}
        self.abs_m={m:frc.pi()*Fraction(m,1)/self.radius for m in range(self.max_m+1)}
        self.factors={}
        for b in range(self.order+2):
            for c in range(self.order+2-b):
                self.factors[b,c]={key:ipower(self.freq_u[key],b)*ipower(self.freq_v[key],c)
                                   for key in self.keys}
        self.norm_cache={}
        self.remainders={alpha:self.derivative_bound(alpha) for alpha in self.remainder_indices}

    def weighted_norm(self,a,b,c,kind):
        cache_key=(a,b,c,kind)
        if cache_key in self.norm_cache:
            return self.norm_cache[cache_key]
        maximum=0
        for series in self.td[a]:
            total=0
            for key,z in series.items():
                value=(z*self.factors[b,c][key]).norm_upper()
                if kind=='absolute':
                    value=upper_times(value,self.abs_m[abs(key[1])].hi)
                elif kind=='x':
                    value=upper_times(value,self.freq_x[key].norm_upper())
                total+=value
            maximum=max(maximum,total)
        self.norm_cache[cache_key]=maximum
        return maximum

    def derivative_bound(self,alpha):
        a,b,c=alpha
        result=self.weighted_norm(a+1,b,c,'plain')
        result+=rat_upper(self.weighted_norm(a,b,c,'absolute'),self.upper)
        result+=self.weighted_norm(a,b,c,'x')
        if c:
            result+=c*self.weighted_norm(a,b,c-1,'x')
        return result

    def time_values(self,t,u,v):
        phases={key:frc.phase((2*key[0]*u+Fraction(key[1],1)*v/self.radius)%2)
                for key in self.keys}
        values=[]
        for levels in self.td[:self.order+2]:
            n=len(levels)-1
            out={key:frc.C.exact() for key in self.keys}
            for j,series in enumerate(levels):
                weight=Fraction(comb(n,j))*t**j*(1-t)**(n-j)
                for key,z in series.items():
                    out[key]=out[key]+z*weight
            values.append({key:z*phases[key] for key,z in out.items()})
        return values

    def center_mark_polynomial(self,values):
        coeff=[frc.I.exact(0) for _ in range(max(1,self.max_m))]
        for (k,m),z in values[0].items():
            n=abs(m)
            if n:
                coeff[0]=coeff[0]+z.re*n
                for j in range(1,n):
                    coeff[j]=coeff[j]+z.re*(2*(n-j))
        return coeff

    def support_multipliers(self,cells):
        multipliers={0:frc.I.exact(0)}
        for m in range(1,self.max_m+1):
            value=frc.I.exact(0)
            for cell in cells:
                if cell['sign']:
                    symbol=frc.band_symbol(m,self.radius*cell['left'],
                                           self.radius*cell['right'],self.radius)
                    value=value-symbol*cell['sign']
            multipliers[m]=value
        return multipliers

    def center_derivatives(self,values,v,multipliers):
        plus={};minus={};b_zero=None
        for alpha in self.indices:
            a,b,c=alpha
            bvalue=frc.C.exact();ell=frc.C.exact()
            for key in self.keys:
                value=values[a][key]
                factor=self.factors[b,c][key]
                base=values[a+1][key]+value*self.abs_m[abs(key[1])]*self.mid
                base=base+value*self.freq_x[key]*v
                bvalue=bvalue+base*factor
                if c:
                    bvalue=bvalue+value*self.freq_x[key]*self.factors[b,c-1][key]*c
                ell=ell+value*multipliers[abs(key[1])]*factor
            plus[alpha]=(bvalue-ell*self.half).re
            minus[alpha]=(-bvalue-ell*self.half).re
            if alpha==(0,0,0):
                b_zero=bvalue.re
        return plus,minus,b_zero

    def bound_branch(self,derivatives,radii):
        polynomial=frc.I.exact(0)
        scores=[0,0,0]
        for alpha,coefficient in derivatives.items():
            order=sum(alpha)
            weight=Fraction(1)
            for degree,radius in zip(alpha,radii):
                weight*=radius**degree/factorial(degree)
            if order==0:
                term=coefficient
            else:
                magnitude=frc.I.exact(weight).hi
                monomial=frc.I(0,magnitude) if all(j%2==0 for j in alpha) else frc.I(-magnitude,magnitude)
                term=coefficient*monomial
                contribution=term.abs_upper()
                for axis in range(3):
                    scores[axis]+=rat_upper(contribution,Fraction(alpha[axis],order))
            polynomial=polynomial+term
        remainder=0
        for alpha,bound in self.remainders.items():
            weight=Fraction(1)
            for degree,radius in zip(alpha,radii):
                weight*=radius**degree/factorial(degree)
            contribution=rat_upper(bound,weight)
            remainder+=contribution
            for axis in range(3):
                scores[axis]+=rat_upper(contribution,Fraction(alpha[axis],self.order+1))
        return polynomial.hi+remainder,polynomial,remainder,tuple(scores)

    def leaf(self,bounds,depth):
        center=tuple((a+b)/2 for a,b in bounds)
        radii=tuple((b-a)/2 for a,b in bounds)
        values=self.time_values(*center)
        coeff=self.center_mark_polynomial(values)
        cells,absolute=mark_support(coeff,self.radius,self.mark_max,self.mark_min,self.mark_tol)
        multipliers=self.support_multipliers(cells)
        plus,minus,bvalue=self.center_derivatives(values,center[2],multipliers)
        p,p_poly,p_rem,p_scores=self.bound_branch(plus,radii)
        m,m_poly,m_rem,m_scores=self.bound_branch(minus,radii)
        upper=max(0,p,m)
        radius=absolute*self.half
        point_lower=max(0,bvalue.abs_lower()-radius.hi)
        point_upper=max(0,bvalue.abs_upper()-radius.lo)
        assert point_lower<=upper, (point_lower,upper)
        scores=tuple(max(a,b) for a,b in zip(p_scores,m_scores))
        record={
            'box_t_u_v':[[str(a),str(b)] for a,b in bounds],
            'center_t_u_v':[str(x) for x in center],'depth':depth,
            'bound_reason':f'full-mark support and centered total-order-{self.order} Taylor with uniform derivative remainder',
            'source_upper':frc.bound_record(upper),
            'source_lower_at_center':frc.bound_record(point_lower,False),
            'source_upper_at_center':frc.bound_record(point_upper),
            'B_center_interval_scaled':[str(bvalue.lo),str(bvalue.hi)],
            'branches':{
                'plus_B_minus_d_ell':{'center_interval_scaled':[str(plus[0,0,0].lo),str(plus[0,0,0].hi)],
                    'taylor_polynomial_upper':frc.bound_record(p_poly.hi),
                    'absolute_remainder_upper':frc.bound_record(p_rem),'branch_upper':frc.bound_record(p)},
                'minus_B_minus_d_ell':{'center_interval_scaled':[str(minus[0,0,0].lo),str(minus[0,0,0].hi)],
                    'taylor_polynomial_upper':frc.bound_record(m_poly.hi),
                    'absolute_remainder_upper':frc.bound_record(m_rem),'branch_upper':frc.bound_record(m)}},
            'mark_support':{'bands_theta_over_pi':[[str(q['left']),str(q['right']),q['sign']] for q in cells],
                'unresolved_sign_cells':sum(q['sign']==0 for q in cells),
                'absolute_integral_center_interval_scaled':[str(absolute.lo),str(absolute.hi)],
                'center_integral_width':frc.bound_record(absolute.hi-absolute.lo),
                'requested_center_mark_tolerance_met':absolute.hi-absolute.lo<=frc.I.exact(self.mark_tol).lo}}
        return Leaf(bounds,depth,upper,point_lower,scores,record)


def certificate(spec,progress=False):
    started=time.monotonic()
    engine=Engine(spec)
    options=engine.options
    max_leaves=int(options.get('max_leaves',2048))
    max_depth=int(options.get('max_depth',30))
    source_gap=frc.rat(options.get('source_gap','1/20'))
    target=options.get('target_source_upper')
    target_scaled=None if target is None else frc.I.exact(frc.rat(target)).lo
    if max_leaves<1 or max_depth<0 or source_gap<=0 or (target_scaled is not None and target_scaled<0):
        raise ValueError('Invalid adaptive box budget or stopping target')
    gap_scaled=frc.I.exact(source_gap).lo
    grid=options.get('initial_grid',{'nt':1,'nu':2,'nv':2})
    sizes=[int(grid[key]) for key in ('nt','nu','nv')]
    if min(sizes)<1 or sizes[0]*sizes[1]*sizes[2]>max_leaves:
        raise ValueError('Initial full box partition must fit the leaf budget')
    intervals=[[(Fraction(j,n),Fraction(j+1,n)) for j in range(n)] for n in sizes[:2]]
    intervals.append([(Fraction(-1)+Fraction(2*j,sizes[2]),
                       Fraction(-1)+Fraction(2*j+2,sizes[2])) for j in range(sizes[2])])
    active={};heap=[];serial=0;lower=0;lower_witness=None;evaluations=0
    for bounds in itertools.product(*intervals):
        leaf=engine.leaf(tuple(bounds),0);active[serial]=leaf
        heapq.heappush(heap,(-leaf.upper,serial));serial+=1;evaluations+=1
        if lower_witness is None or leaf.point_lower>lower:
            lower=leaf.point_lower;lower_witness=leaf.record
    reason=''
    while True:
        upper,index=heap[0];upper=-upper
        goal=target_scaled if target_scaled is not None else lower+gap_scaled
        if upper<=goal:
            reason='requested_source_upper_met' if target_scaled is not None else 'requested_source_gap_met'
            break
        if len(active)>=max_leaves:
            reason='max_leaves_reached_with_valid_complete_cover';break
        leaf=active[index]
        if leaf.depth>=max_depth:
            reason='max_depth_on_maximum_leaf_with_valid_complete_cover';break
        heapq.heappop(heap);del active[index]
        axis=max(range(3),key=lambda a:(leaf.scores[a],leaf.bounds[a][1]-leaf.bounds[a][0]))
        a,b=leaf.bounds[axis];middle=(a+b)/2
        for left,right in ((a,middle),(middle,b)):
            bounds=list(leaf.bounds);bounds[axis]=(left,right)
            child=engine.leaf(tuple(bounds),leaf.depth+1)
            active[serial]=child;heapq.heappush(heap,(-child.upper,serial));serial+=1;evaluations+=1
            if child.point_lower>lower:
                lower=child.point_lower;lower_witness=child.record
        if progress and evaluations%32==0:
            print(json.dumps({'leaves':len(active),'source_upper':frc.decimal_of(Fraction(-heap[0][0],frc.SCALE)),
                'source_lower':frc.decimal_of(Fraction(lower,frc.SCALE),False),
                'elapsed_seconds':time.monotonic()-started}),file=sys.stderr,flush=True)
    leaves=sorted(active.values(),key=lambda q:q.bounds)
    upper=max(q.upper for q in leaves)
    volume=sum(((q.bounds[0][1]-q.bounds[0][0])*(q.bounds[1][1]-q.bounds[1][0])
                    *(q.bounds[2][1]-q.bounds[2][0]) for q in leaves),Fraction(0))
    assert volume==2 and lower<=upper
    initial_norm=frc.I.exact(max(abs(engine.frange[0]),abs(engine.frange[1]))).hi
    norm_meta=None
    if 'norm_grid' in options:
        ng=options['norm_grid']
        grid_norm,norm_meta=fejer_norm_bound(engine.f,int(ng['nu']),int(ng['nv']))
        fnorm=min(initial_norm,grid_norm)
        norm_meta['reconstruction_sup_upper']=frc.bound_record(grid_norm)
    else:
        fnorm=initial_norm
    p0,p1=spec['points']
    for t,x,v in (p0,p1):
        if not (Fraction(1,2)<frc.rat(t)<1 and abs(frc.rat(x))<Fraction(1,2)
                and abs(frc.rat(v))<Fraction(1,2)):
            raise ValueError('Oscillation points must lie in the target interior')
    value0=frc.value_at(engine.f,*p0,engine.period,engine.radius).re
    value1=frc.value_at(engine.f,*p1,engine.period,engine.radius).re
    osc=(value1-value0).abs_lower()
    distance2=sum((frc.rat(a)-frc.rat(b))**2 for a,b in zip(p0,p1))
    if distance2==0:
        raise ValueError('Distinct oscillation points required')
    square=frc.ceildiv(distance2.numerator*frc.SCALE**2,distance2.denominator)
    distance=isqrt(square);distance+=int(distance*distance<square)
    normalized=Fraction(osc,fnorm+upper) if fnorm+upper else Fraction(0)
    goal=target_scaled if target_scaled is not None else lower+gap_scaled
    result={
        'status':'EXPLICIT_CLASSICAL_FULL_CLASS_SOURCE_UPPER_CERTIFIED',
        'scope':'One explicit profile and one complete continuum source bound; no target proof or countersequence',
        'arithmetic':'outward integer dyadic intervals; decimal fields and elapsed time are display metadata',
        'dimension':1,'sigma':1,'bits':frc.BITS,
        'normalized_ellipticity':[str(engine.lower),str(engine.upper)],
        'physical_ellipticity':[f'({engine.lower})/pi',f'({engine.upper})/pi'],
        'optimal_kernel_definition':'q=c+d*clip((Tf-cL0f)/(dA),-1,1)*sign(centered_increment_f); zero clipping when dA=0',
        'parameter_domain':{'t':['0','1'],'u_equals_x_over_period':['0','1'],'v':['-1','1']},
        'solution_sup_upper':frc.bound_record(fnorm),'solution_l1_control_upper':frc.bound_record(initial_norm),
        'optimal_source_sup_lower_from_centers':frc.bound_record(lower,False),
        'source_lower_witness':lower_witness,
        'optimal_source_sup_upper_on_Q':frc.bound_record(upper),
        'source_gap_upper':frc.bound_record(upper-lower),
        'oscillation_lower':frc.bound_record(osc,False),'distance_upper':frc.bound_record(distance),
        'normalized_oscillation_lower_exact':str(normalized),
        'normalized_oscillation_lower_decimal':frc.decimal_of(normalized,False),
        'adaptive':{'stop_reason':reason,'requested_target_met':upper<=goal,
            'target_source_upper':None if target is None else str(frc.rat(target)),
            'source_gap_requested':str(source_gap),'leaf_count':len(leaves),'box_evaluations':evaluations,
            'max_leaves':max_leaves,'max_depth':max_depth,'maximum_used_depth':max(q.depth for q in leaves),
            'leaves_above_current_target':sum(q.upper>goal for q in leaves),
            'exact_partition_volume':str(volume),'taylor_order':engine.order,
            'mark_sign_unresolved_cells_in_leaves':sum(q.record['mark_support']['unresolved_sign_cells'] for q in leaves),
            'elapsed_seconds':time.monotonic()-started},
        'norm_grid':norm_meta,'leaves':[q.record for q in leaves]}
    return result


def self_test():
    base={'bits':96,'velocity_radius':'4','position_period':'1','normalized_bounds':['1','3'],
          'mode':'full_class','points':[['3/4','0','0'],['3/4','1/8','0']]}
    zero=dict(base,f={'kind':'fourier','levels':[[]]},local_support={'max_leaves':4})
    z=certificate(zero)
    assert int(z['optimal_source_sup_upper_on_Q']['scaled_integer'])==0
    # f=t sin(2pi x): exact source sin(2pi x)+2pi t v cos(2pi x).
    transport=dict(base,f={'kind':'fourier','levels':[[],[[1,0,'0','-1/2'],[-1,0,'0','1/2']]]},
        local_support={'taylor_order':3,'max_leaves':512,'target_source_upper':'7',
             'initial_grid':{'nt':1,'nu':4,'nv':2},'norm_grid':{'nu':16,'nv':1}})
    t=certificate(transport)
    exact_squared=frc.I.exact(1)+(frc.pi()*2)**2
    lo=isqrt(exact_squared.lo*frc.SCALE)
    hi=isqrt(exact_squared.hi*frc.SCALE)+1
    assert int(t['optimal_source_sup_lower_from_centers']['scaled_integer'])<=hi
    assert int(t['optimal_source_sup_upper_on_Q']['scaled_integer'])>=lo
    assert t['adaptive']['requested_target_met']
    # A fixed positive velocity mode has one positive P sign at v=0;
    # its support multiplier must be the complete |D| multiplier.
    spec=dict(base,f={'kind':'fourier','levels':[[[0,1,'1/2','0'],[0,-1,'1/2','0']]]})
    engine=Engine(spec)
    coeff=engine.center_mark_polynomial(engine.time_values(Fraction(1,2),Fraction(1,2),Fraction(0)))
    cells,a=mark_support(coeff,Fraction(4),64,Fraction(1,256),Fraction(1,10**10))
    multipliers=engine.support_multipliers(cells)
    exact=frc.pi()/4
    assert multipliers[1].lo<=exact.hi and exact.lo<=multipliers[1].hi
    assert a.lo<=exact.hi and exact.lo<=a.hi
    return {'status':'PASSED','checks':['zero profile and complete partition',
        'nonzero physical transport against exact sqrt(1+4pi^2)',
        'full all-tail mark support multiplier and center integral',
        'exact rational Fejer reconstruction norm path'],
        'transport_source_lower':t['optimal_source_sup_lower_from_centers'],
        'transport_source_upper':t['optimal_source_sup_upper_on_Q'],
        'transport_adaptive':t['adaptive']}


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
        if args.input is None:parser.error('An explicit profile input is required')
        raw=args.input.read_bytes()
        result=certificate(json.loads(raw,parse_float=str),progress=args.progress)
        result['input_sha256']=hashlib.sha256(raw).hexdigest()
    result['certifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['frc_backend_sha256']=hashlib.sha256(Path(frc.__file__).read_bytes()).hexdigest()
    result['irc_backend_sha256']=hashlib.sha256(Path(irc.__file__).read_bytes()).hexdigest()
    encoded=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(encoded)
    else:print(encoded,end='')


if __name__=='__main__':main()
