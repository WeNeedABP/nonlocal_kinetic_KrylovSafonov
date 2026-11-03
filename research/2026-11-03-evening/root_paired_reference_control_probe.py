#!/usr/bin/env python3
"""Finite periodic control diagnostic for the exact PCR signed residual.

Question: on two-anchor optimized SAME-field finite kinetic chains, how do
the signed defect, paired cancellation residual, actual profile bracket,
and absolute physical defect compare, especially as anchor separation falls?

This is a finite-grid diagnostic, not a continuum theorem or counterexample.
Streaming is a positive upwind generator and has artificial spatial jumps.
Velocity is periodic and omits unresolved small and exterior stable marks.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import time
import numpy as np

SOURCE = Path(__file__).resolve().parents[1] / '2026-11-03-window' / 'communication_same_field_control_probe.py'
spec = importlib.util.spec_from_file_location('saved_control_probe', SOURCE)
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)


def backward(payoff, controls, model):
    nt = model['nt']
    u = np.empty((nt + 1, model['nx'], model['nv']))
    u[-1] = payoff
    for n in range(nt - 1, -1, -1):
        rhs = base.adv_backward(u[n + 1], model)
        for j, band in enumerate(model['bands']):
            rhs += controls[n, j] * base.jump_band(u[n + 1], band)
        u[n] = u[n + 1] + model['dt'] * rhs
    return u


def one_step(q, control, model):
    rhs = base.adv_forward(q, model)
    for j, band in enumerate(model['bands']):
        rhs += base.jump_band(control[j] * q, band)
    return q + model['dt'] * rhs


def pcr_audit(controls, p0, p1, model, keep_fields=False):
    end0, hist0 = base.evolve(p0, controls, model, True)
    end1, hist1 = base.evolve(p1, controls, model, True)
    payoff = (end1 > end0).astype(float)
    u = backward(payoff, controls, model)
    q0, q1 = p0.copy(), p1.copy()
    dt, nt, contrast = model['dt'], model['nt'], model['contrast']
    nb = len(model['bands'])
    chosen = np.empty((nt, nb))
    signed, upper, absolute, original_velocity = 0., 0., 0., 0.
    original_streaming, correction = 0., 0.
    records = {}
    minq = 0.
    for n in range(nt):
        diff = q1 - q0
        h = (nt - n) * dt
        age = int(np.floor(np.log2(model['horizon'] / h)))
        record = records.setdefault(age, dict(remaining_age_upper=model['horizon'] / 2**age,
                    signed_defect=0., paired_upper=0., absolute_reference_charge=0.,
                    time_width=0., bands=[dict(signed=0., upper=0., positive=0., negative=0.) for _ in range(nb)]))
        record['time_width'] += dt
        for j, band in enumerate(model['bands']):
            lu = base.jump_band(u[n + 1], band)
            g = diff * lu
            ap = float(np.maximum(g, 0).sum())
            an = float(np.maximum(-g, 0).sum())
            a = contrast if ap > an else 1.
            chosen[n, j] = a
            b_minus_aa = float(np.sum((controls[n, j] - a) * g))
            bound = (contrast - 1.) * min(ap, an)
            abscharge = float(np.sum((q0 + q1) * np.abs((controls[n, j] - a) * lu)))
            signed += dt * b_minus_aa
            upper += dt * bound
            absolute += dt * abscharge
            record['signed_defect'] += dt * b_minus_aa
            record['paired_upper'] += dt * bound
            record['absolute_reference_charge'] += dt * abscharge
            rb = record['bands'][j]
            rb['signed'] += dt * b_minus_aa
            rb['upper'] += dt * bound
            rb['positive'] += dt * ap
            rb['negative'] += dt * an
            gamma = base.jump_band(u[n + 1]**2, band) - 2 * u[n + 1] * lu
            original_velocity += dt * float(np.sum((hist0[n] + hist1[n]) * controls[n, j] * gamma))
        adv = base.adv_backward(u[n + 1], model)
        gamma_adv = base.adv_backward(u[n + 1]**2, model) - 2 * u[n + 1] * adv
        original_streaming += dt * float(np.sum((hist0[n] + hist1[n]) * gamma_adv))
        drift = (u[n] - u[n + 1]) / dt
        correction += dt**2 * float(np.sum((hist0[n] + hist1[n]) * drift**2))
        q0 = one_step(q0, chosen[n, :, None, None], model)
        q1 = one_step(q1, chosen[n, :, None, None], model)
        minq = min(minq, float(q0.min()), float(q1.min()))
    actual_gap = float(np.sum((end1 - end0) * payoff))
    reference_gap = float(np.sum((q1 - q0) * payoff))
    component = float(np.minimum(q0, q1).sum())
    initial_values = [float(np.sum(p * u[0])) for p in (p0, p1)]
    # The inputs are deterministic anchors, so these are exact conditional variances.
    bracket_endpoint = sum(x * (1 - x) for x in initial_values)
    discrete_bracket = original_velocity + original_streaming - correction
    result = dict(actual_gap=actual_gap, actual_error_sum=1-actual_gap,
        initial_profile_values=initial_values, reference_gap=reference_gap,
        reference_common_mass=component, signed_defect=signed,
        paired_cancellation_upper=upper, absolute_reference_charge=absolute,
        actual_velocity_charge=original_velocity, artificial_streaming_charge=original_streaming,
        euler_bracket_correction=correction, discrete_bracket=discrete_bracket,
        endpoint_bracket=bracket_endpoint,
        age_bands={str(k):v for k,v in sorted(records.items())},
        checks=dict(dual_signed_identity_error=abs(actual_gap-reference_gap-signed),
             paired_bound_margin=upper-signed, bracket_identity_error=abs(discrete_bracket-bracket_endpoint),
             pgc_margin=(1-actual_gap)+signed-component,
             reference_mass0=float(q0.sum()),reference_mass1=float(q1.sum()),
             reference_min_probability=minq,
             backward_min=float(u.min()),backward_max=float(u.max()),
             backward_initial_gap_error=abs(initial_values[1]-initial_values[0]-actual_gap)))
    fields = dict(payoff=payoff, original_end0=end0, original_end1=end1,
        reference_end0=q0, reference_end1=q1, selected_reference=chosen,
        controls=controls.astype(np.float32)) if keep_fields else None
    return result, fields


def run(args):
    started = time.monotonic()
    model = base.make_model(args.nx,args.nv,args.sigma,args.contrast,args.horizon)
    nb = len(model['bands'])
    shape = (model['nt'],nb,args.nx,args.nv)
    cells = max(1, round(args.separation/model['dx']))
    assert cells < args.nx//2
    left = args.nx//2-cells//2
    p0,p1 = np.zeros((args.nx,args.nv)),np.zeros((args.nx,args.nv))
    p0[left,args.nv//2]=1
    p1[left+cells,args.nv//2]=1
    g0=p1-p0
    controls=np.ones(shape)
    baseline=base.objective(controls,g0,model)
    curve=[baseline]
    steps=[]
    for iteration in range(args.iterations):
        old,hist=base.objective(controls,g0,model,True)
        grad,_=base.gradient(controls,hist,model)
        endpoint=np.where(grad>0,args.contrast,1.)
        endpoint[grad==0]=controls[grad==0]
        accepted=False
        for step in (.5,.25,.125,.0625,.03125,.015625):
            candidate=controls+step*(endpoint-controls)
            new=base.objective(candidate,g0,model)
            if new>old+1e-11:
                controls=candidate
                curve.append(new);steps.append(step);accepted=True
                break
        if iteration%5==0 or not accepted:
            print(json.dumps(dict(iteration=iteration+1,tv=curve[-1],accepted=accepted,
                elapsed_seconds=time.monotonic()-started)),flush=True)
        if not accepted: break
    audit,fields=pcr_audit(controls,p0,p1,model,args.save_fields)
    model_out={k:v for k,v in model.items() if k not in ('vel','bands')}
    model_out['band_offsets']=[x[0].tolist() for x in model['bands']]
    model_out['actual_separation']=cells*model['dx']
    result=dict(statement=__doc__,model=model_out,baseline_tv=baseline,
       optimized_tv=curve[-1],objective_curve=curve,accepted_steps=steps,pcr=audit,
       elapsed_seconds=time.monotonic()-started,
       code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
       inherited_code_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest())
    out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    if fields is not None: np.savez_compressed(out.with_suffix('.npz'),**fields)
    print(json.dumps({k:result[k] for k in ('baseline_tv','optimized_tv','elapsed_seconds')})+'\n'+json.dumps(audit['checks']),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--nx',type=int,default=32)
    parser.add_argument('--nv',type=int,default=33)
    parser.add_argument('--sigma',type=float,default=1.)
    parser.add_argument('--contrast',type=float,default=16.)
    parser.add_argument('--horizon',type=float,default=.5)
    parser.add_argument('--separation',type=float,default=.25)
    parser.add_argument('--iterations',type=int,default=60)
    parser.add_argument('--save-fields',action='store_true')
    parser.add_argument('--output',required=True)
    run(parser.parse_args())
