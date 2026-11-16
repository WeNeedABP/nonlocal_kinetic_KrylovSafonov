#!/usr/bin/env python3
"""Recorded same-box calibration of the tensor Taylor refinement."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import time
import challenge_tensor_bernstein_source_certificate as tensor


def main():
    root=Path(__file__).resolve().parents[3]
    source=root/'research/2026-11-15-continuation/results/piecewise_v4_time_f32_augmented_pool_certificate_input.json'
    raw=source.read_bytes();spec=json.loads(raw)
    spec['bits']=96
    spec['local_support'].update({'taylor_order':5,'tensor_bernstein_degree':10,
        'max_mark_cells':128,'min_mark_width':'1/1024'})
    tensor.frc.configure(96);pieces,_=tensor.budgeted.validate_time_pieces(spec)
    boxes=[((F(7,8),F(1)),(F(0),F(1,16)),(F(-1),F(-3,4))),
           ((F(5,8),F(3,4)),(F(0),F(1,16)),(F(0),F(1,4))),
           ((F(3,4),F(7,8)),(F(1,4),F(5,16)),(F(1,2),F(3,4))),
           ((F(15,16),F(1)),(F(0),F(1,32)),(F(-1),F(-7,8)))]
    records=[]
    for bounds in boxes:
        piece=next(p for p in pieces if p['left']<=bounds[0][0] and bounds[0][1]<=p['right'])
        old=tensor.remainder.SupportRemainderEngine(spec,piece)
        new=tensor.TensorBernsteinEngine(spec,piece)
        begun=time.monotonic();a=old.leaf(bounds,0);old_seconds=time.monotonic()-begun
        begun=time.monotonic();b=new.leaf(bounds,0);new_seconds=time.monotonic()-begun
        assert b.upper<=a.upper
        assert b.point_lower==a.point_lower
        for name in ('plus_B_minus_d_ell','minus_B_minus_d_ell'):
            assert a.record['branches'][name]['absolute_remainder_upper']==b.record['branches'][name]['absolute_remainder_upper']
        records.append({'bounds':[[str(x) for x in pair] for pair in bounds],
            'old_source_upper':tensor.frc.bound_record(a.upper),
            'new_source_upper':tensor.frc.bound_record(b.upper),
            'old_seconds':old_seconds,'new_seconds':new_seconds,'old_leaf':a.record,'new_leaf':b.record})
        print(json.dumps({k:records[-1][k] for k in ('bounds','old_source_upper','new_source_upper','old_seconds','new_seconds')}),flush=True)
    out={'status':'EXACT_SAME_BOX_RANGE_CALIBRATION','profile_path':str(source.relative_to(root)),
         'profile_sha256':hashlib.sha256(raw).hexdigest(),'options':spec['local_support'],'boxes':records,
         'scope':'Four complete boxes only; no global source bound',
         'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'tensor_code_sha256':hashlib.sha256(Path(tensor.__file__).read_bytes()).hexdigest()}
    destination=root/'research/2026-11-16-continuation/results/challenge_tensor_bernstein_same_box_calibration.json'
    destination.write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
