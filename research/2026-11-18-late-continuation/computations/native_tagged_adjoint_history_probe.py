"""Exact finite-state tagged-history diagnostic; not a continuum certificate.

The backward scalar update is the frozen root fold_control_history_probe
scheme C_K T. We store that history. Its ORIGINAL forward adjoint is T* C_K*.
For this separate experiment we use a common extremal folded row q in
[lower/2, upper+lower/2], selected from delta_v^2(T H(u_k)); this is a genuine
finite-state Markov chain and has an exact nonnegative fold debit. It is NOT
asserted to be the continuum CPB row, nor a convergent CPB discretization.

Both immutable tags use this same chain. The observer is a fresh constant-row
copy of the SAME finite kinetic chain up to the common terminal index. Its
coefficient is lower/16, at most one eighth of the physical lower row. The
observer is discrete/periodic, not the continuum FSO/PES kernel. Recorded
Shannon entropy differences are exact finite-state history differences;
they are not separately identified with a continuum X, D or copy current.

The exact useful check is
 H(C_K T u_k) >= C_K T H(u_k) >= C_q T H(u_k),
since H=min(u,1-u) is concave and q chooses the minimum of each paired fold
increment over an interval containing every original K with margin lower/2.
Thus the live expected folded height decreases under the actual common
adjoint, and its accumulated debit telescopes. There are no killed states.
"""
from __future__ import annotations
import argparse
import json
import math
import time
from pathlib import Path
import numpy as np
from fold_control_history_probe import weights


def entropy(mu):
    total=mu.sum(axis=0)
    result=0.0
    for color in range(2):
        valid=mu[color]>0
        result-=float(np.sum(mu[color][valid]*np.log(mu[color][valid]/total[valid])))
    return result


def run(nx=128,nv=64,sigma=1.0,lower=.001,upper=1.0,horizon=2.,mode=4,cfl=.6):
    start=time.monotonic()
    dx=2/nx; dv=8/nv
    x=np.arange(nx)*dx-1; v=np.arange(nv)*dv-4
    rates=weights(nv,dv,sigma)
    maxrate=2*upper*rates.sum()
    nt=max(16,8*math.ceil(horizon*maxrate/(8*cfl))); dt=horizon/nt
    shift=v*dt/dx; integer=np.floor(shift).astype(int); fraction=shift-integer
    rows=np.arange(nv)[:,None]; columns=np.arange(nx)[None,:]
    plus=(columns+integer[:,None])%nx
    minus=(columns-integer[:,None])%nx

    def transport(f):
        return ((1-fraction[:,None])*f[rows,plus]
                +fraction[:,None]*f[rows,(plus+1)%nx])

    def transport_adjoint(m):
        return ((1-fraction[:,None])*m[rows,minus]
                +fraction[:,None]*m[rows,(minus-1)%nx])

    def paired(f,j):
        return np.roll(f,j,axis=0)+np.roll(f,-j,axis=0)-2*f

    history=[np.broadcast_to(.5+.49*np.sin(math.pi*mode*x),(nv,nx)).copy()]
    for k in range(nt):
        base=transport(history[-1]); sign=np.where(base<=.5,1.,-1.)
        gen=np.zeros_like(base)
        for j,rate in enumerate(rates,1):
            delta=paired(base,j)
            coeff=np.where(sign*delta>=0,lower,upper)
            gen+=rate*coeff*delta
        history.append(base+dt*gen)

    # The finite common extremal row is chosen from the actual next fold.
    qmin=lower/2; qmax=upper+lower/2
    min_self=1-2*dt*qmax*rates.sum()
    if min_self < -1e-13:
        raise ArithmeticError('the added finite common row is not a Markov update')

    a=lower/16
    frequencies=np.arange(nv)
    symbol=np.ones(nv)
    for j,rate in enumerate(rates,1):
        symbol+=2*dt*a*rate*(np.cos(2*np.pi*frequencies*j/nv)-1)

    def copy_adjoint(m):
        out=np.fft.ifft(np.fft.fft(m,axis=0)*symbol[:,None],axis=0).real
        return transport_adjoint(out)

    def observe(mu,remaining):
        out=mu.copy()
        for k in range(remaining):
            for color in range(2):
                out[color]=copy_adjoint(out[color])
        numerical_negative=max(0.,-float(out.min()))
        if numerical_negative>2e-13:
            raise ArithmeticError('copy FFT produced a material negative probability')
        # This corrects only FFT roundoff, and is separately recorded.
        out=np.maximum(out,0.)
        return out,numerical_negative

    center=nv//2
    left=int(np.argmin(history[-1][center]));right=int(np.argmax(history[-1][center]))
    mu=np.zeros((2,nv,nx))
    mu[0,center,left]=.5;mu[1,center,right]=.5
    initial_fold=float(np.sum(mu*np.minimum(history[-1],1-history[-1])[None,:,:]))
    cumulative=0.; max_duality=0.; min_debit=0.; max_mass=0.; max_roundoff=0.
    records=[]

    def record(step,mu):
        nonlocal max_roundoff
        field=history[nt-step]
        fold=np.minimum(field,1-field)
        observed,err=observe(mu,nt-step);max_roundoff=max(max_roundoff,err)
        live_fold=float(np.sum(mu*fold[None,:,:]))
        bit_error=float(np.sum(mu[0]*abs(field))+np.sum(mu[1]*abs(1-field)))
        e=entropy(observed)
        return {'physical_time':step*dt,'remaining_copy_steps':nt-step,
                'observed_shannon_entropy':e,'full_state_shannon_entropy':entropy(mu),
                'expected_fold':live_fold,'original_bit_value_error':bit_error,
                'cumulative_exact_fold_debit':cumulative,
                'fold_telescope_residual':live_fold+cumulative-initial_fold,
                'augmented_entropy_epsilon_0_01_over_initial_fold':
                    e-.01*live_fold/max(initial_fold,1e-300)}

    records.append(record(0,mu))
    for step in range(nt):
        k=nt-step-1
        fold_next=np.minimum(history[k],1-history[k]); base=transport(fold_next)
        backward_q=base.copy()
        outgoing=mu.copy()
        for j,rate in enumerate(rates,1):
            delta=paired(base,j)
            q=np.where(delta>=0,qmin,qmax)
            backward_q+=dt*rate*q*delta
            for color in range(2):
                flux=mu[color]*q
                outgoing[color]+=dt*rate*paired(flux,j)
        incoming=np.stack([transport_adjoint(outgoing[color]) for color in range(2)])
        current_fold=np.minimum(history[k+1],1-history[k+1])
        debit=current_fold-backward_q
        min_debit=min(min_debit,float(debit.min()))
        if min_debit < -3e-12:
            raise ArithmeticError('the exact finite fold-supermartingale inequality failed')
        actual_debit=float(np.sum(mu*debit[None,:,:]));cumulative+=actual_debit
        # This is the exact backward/forward duality, before any entropy calculation.
        max_duality=max(max_duality,abs(float(np.sum(incoming*fold_next[None,:,:]))
                                       -float(np.sum(mu*backward_q[None,:,:]))))
        if incoming.min() < -3e-13:
            raise ArithmeticError('actual adjoint produced negative probability')
        max_mass=max(max_mass,float(np.max(abs(incoming.sum(axis=(1,2))-.5))))
        mu=incoming
        if (step+1)%(nt//8)==0:records.append(record(step+1,mu))

    return {'nx':nx,'nv':nv,'sigma':sigma,'lower':lower,'upper':upper,
            'horizon':horizon,'mode':mode,'nt':nt,'dt':dt,
            'copy_coefficient':a,'physical_row_interval':[qmin,qmax],
            'initial_tag_states':[[float(x[left]),float(v[center])],
                                  [float(x[right]),float(v[center])]],
            'initial_field_values':[float(history[-1][center,left]),
                                    float(history[-1][center,right])],
            'initial_expected_fold':initial_fold,
            'lower_rate_velocity_resolution':dv*(math.pi*mode/lower)**(1/(1+sigma)),
            'checks':{'minimum_common_row_self_probability':min_self,
                      'minimum_exact_fold_debit':min_debit,
                      'maximum_forward_backward_duality_error':max_duality,
                      'maximum_tag_mass_error':max_mass,
                      'maximum_copy_fft_negative_roundoff':max_roundoff,
                      'final_fold_telescope_residual':records[-1]['fold_telescope_residual']},
            'records':records,'elapsed_seconds':time.monotonic()-start}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--grid',default='128x64')
    p.add_argument('--lowers',nargs='+',type=float,default=[.01,.001])
    p.add_argument('--out',required=True)
    args=p.parse_args();nx,nv=map(int,args.grid.split('x'))
    output={'scope':__doc__,'runs':[]}
    for lower in args.lowers:
        result=run(nx=nx,nv=nv,lower=lower)
        output['runs'].append(result)
        Path(args.out).write_text(json.dumps(output,indent=2)+'\n')
        print(json.dumps({'lower':lower,'elapsed_seconds':result['elapsed_seconds'],
                          'initial_fold':result['initial_expected_fold'],
                          'entropy_start':result['records'][0]['observed_shannon_entropy'],
                          'entropy_end':result['records'][-1]['observed_shannon_entropy'],
                          'checks':result['checks']}),flush=True)


if __name__=='__main__':main()
