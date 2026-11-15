#!/usr/bin/env python3
"""Certify a C1 piecewise-Bernstein classical profile on the FULL time interval.

This is a separate wrapper around the frozen audited local-support engine.
It verifies exact rational value and first physical-time derivative matching
at every knot.  Each local Bernstein derivative of order a is scaled by
the physical interval length to power -a.  A single adaptive heap covers
all time pieces; no interval or knot is omitted at a budget stop.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
import hashlib
import heapq
import itertools
import json
from math import isqrt
from pathlib import Path
import sys
import time

import lag_full_cauchy_fourier_residual_certificate as frc
import lag_full_cauchy_inverse_residual_certificate as irc
import lag_cauchy_local_support_certificate as local


def exact_series(raw):
    out={}
    for k,m,re,im in raw:
        key=(int(k),int(m))
        if key in out:raise ValueError('Duplicate exact Fourier index')
        out[key]=(frc.rat(re),frc.rat(im))
    for (k,m),(re,im) in out.items():
        if out.get((-k,-m),(Fraction(0),Fraction(0)))!=(re,-im):
            raise ValueError('Every exact time control must be real')
    return {key:z for key,z in out.items() if z!=(0,0)}


def exact_difference(a,b,factor):
    answer={}
    for key in set(a)|set(b):
        x=a.get(key,(Fraction(0),Fraction(0)))
        y=b.get(key,(Fraction(0),Fraction(0)))
        z=((x[0]-y[0])*factor,(x[1]-y[1])*factor)
        if z!=(0,0):answer[key]=z
    return answer


def validate_time_pieces(spec):
    if 'f' in spec:
        raise ValueError('Use time_pieces instead of an ambiguous top-level f')
    raw=spec.get('time_pieces')
    if not isinstance(raw,list) or not raw:
        raise ValueError('A nonempty complete time_pieces list is required')
    pieces=[];knots=[]
    for index,piece in enumerate(raw):
        left,right=frc.rat(piece['left']),frc.rat(piece['right'])
        if not 0<=left<right<=1:
            raise ValueError('Time pieces must be positive ordered subintervals of [0,1]')
        profile=piece['f']
        if profile.get('kind','fourier')!='fourier':
            raise ValueError('Exact knot checks require explicit rational Fourier controls')
        levels=[exact_series(series) for series in profile['levels']]
        if not levels:raise ValueError('A time piece needs Bernstein controls')
        degree=len(levels)-1;length=right-left
        slope_left=exact_difference(levels[1],levels[0],Fraction(degree)/length) if degree else {}
        slope_right=exact_difference(levels[-1],levels[-2],Fraction(degree)/length) if degree else {}
        current=dict(index=index,left=left,right=right,length=length,
                     degree=degree,profile=profile,levels=levels,
                     slope_left=slope_left,slope_right=slope_right)
        if pieces:
            previous=pieces[-1]
            if previous['right']!=left:
                raise ValueError('Time pieces must have exact adjacency: no gap or overlap')
            if previous['levels'][-1]!=levels[0]:
                raise ValueError('Exact Fourier endpoint values do not match at a time knot')
            if previous['slope_right']!=slope_left:
                raise ValueError('First PHYSICAL time derivatives do not match at a knot')
            knots.append({'physical_time':str(left),'values_match_exactly':True,
                          'first_physical_time_derivatives_match_exactly':True})
        pieces.append(current)
    if pieces[0]['left']!=0 or pieces[-1]['right']!=1:
        raise ValueError('The time pieces must cover all of [0,1]')
    return pieces,knots


class PhysicalTimeEngine(local.Engine):
    def __init__(self,spec,piece):
        self.left=piece['left'];self.right=piece['right']
        self.length=piece['length'];self.piece_index=piece['index']
        local_spec={key:value for key,value in spec.items() if key!='time_pieces'}
        local_spec['f']=piece['profile']
        super().__init__(local_spec)
        # td[a] originally represents d_s^a f.  The SAME local Bernstein
        # polynomial with all coefficients divided by h^a represents d_t^a f.
        for a in range(1,len(self.td)):
            factor=frc.I.exact(1/(self.length**a))
            self.td[a]=[{key:z*factor for key,z in series.items()} for series in self.td[a]]
        self.norm_cache={}
        self.remainders={alpha:self.derivative_bound(alpha) for alpha in self.remainder_indices}

    def time_values(self,t,u,v):
        s=(t-self.left)/self.length
        if not 0<=s<=1:
            raise ValueError('A physical-time box escaped its own piece')
        return super().time_values(s,u,v)

    def leaf(self,bounds,depth):
        if not self.left<=bounds[0][0]<bounds[0][1]<=self.right:
            raise ValueError('A parameter leaf crosses a physical-time knot')
        leaf=super().leaf(bounds,depth)
        center=(bounds[0][0]+bounds[0][1])/2
        leaf.record['time_piece_index']=self.piece_index
        leaf.record['time_coordinate']='physical t, not the local Bernstein parameter'
        leaf.record['physical_time_interval']=[str(self.left),str(self.right)]
        leaf.record['local_bernstein_time_at_center']=str((center-self.left)/self.length)
        leaf.record['first_physical_time_derivative_factor']=str(1/self.length)
        return leaf


@dataclass
class OwnedLeaf:
    piece_index: int
    leaf: local.Leaf


def value_at_physical(engines,point):
    t,x,v=map(frc.rat,point)
    for engine in engines:
        if engine.left<=t<=engine.right:
            return frc.value_at(engine.f,(t-engine.left)/engine.length,x,v,
                                engine.period,engine.radius).re,engine.piece_index
    raise ValueError('A requested point is outside the complete physical time cover')


def certificate(spec,progress=False):
    started=time.monotonic()
    pieces,knot_checks=validate_time_pieces(spec)
    engines=[PhysicalTimeEngine(spec,piece) for piece in pieces]
    options=spec.get('local_support',{})
    max_leaves=int(options.get('max_leaves',4096))
    max_depth=int(options.get('max_depth',30))
    source_gap=frc.rat(options.get('source_gap','1/20'))
    target=options.get('target_source_upper')
    target_scaled=None if target is None else frc.I.exact(frc.rat(target)).lo
    if max_leaves<1 or max_depth<0 or source_gap<=0 or (target_scaled is not None and target_scaled<0):
        raise ValueError('Invalid global adaptive budget or stopping target')
    gap_scaled=frc.I.exact(source_gap).lo
    grid=options.get('initial_grid',{'nt':1,'nu':2,'nv':2})
    sizes=[int(grid[key]) for key in ('nt','nu','nv')]
    if min(sizes)<1 or len(pieces)*sizes[0]*sizes[1]*sizes[2]>max_leaves:
        raise ValueError('Every initial time piece must fit the global leaf budget')
    u_intervals=[(Fraction(j,sizes[1]),Fraction(j+1,sizes[1])) for j in range(sizes[1])]
    v_intervals=[(Fraction(-1)+Fraction(2*j,sizes[2]),
                   Fraction(-1)+Fraction(2*j+2,sizes[2])) for j in range(sizes[2])]
    active={};heap=[];serial=0;evaluations=0;lower=0;lower_witness=None
    for engine in engines:
        times=[(engine.left+engine.length*Fraction(j,sizes[0]),
                engine.left+engine.length*Fraction(j+1,sizes[0])) for j in range(sizes[0])]
        for bounds in itertools.product(times,u_intervals,v_intervals):
            leaf=engine.leaf(tuple(bounds),0)
            active[serial]=OwnedLeaf(engine.piece_index,leaf)
            heapq.heappush(heap,(-leaf.upper,serial));serial+=1;evaluations+=1
            if lower_witness is None or leaf.point_lower>lower:
                lower=leaf.point_lower;lower_witness=leaf.record
    while True:
        upper,index=heap[0];upper=-upper
        goal=target_scaled if target_scaled is not None else lower+gap_scaled
        if upper<=goal:
            reason='requested_source_upper_met' if target_scaled is not None else 'requested_source_gap_met'
            break
        if len(active)>=max_leaves:
            reason='max_leaves_reached_with_valid_complete_time_cover';break
        owner=active[index];leaf=owner.leaf
        if leaf.depth>=max_depth:
            reason='max_depth_on_maximum_leaf_with_valid_complete_time_cover';break
        heapq.heappop(heap);del active[index]
        axis=max(range(3),key=lambda a:(leaf.scores[a],leaf.bounds[a][1]-leaf.bounds[a][0]))
        a,b=leaf.bounds[axis];middle=(a+b)/2
        engine=engines[owner.piece_index]
        for left,right in ((a,middle),(middle,b)):
            bounds=list(leaf.bounds);bounds[axis]=(left,right)
            child=engine.leaf(tuple(bounds),leaf.depth+1)
            active[serial]=OwnedLeaf(owner.piece_index,child)
            heapq.heappush(heap,(-child.upper,serial));serial+=1;evaluations+=1
            if child.point_lower>lower:
                lower=child.point_lower;lower_witness=child.record
        if progress and evaluations%32==0:
            print(json.dumps({'leaves':len(active),'source_upper':frc.decimal_of(Fraction(-heap[0][0],frc.SCALE)),
                'source_lower':frc.decimal_of(Fraction(lower,frc.SCALE),False),
                'elapsed_seconds':time.monotonic()-started}),file=sys.stderr,flush=True)
    leaves=sorted(active.values(),key=lambda owner:(owner.piece_index,owner.leaf.bounds))
    upper=max(owner.leaf.upper for owner in leaves)
    volumes=[Fraction(0) for _ in pieces]
    for owner in leaves:
        bounds=owner.leaf.bounds
        volumes[owner.piece_index]+=(bounds[0][1]-bounds[0][0])*(bounds[1][1]-bounds[1][0])*(bounds[2][1]-bounds[2][0])
    assert all(volume==2*piece['length'] for volume,piece in zip(volumes,pieces))
    assert sum(volumes,Fraction(0))==2 and lower<=upper
    initial_norm=max(frc.I.exact(max(abs(engine.frange[0]),abs(engine.frange[1]))).hi for engine in engines)
    norm_meta=None
    if 'norm_grid' in options:
        ng=options['norm_grid'];all_controls=[series for engine in engines for series in engine.f]
        grid_norm,norm_meta=local.fejer_norm_bound(all_controls,int(ng['nu']),int(ng['nv']))
        fnorm=min(initial_norm,grid_norm)
        norm_meta['reconstruction_sup_upper']=frc.bound_record(grid_norm)
        norm_meta['time_control_polynomials_checked']=len(all_controls)
    else:fnorm=initial_norm
    p0,p1=spec['points']
    for t,x,v in (p0,p1):
        if not (Fraction(1,2)<frc.rat(t)<1 and abs(frc.rat(x))<Fraction(1,2)
                and abs(frc.rat(v))<Fraction(1,2)):
            raise ValueError('Both physical oscillation points must lie in the target interior')
    value0,piece0=value_at_physical(engines,p0)
    value1,piece1=value_at_physical(engines,p1)
    osc=(value1-value0).abs_lower()
    distance2=sum((frc.rat(a)-frc.rat(b))**2 for a,b in zip(p0,p1))
    if distance2==0:raise ValueError('Distinct oscillation points are required')
    square=frc.ceildiv(distance2.numerator*frc.SCALE**2,distance2.denominator)
    distance=isqrt(square);distance+=int(distance*distance<square)
    normalized=Fraction(osc,fnorm+upper) if fnorm+upper else Fraction(0)
    goal=target_scaled if target_scaled is not None else lower+gap_scaled
    engine0=engines[0]
    return {
        'status':'C1_PIECEWISE_CLASSICAL_FULL_CLASS_SOURCE_UPPER_CERTIFIED',
        'scope':'One explicit C1 physical-time profile, complete time cover, no target proof or countersequence',
        'arithmetic':'outward integer dyadic intervals after exact rational knot checks',
        'dimension':1,'sigma':1,'bits':frc.BITS,
        'normalized_ellipticity':[str(engine0.lower),str(engine0.upper)],
        'physical_ellipticity':[f'({engine0.lower})/pi',f'({engine0.upper})/pi'],
        'optimal_kernel_definition':'q=c+d*clip((Tf-cL0f)/(dA),-1,1)*sign(centered_increment_f); zero clipping when dA=0',
        'parameter_domain':{'physical_t':['0','1'],'u_equals_x_over_period':['0','1'],'v':['-1','1']},
        'time_piece_count':len(pieces),'exact_knot_checks':knot_checks,
        'time_pieces':[{'index':piece['index'],'left':str(piece['left']),'right':str(piece['right']),
            'local_bernstein_degree':piece['degree'],'first_physical_derivative_factor':str(1/piece['length']),
            'exact_leaf_volume':str(volume)} for piece,volume in zip(pieces,volumes)],
        'solution_sup_upper':frc.bound_record(fnorm),'solution_l1_control_upper':frc.bound_record(initial_norm),
        'optimal_source_sup_lower_from_centers':frc.bound_record(lower,False),'source_lower_witness':lower_witness,
        'optimal_source_sup_upper_on_Q':frc.bound_record(upper),'source_gap_upper':frc.bound_record(upper-lower),
        'oscillation_lower':frc.bound_record(osc,False),'distance_upper':frc.bound_record(distance),
        'oscillation_point_piece_indices':[piece0,piece1],
        'normalized_oscillation_lower_exact':str(normalized),
        'normalized_oscillation_lower_decimal':frc.decimal_of(normalized,False),
        'adaptive':{'stop_reason':reason,'requested_target_met':upper<=goal,
            'target_source_upper':None if target is None else str(frc.rat(target)),
            'source_gap_requested':str(source_gap),'leaf_count':len(leaves),'box_evaluations':evaluations,
            'max_leaves':max_leaves,'max_depth':max_depth,'maximum_used_depth':max(owner.leaf.depth for owner in leaves),
            'leaves_above_current_target':sum(owner.leaf.upper>goal for owner in leaves),
            'exact_total_partition_volume':'2','taylor_order':engine0.order,
            'mark_sign_unresolved_cells_in_leaves':sum(owner.leaf.record['mark_support']['unresolved_sign_cells'] for owner in leaves),
            'elapsed_seconds':time.monotonic()-started},
        'norm_grid':norm_meta,'leaves':[owner.leaf.record for owner in leaves]}


def calibration_spec():
    # SAME global f=t sin(2pi x)+cos(pi v/4), split into unequal physical
    # time intervals and represented by local cubic Bernstein controls.
    pieces=[]
    for left,right in [(Fraction(0),Fraction(1,4)),(Fraction(1,4),Fraction(1))]:
        levels=[]
        for j in range(4):
            amplitude=left+(right-left)*Fraction(j,3)
            levels.append([[0,1,'1/2','0'],[0,-1,'1/2','0'],
                           [1,0,'0',str(-amplitude/2)],[-1,0,'0',str(amplitude/2)]])
        pieces.append({'left':str(left),'right':str(right),
                       'f':{'kind':'fourier','levels':levels}})
    return {'bits':96,'velocity_radius':'4','position_period':'1','normalized_bounds':['1','3'],
       'mode':'full_class','time_pieces':pieces,'points':[['3/4','0','0'],['3/4','1/8','0']],
       'local_support':{'taylor_order':3,'max_leaves':1024,'target_source_upper':'15/2',
                       'initial_grid':{'nt':1,'nu':4,'nv':2},'norm_grid':{'nu':24,'nv':16}}}


def self_test():
    spec=calibration_spec()
    pieces,knots=validate_time_pieces(spec)
    assert len(knots)==1 and pieces[0]['length']==Fraction(1,4)
    engine=PhysicalTimeEngine(spec,pieces[0])
    values=engine.time_values(Fraction(1,8),Fraction(1,4),Fraction(0))
    time_derivative=sum(values[1].values(),frc.C.exact()).re
    assert time_derivative.lo<=frc.SCALE<=time_derivative.hi
    result=certificate(spec)
    assert result['adaptive']['requested_target_met']
    assert result['solution_sup_upper']['decimal']=='2'
    # Both mathematical input failures must be rejected before certification.
    bad=json.loads(json.dumps(spec))
    bad['time_pieces'][1]['f']['levels'][0][0][2]='3/5'
    bad['time_pieces'][1]['f']['levels'][0][1][2]='3/5'
    try:validate_time_pieces(bad)
    except ValueError:pass
    else:raise AssertionError('A value jump at a knot was accepted')
    bad=json.loads(json.dumps(spec))
    bad['time_pieces'][1]['f']['levels'][1][2][3]='-3/5'
    bad['time_pieces'][1]['f']['levels'][1][3][3]='3/5'
    try:validate_time_pieces(bad)
    except ValueError:pass
    else:raise AssertionError('A physical derivative jump at a knot was accepted')
    bad=json.loads(json.dumps(spec));bad['time_pieces'][1]['left']='1/3'
    try:validate_time_pieces(bad)
    except ValueError:pass
    else:raise AssertionError('A gap in the full time cover was accepted')
    # A one-piece wrapper must reproduce the exact same audited local bound.
    single={'bits':96,'velocity_radius':'4','position_period':'1','normalized_bounds':['1','3'],
       'mode':'full_class','f':spec['time_pieces'][1]['f'],'points':spec['points'],
       'local_support':{'taylor_order':2,'max_leaves':16,'initial_grid':{'nt':1,'nu':2,'nv':2}}}
    original=local.certificate(single)
    wrapped={key:value for key,value in single.items() if key!='f'}
    wrapped['time_pieces']=[{'left':'0','right':'1','f':single['f']}]
    repeated=certificate(wrapped)
    for key in ('solution_sup_upper','optimal_source_sup_upper_on_Q','oscillation_lower','distance_upper'):
        assert original[key]==repeated[key],key
    return {'status':'PASSED','checks':['exact value and physical derivative matching at unequal time knots',
        'physical 1/h time derivative checked independently at h=1/4',
        'complete physical-time source cover for mixed transport/velocity profile',
        'value jump, derivative jump, and missing time interval rejected',
        'single-piece bounds identical to frozen audited local engine'],
        'calibration_source_upper':result['optimal_source_sup_upper_on_Q'],
        'calibration_solution_upper':result['solution_sup_upper'],
        'calibration_oscillation_lower':result['oscillation_lower'],
        'calibration_adaptive':result['adaptive']}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',nargs='?',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--write-calibration-input',type=Path)
    parser.add_argument('--progress',action='store_true')
    args=parser.parse_args()
    if args.write_calibration_input:
        args.write_calibration_input.write_text(json.dumps(calibration_spec(),indent=2)+'\n')
        return
    if args.self_test:result=self_test()
    else:
        if args.input is None:parser.error('An exact C1 piecewise profile input is required')
        raw=args.input.read_bytes()
        result=certificate(json.loads(raw,parse_float=str),progress=args.progress)
        result['input_sha256']=hashlib.sha256(raw).hexdigest()
    result['certifier_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result['local_support_backend_sha256']=hashlib.sha256(Path(local.__file__).read_bytes()).hexdigest()
    result['frc_backend_sha256']=hashlib.sha256(Path(frc.__file__).read_bytes()).hexdigest()
    result['irc_backend_sha256']=hashlib.sha256(Path(irc.__file__).read_bytes()).hexdigest()
    encoded=json.dumps(result,indent=2)+'\n'
    if args.output:args.output.write_text(encoded)
    else:print(encoded,end='')


if __name__=='__main__':main()
