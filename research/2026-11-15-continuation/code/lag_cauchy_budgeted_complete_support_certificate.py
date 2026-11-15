#!/usr/bin/env python3
"""Complete exact STR certificates with safe wall-clock and signal stopping.

The certificate loop is the frozen PCT function with only scheduling gates
added BETWEEN complete partitions.  A split always finishes both children
before any stop is honored.  Initial coverage is always finished first.
The exact arithmetic, leaf bounds, norm and oscillation formulas are unchanged.
"""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import heapq
import itertools
import json
from math import isfinite, isqrt
from pathlib import Path
import signal
import sys
import time
import lag_cauchy_piecewise_time_support_certificate as piecewise
import lag_cauchy_support_specific_remainder_certificate as str_engine
from lag_cauchy_piecewise_time_support_certificate import (
    frc, local, validate_time_pieces, OwnedLeaf, value_at_physical)
PhysicalTimeEngine=str_engine.SupportRemainderEngine

def certificate(spec,progress=False,wall_time_seconds=None,stop_requested=None):
    started=time.monotonic()
    budget=None if wall_time_seconds is None else float(wall_time_seconds)
    if budget is not None and (not isfinite(budget) or budget<0):
        raise ValueError("The wall-clock budget must be finite and nonnegative")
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
        if stop_requested is not None and stop_requested():
            reason="graceful_stop_with_valid_complete_time_cover";break
        if budget is not None and time.monotonic()-started>=budget:
            reason="wall_clock_budget_with_valid_complete_time_cover";break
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
            'elapsed_seconds':time.monotonic()-started,
            'wall_time_seconds_budget':budget,
            'budget_checked_only_between_complete_covers':True},
        'norm_grid':norm_meta,'leaves':[owner.leaf.record for owner in leaves]}


def self_test():
    spec=piecewise.calibration_spec()
    spec['local_support'].update(taylor_order=2,max_leaves=16,
        initial_grid={'nt':1,'nu':2,'nv':2},target_source_upper='0')
    old=str_engine.certificate(spec)
    new=certificate(spec)
    for key in ('leaves','solution_sup_upper','optimal_source_sup_upper_on_Q',
                'optimal_source_sup_lower_from_centers','oscillation_lower',
                'distance_upper','normalized_oscillation_lower_exact','norm_grid',
                'exact_knot_checks','time_pieces'):
        assert old[key]==new[key],key
    zero=certificate(spec,wall_time_seconds=0)
    requested=certificate(spec,stop_requested=lambda:True)
    assert zero['adaptive']['leaf_count']==8
    assert requested['adaptive']['leaf_count']==8
    assert zero['adaptive']['exact_total_partition_volume']=='2'
    assert requested['adaptive']['exact_total_partition_volume']=='2'
    assert zero['adaptive']['stop_reason']=='wall_clock_budget_with_valid_complete_time_cover'
    assert requested['adaptive']['stop_reason']=='graceful_stop_with_valid_complete_time_cover'
    for bad in (-1,float('inf'),float('nan')):
        try:certificate(spec,wall_time_seconds=bad)
        except ValueError:pass
        else:raise AssertionError('Invalid wall-clock budget accepted')
    return {'status':'PASS','unbudgeted_exact_payload_matches_frozen_STR':True,
        'initial_complete_cover_leaves':8,'wall_clock_and_callback_stops_preserve_cover':True,
        'invalid_budgets_rejected':True}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',nargs='?',type=Path)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--wall-time-seconds',type=float)
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--progress',action='store_true')
    args=parser.parse_args()
    stopped={'signals':[]}
    def request_stop(number,frame):
        stopped['signals'].append(number)
    old_handlers={}
    try:
        for number in (signal.SIGINT,signal.SIGTERM):
            old_handlers[number]=signal.signal(number,request_stop)
        if args.self_test:result=self_test()
        else:
            if args.input is None:parser.error('An exact C1 piecewise input is required')
            raw=args.input.read_bytes()
            result=certificate(json.loads(raw,parse_float=str),progress=args.progress,
                wall_time_seconds=args.wall_time_seconds,
                stop_requested=lambda:bool(stopped['signals']))
            result['input_sha256']=hashlib.sha256(raw).hexdigest()
            result['remainder_refinement']={
                'method':'actual fixed-support multipliers and exact restricted/elevated physical-time Bernstein controls',
                'physical_velocity_remainder':'radius_v times the derivative Fourier norm of f_x',
                'coarse_bound_cap':'each derivative bound is min(new exact bound, frozen uniform-Lambda bound)',
                'time_derivatives':'formed and physically scaled BEFORE restriction; no local-time derivative substitution',
                'engine_class':'frozen SupportRemainderEngine; no module-factory substitution'}
        result['graceful_stop_signals_received']=stopped['signals']
        for key,path in (
            ('certifier_sha256',__file__),
            ('piecewise_wrapper_sha256',piecewise.__file__),
            ('support_specific_engine_sha256',str_engine.__file__),
            ('local_support_backend_sha256',local.__file__),
            ('frc_backend_sha256',frc.__file__)):
            result[key]=hashlib.sha256(Path(path).read_bytes()).hexdigest()
        encoded=json.dumps(result,indent=2)+'\n'
        if args.output:
            temporary=args.output.with_name(args.output.name+'.partial')
            temporary.write_text(encoded)
            temporary.replace(args.output)
        else:print(encoded,end='')
    finally:
        for number,handler in old_handlers.items():signal.signal(number,handler)

if __name__=='__main__':main()
