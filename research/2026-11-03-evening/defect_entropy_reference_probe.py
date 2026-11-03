#!/usr/bin/env python3
"""Finite-chain diagnostic for LER/HSE, retaining exact discrete entropy terms.

The physical model is the inherited periodic upwind kinetic chain. It omits
unresolved stable marks and has artificial spatial jumps. No continuum or
normalized sharp-failure claim follows from this calculation.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import time
import numpy as np

SOURCE = Path(__file__).resolve().parents[1] / '2026-11-03-window' / 'communication_same_field_control_probe.py'
SPEC = importlib.util.spec_from_file_location('same_field', SOURCE)
base = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(base)


def phi(u, label, delta):
    q = delta + (u if label else 1-u)
    return np.log1p(2*delta)-np.log(q), (1-2*label)/q, q


def breg(y):
    return -np.log1p(-y)-y


def selected_reference(payoff, histories, model, delta, label=None):
    nt, dt = model['nt'], model['dt']
    contrast = model['contrast']
    labels = (0, 1) if label is None else (label,)
    mix = .5 if label is None else 1.
    u = np.empty((nt+1, model['nx'], model['nv']))
    chosen = np.empty((nt, len(model['bands'])))
    u[-1] = payoff
    for n in range(nt-1, -1, -1):
        un = u[n+1]
        deriv = {i: phi(un, i, delta)[1] for i in labels}
        rhs = base.adv_backward(un, model)
        for j, band in enumerate(model['bands']):
            lu = base.jump_band(un, band)
            response = sum(mix*np.sum(histories[i][n]*deriv[i]*lu) for i in labels)
            a = 1. if response >= 0 else contrast
            chosen[n, j] = a
            rhs += a*lu
        u[n] = un+dt*rhs

    totals = dict(jordan=0., lower_heat=0., extra_negative_heat=0.,
                  row_alignment=0., actual_velocity_heat=0., signed_velocity_excess=0.,
                  artificial_transport_heat=0., euler_time_bregman=0.)
    checks = dict(max_mark_identity_error=0., max_band_identity_error=0.,
                  max_selector_response_error=0., min_heat=0.)
    ages = {}
    for n in range(nt):
        un = u[n+1]
        h = (nt-n)*dt
        age = int(np.floor(np.log2(model['horizon']/h)))
        rec = ages.setdefault(str(age), {k:0. for k in totals})
        values = {i:phi(un, i, delta) for i in labels}
        for j, band in enumerate(model['bands']):
            P=N=C=Q=Crow=H=Ek_h=A=0.
            k = histories['controls'][n,j]
            for offset, rate in zip(*band):
                up = np.roll(un, int(offset), axis=1)
                um = np.roll(un, -int(offset), axis=1)
                for i in labels:
                    ph, derivative, q = values[i]
                    weight = mix*histories[i][n]
                    yp = (1-2*i)*(up-un)/q
                    ym = (1-2*i)*(um-un)/q
                    m = .5*(yp+ym)
                    e = .5*(breg(yp)+breg(ym))
                    entropy_curvature = m+e
                    direct_h = .5*(phi(up,i,delta)[0]+phi(um,i,delta)[0]-2*ph)
                    checks['max_mark_identity_error'] = max(checks['max_mark_identity_error'],
                        float(np.max(np.abs(entropy_curvature-direct_h))))
                    checks['min_heat'] = min(checks['min_heat'], float(e.min()))
                    scale = 2*float(rate)
                    P += scale*float(np.sum(weight*np.maximum(m,0)))
                    N += scale*float(np.sum(weight*np.maximum(-m,0)))
                    C += scale*float(np.sum(weight*e))
                    Q += scale*float(np.sum(weight*np.minimum(e,np.maximum(-m,0))))
                    Crow += scale*float(np.sum(weight*((k-1)*np.maximum(entropy_curvature,0)
                                         +(contrast-k)*np.maximum(-entropy_curvature,0))))
                    H += scale*float(np.sum(weight*k*e))
                    Ek_h += scale*float(np.sum(weight*k*entropy_curvature))
                    A += scale*float(np.sum(weight*m))
            a = chosen[n,j]
            R = a*A-Ek_h
            J = (contrast-1)*min(P,N)
            exact = J-C-(contrast-1)*Q-Crow
            checks['max_band_identity_error'] = max(checks['max_band_identity_error'],abs(R-exact))
            old_A = sum(mix*float(np.sum(histories[i][n]*values[i][1]*base.jump_band(un,band)))
                        for i in labels)
            checks['max_selector_response_error'] = max(checks['max_selector_response_error'],abs(A-old_A))
            terms = dict(jordan=J, lower_heat=C, extra_negative_heat=(contrast-1)*Q,
                         row_alignment=Crow, actual_velocity_heat=H,signed_velocity_excess=R)
            for key,val in terms.items():
                totals[key] += dt*val
                rec[key] += dt*val
        advu = base.adv_backward(un,model)
        for i in labels:
            ph, derivative, q = values[i]
            weight = mix*histories[i][n]
            hadv = float(np.sum(weight*(base.adv_backward(ph,model)-derivative*advu)))
            yy = (1-2*i)*(u[n]-un)/q
            btime = float(np.sum(weight*breg(yy)))
            totals['artificial_transport_heat'] += dt*hadv
            totals['euler_time_bregman'] += btime
            rec['artificial_transport_heat'] += dt*hadv
            rec['euler_time_bregman'] += btime
    initial = sum(mix*float(np.sum(histories[i][0]*phi(u[0],i,delta)[0])) for i in labels)
    terminal = sum(mix*float(np.sum(histories[i][-1]*phi(payoff,i,delta)[0])) for i in labels)
    ledger = totals['signed_velocity_excess']-totals['artificial_transport_heat']+totals['euler_time_bregman']
    checks['full_discrete_entropy_identity_error'] = abs(initial-terminal-ledger)
    checks['decomposition_identity_error'] = abs(totals['signed_velocity_excess']-
        (totals['jordan']-totals['lower_heat']-totals['extra_negative_heat']-totals['row_alignment']))
    checks['reference_min'] = float(u.min())
    checks['reference_max'] = float(u.max())
    result = dict(delta=delta,label=label,initial_entropy=initial,terminal_entropy=terminal,
                  initial_minus_terminal=initial-terminal,terms=totals,checks=checks,
                  age_bands=ages,reference_upper_fraction=float(np.mean(chosen>1)))
    return result, chosen, u[0]


def main(args):
    start = time.monotonic()
    model = base.make_model(args.nx,args.nv,args.sigma,args.contrast,args.horizon)
    shape = (model['nt'],len(model['bands']),args.nx,args.nv)
    cells = max(1,round(args.separation/model['dx']))
    assert cells < args.nx//2
    left = args.nx//2-cells//2
    p0,p1 = np.zeros((args.nx,args.nv)),np.zeros((args.nx,args.nv))
    p0[left,args.nv//2]=1
    p1[left+cells,args.nv//2]=1
    controls = np.ones(shape)
    curve = [base.objective(controls,p1-p0,model)]
    for it in range(args.iterations):
        old,hist = base.objective(controls,p1-p0,model,True)
        grad,_ = base.gradient(controls,hist,model)
        endpoint = np.where(grad>0,args.contrast,1.)
        endpoint[grad==0] = controls[grad==0]
        accepted=False
        for step in (.5,.25,.125,.0625,.03125,.015625):
            candidate=controls+step*(endpoint-controls)
            value=base.objective(candidate,p1-p0,model)
            if value>old+1e-11:
                controls=candidate;curve.append(value);accepted=True
                break
        if it%5==0 or not accepted:
            print(json.dumps(dict(iteration=it+1,tv=curve[-1],elapsed=time.monotonic()-start)),flush=True)
        if not accepted:break
    end0,hist0=base.evolve(p0,controls,model,True)
    end1,hist1=base.evolve(p1,controls,model,True)
    payoff=(end1>end0).astype(float)
    histories={0:hist0,1:hist1,'controls':controls}
    audits=[]
    for delta in args.deltas:
        common,ac,_=selected_reference(payoff,histories,model,delta)
        r0,a0,_=selected_reference(payoff,histories,model,delta,0)
        r1,a1,_=selected_reference(payoff,histories,model,delta,1)
        ec0=base.evolve(p0,ac[:,:,None,None],model)
        ec1=base.evolve(p1,ac[:,:,None,None],model)
        es0=base.evolve(p0,a0[:,:,None,None],model)
        es1=base.evolve(p1,a1[:,:,None,None],model)
        pair=dict(delta=delta,common=common,separate_branches=[r0,r1],
                  common_reference_overlap=float(np.minimum(ec0,ec1).sum()),
                  separate_reference_overlap=float(np.minimum(es0,es1).sum()),
                  separate_average_terms={key:.5*(r0['terms'][key]+r1['terms'][key]) for key in r0['terms']},
                  separate_average_initial_entropy=.5*(r0['initial_entropy']+r1['initial_entropy']))
        audits.append(pair)
        print(json.dumps(dict(delta=delta,common_terms=common['terms'],checks=common['checks'],
                              separate_terms=pair['separate_average_terms'])),flush=True)
    result=dict(statement=__doc__,parameters=vars(args),
                model={key:value for key,value in model.items() if key not in ('vel','bands')},
                band_offsets=[band[0].tolist() for band in model['bands']],
                actual_separation=cells*model['dx'],optimized_tv=curve[-1],objective_curve=curve,
                original_average_terminal_error=.5*(1-curve[-1]),audits=audits,
                elapsed_seconds=time.monotonic()-start,
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                inherited_code_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest())
    Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(output=args.output,elapsed=result['elapsed_seconds'])),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--nx',type=int,default=32)
    parser.add_argument('--nv',type=int,default=33)
    parser.add_argument('--sigma',type=float,default=1.)
    parser.add_argument('--contrast',type=float,default=16.)
    parser.add_argument('--horizon',type=float,default=1.)
    parser.add_argument('--separation',type=float,default=.25)
    parser.add_argument('--iterations',type=int,default=25)
    parser.add_argument('--deltas',type=float,nargs='+',default=[.1,.03,.01])
    parser.add_argument('--output',required=True)
    main(parser.parse_args())
