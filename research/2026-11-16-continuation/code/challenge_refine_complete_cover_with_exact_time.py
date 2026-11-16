#!/usr/bin/env python3
"""Cap frozen complete-cover leaves using ETB26 exact-time source bounds.

The full parent partition is checked as a dyadic subdivision of its initial
grid.  Each selected box gets a new independent fixed-mark source bound;
its old bound remains available.  Unvisited boxes retain their parent bound.
Stopping after any completed replacement therefore leaves a full cover.
"""
import argparse
from fractions import Fraction as F
import hashlib
import itertools
import json
from math import isfinite
from pathlib import Path
import signal
import time
import challenge_exact_time_bernstein_source_bound as etb
tensor=etb.tensor;frc=etb.frc


def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def scaled(record,bits):
    if int(record['scale_bits'])!=bits:raise ValueError('Mixed arithmetic scales')
    return int(record['scaled_integer'])


def verify_binary_partition(boxes,container):
    """Exact recursive bisection cover check, rejecting holes/overlaps."""
    if not boxes:raise ValueError('A covering cell is empty')
    if len(boxes)==1:
        if boxes[0]!=container:raise ValueError('A terminal covering box has a gap or mismatch')
        return 1
    for axis in range(3):
        left,right=container[axis];middle=(left+right)/2
        lower=[];upper=[]
        for box in boxes:
            if box[axis][1]<=middle:lower.append(box)
            elif box[axis][0]>=middle:upper.append(box)
            else:break
        else:
            if lower and upper:
                a=list(container);b=list(container)
                a[axis]=(left,middle);b[axis]=(middle,right)
                return verify_binary_partition(lower,tuple(a))+verify_binary_partition(upper,tuple(b))
    raise ValueError('Leaves do not form an exact binary-subdivision partition')


def verify_parent_cover(spec,parent,pieces):
    sizes=[int(spec['local_support']['initial_grid'][k]) for k in ('nt','nu','nv')]
    groups={};initial={}
    for piece in pieces:
        for it,iu,iv in itertools.product(*(range(n) for n in sizes)):
            key=(piece['index'],it,iu,iv)
            initial[key]=((piece['left']+piece['length']*F(it,sizes[0]),
                           piece['left']+piece['length']*F(it+1,sizes[0])),
                          (F(iu,sizes[1]),F(iu+1,sizes[1])),
                          (F(-1)+F(2*iv,sizes[2]),F(-1)+F(2*iv+2,sizes[2])))
            groups[key]=[]
    for leaf in parent['leaves']:
        box=tuple(tuple(map(F,pair)) for pair in leaf['box_t_u_v'])
        owner=int(leaf['time_piece_index'])
        if not 0<=owner<len(pieces) or any(a>=b for a,b in box):raise ValueError('Invalid covering leaf')
        piece=pieces[owner];center=[(a+b)/2 for a,b in box]
        it=int((center[0]-piece['left'])*sizes[0]/piece['length'])
        iu=int(center[1]*sizes[1]);iv=int((center[2]+1)*sizes[2]/2)
        key=(owner,it,iu,iv)
        if key not in initial or any(a<c or d<b for(a,b),(c,d) in zip(box,initial[key])):
            raise ValueError('Leaf escapes its initial grid cell')
        groups[key].append(box)
    checked=sum(verify_binary_partition(groups[key],box) for key,box in initial.items())
    if checked!=len(parent['leaves']):raise AssertionError('Leaf count mismatch')
    return {'status':'EXACT_BINARY_PARTITION_VERIFIED','initial_cells':len(initial),
            'leaves_checked':checked,'domain_volume':'2',
            'method':'Recursive exact midpoint cuts, with terminal box equality; no volume-only coverage inference'}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path);ap.add_argument('parent',type=Path);ap.add_argument('output',type=Path)
    ap.add_argument('--threshold',default='1');ap.add_argument('--wall-time-seconds',type=float,default=1800)
    ap.add_argument('--point-certificate',type=Path,action='append',default=[])
    args=ap.parse_args();started=time.monotonic()
    if not isfinite(args.wall_time_seconds) or args.wall_time_seconds<0:raise ValueError('Invalid actual-time budget')
    spec=json.loads(args.input.read_text());parent=json.loads(args.parent.read_text())
    if parent['input_sha256']!=digest(args.input):raise ValueError('Parent does not bind this exact input')
    bits=int(parent['bits'])
    if bits!=int(spec.get('bits',128)):raise ValueError('Input precision differs from parent')
    frc.configure(bits);pieces,_=tensor.budgeted.validate_time_pieces(spec)
    coverage=verify_parent_cover(spec,parent,pieces)
    engines=[tensor.TensorBernsteinEngine(spec,piece) for piece in pieces]
    old=[scaled(leaf['source_upper'],bits) for leaf in parent['leaves']]
    if min(old)<0 or max(old)!=scaled(parent['optimal_source_sup_upper_on_Q'],bits):
        raise ValueError('Parent source maximum does not match its complete leaves')
    bounds=old.copy();threshold=frc.I.exact(F(args.threshold)).lo
    if threshold<0:raise ValueError('A source threshold must be nonnegative')
    candidates=sorted((j for j,x in enumerate(old) if x>threshold),key=lambda j:old[j],reverse=True)
    patches=[];stopped=[False]
    def request_stop(*unused):stopped[0]=True
    signal.signal(signal.SIGTERM,request_stop);signal.signal(signal.SIGINT,request_stop)
    reason='all_selected_parent_leaves_processed'
    for index in candidates:
        if stopped[0]:reason='graceful_stop_with_complete_parent_cover';break
        if time.monotonic()-started>=args.wall_time_seconds:reason='actual_budget_stop_with_complete_parent_cover';break
        raw=parent['leaves'][index];box=tuple(tuple(map(F,pair)) for pair in raw['box_t_u_v'])
        center=tuple((a+b)/2 for a,b in box);engine=engines[int(raw['time_piece_index'])]
        values=engine.time_values(*center);coefficients=engine.center_mark_polynomial(values)
        cells,absolute=tensor.budgeted.local.mark_support(coefficients,engine.radius,
            engine.mark_max,engine.mark_min,engine.mark_tol)
        multipliers=engine.support_multipliers(cells);branches={}
        for sign,name in ((1,'plus'),(-1,'minus')):
            value,record=etb.exact_time_branch(engine,box,multipliers,sign)
            branches[name]=record
        fresh=max(0,*(scaled(branch['branch_upper'],bits) for branch in branches.values()))
        bounds[index]=min(old[index],fresh)
        if scaled(raw['source_lower_at_center'],bits)>bounds[index]:
            raise ArithmeticError('New upper conflicts with a certified parent center lower bound')
        patches.append({'parent_leaf_index':index,'box_t_u_v':raw['box_t_u_v'],
                        'old_source_upper':raw['source_upper'],'exact_time_source_upper':frc.bound_record(fresh),
                        'chosen_source_upper':frc.bound_record(bounds[index]),'branches':branches,
                        'mark_bands_theta_over_pi':[[str(cell['left']),str(cell['right']),cell['sign']] for cell in cells],
                        'center_absolute_mark_interval':[str(absolute.lo),str(absolute.hi)]})
        if len(patches)%32==0:
            print(json.dumps({'processed':len(patches),'selected':len(candidates),
                              'complete_cover_source_upper':frc.decimal_of(F(max(bounds),frc.SCALE)),
                              'elapsed_seconds':time.monotonic()-started}),flush=True)
    upper=max(bounds);point_checks=[];lower=scaled(parent['optimal_source_sup_lower_from_centers'],bits)
    for path in args.point_certificate:
        certificate=json.loads(path.read_text())
        if certificate['input_sha256']!=digest(args.input):raise ValueError('Point certificate input differs')
        point_lower=scaled(certificate['optimal_point_source_lower'],bits)
        t,x,v=map(F,certificate['physical_point']);period=F(spec['position_period']);u=(x/period)%1
        containing=[]
        for j,raw in enumerate(parent['leaves']):
            box=tuple(tuple(map(F,pair)) for pair in raw['box_t_u_v'])
            if all(a<=y<=b for y,(a,b) in zip((t,u,v),box)):
                containing.append(j)
                if point_lower>bounds[j]:raise ArithmeticError('New upper conflicts with exact external point certificate')
        if not containing:raise ArithmeticError('Certified physical point missing from parent cover')
        lower=max(lower,point_lower)
        point_checks.append({'path':str(path),'sha256':digest(path),'covering_leaf_indices':containing,
                             'source_lower':certificate['optimal_point_source_lower']})
    norm=scaled(parent['solution_sup_upper'],bits);osc=scaled(parent['oscillation_lower'],bits)
    normalized=F(osc,norm+upper) if norm+upper else F(0)
    result={'status':'EXACT_TIME_REFINEMENT_OF_FROZEN_COMPLETE_SOURCE_COVER',
            'scope':'Same exact profile and full parent partition; unvisited leaf bounds inherited, selected bounds replaced only by a valid minimum',
            'bits':bits,'input_path':str(args.input),'input_sha256':digest(args.input),
            'parent_certificate_path':str(args.parent),'parent_certificate_sha256':digest(args.parent),
            'code_sha256':digest(__file__),'exact_time_code_sha256':digest(etb.__file__),
            'tensor_code_sha256':digest(tensor.__file__),'parent_cover_validation':coverage,
            'solution_sup_upper':parent['solution_sup_upper'],'norm_grid':parent['norm_grid'],
            'optimal_source_sup_lower_from_bound_evidence':frc.bound_record(lower,False),
            'optimal_source_sup_upper_on_Q':frc.bound_record(upper),
            'oscillation_lower':parent['oscillation_lower'],'distance_upper':parent['distance_upper'],
            'normalized_oscillation_lower_exact':str(normalized),
            'normalized_oscillation_lower_decimal':frc.decimal_of(normalized,False),
            'point_certificate_checks':point_checks,'patches':patches,
            'complete_leaf_scaled_upper_bounds':[str(value) for value in bounds],
            'adaptive':{'stop_reason':reason,'parent_leaf_count':len(old),'selected_leaf_count':len(candidates),
                        'processed_leaf_count':len(patches),'threshold':str(F(args.threshold)),
                        'requested_threshold_met':upper<=threshold,'elapsed_seconds':time.monotonic()-started,
                        'wall_time_seconds_budget':args.wall_time_seconds,'stops_only_after_complete_replacement':True}}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('optimal_source_sup_upper_on_Q',
                     'normalized_oscillation_lower_decimal','adaptive')}),flush=True)


if __name__=='__main__':main()
