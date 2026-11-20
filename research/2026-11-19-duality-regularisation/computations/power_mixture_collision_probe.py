#!/usr/bin/env python3
"""Numerical diagnostic, not a proof: exact perspective variation, d=1.

The prior is a finite mixture of velocity atoms at one spatial point.
For this prior the kinetic Gaussian power perspective and its velocity-jump
variation reduce exactly to one dimension. The remaining numerical operations
are periodic FFT convolutions on a large interval and full-tail quadrature.
Independent box/grid refinements are required before interpreting a sign.
No classical target counterexample is constructed by this program.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad, simpson
from scipy.interpolate import CubicSpline
from scipy.special import gamma, kv, logsumexp, roots_genlaguerre


def bessel_density(radius: float, b: float, m: float = 1.0) -> float:
    if radius == 0:
        if b > 0.5:
            return math.sqrt(m) * gamma(b - 0.5) / (math.sqrt(2 * math.pi) * gamma(b))
        return math.inf
    return (2 * m**b / (math.sqrt(2 * math.pi) * gamma(b))
            * (radius / math.sqrt(2*m)) ** (b-0.5)
            * kv(b-0.5, math.sqrt(2*m)*radius))


def small_ball(eps: float, b: float) -> tuple[float, float]:
    # Substitution regularises the power singularity when b<1/2.
    power = max(1.0, 1.0 / (2*b))
    def integrand(t):
        r = eps * t**power
        return 2 * bessel_density(r, b) * eps * power * t**(power-1)
    mass, error = quad(integrand, 0, 1, epsabs=1e-12, epsrel=2e-10, limit=160)
    elasticity = 2 * eps * bessel_density(eps, b) / mass
    return float(mass), float(elasticity)


def compute(sigma: float, q: float, eps: float, centers: list[float],
            weights: list[float], contrast: float, size: int, length: float,
            prior_sd: float = 0.0, hermite_order: int = 64,
            gamma_order: int = 96) -> dict:
    b = 1-sigma/2
    h = (math.sqrt(2)*eps)**sigma
    dx = length/size
    grid = (np.arange(size)-size//2)*dx
    freq = 2*np.pi*np.fft.fftfreq(size, d=dx)
    jhat = (1+freq**2/2)**(-b)
    shat = np.exp(-eps**2*freq**2/2)
    cc = np.asarray(centers)
    ww = np.asarray(weights)/sum(weights)
    f_sd = math.sqrt(eps**2+prior_sd**2)
    logf = logsumexp(np.log(ww)[:,None] - (grid[None,:]-cc[:,None])**2/(2*f_sd**2)
                    - math.log(math.sqrt(2*math.pi)*f_sd), axis=0)
    f = np.exp(logf)
    graw = np.fft.ifft(jhat*np.fft.fft(f)).real
    # An FFT roundoff floor is NOT a reliable positive tail for a broad prior.
    # Evaluate that tail with the positive Gamma-mixture quadrature instead.
    # This remains a numerical quadrature, not a rigorous interval enclosure.
    g = graw.copy()
    tail_mask = graw < 1e-11
    if np.any(tail_mask):
        nodes,gw = roots_genlaguerre(gamma_order,b-1)
        gw=gw/gamma(b)
        target=grid[tail_mask]
        gt=np.zeros_like(target)
        for center,weight in zip(cc,ww):
            for start in range(0,len(target),2048):
                z=target[start:start+2048]-center
                variance=f_sd**2+nodes
                gt[start:start+2048]+=weight*np.sum(
                    gw[None,:]*np.exp(-z[:,None]**2/(2*variance[None,:]))
                    /np.sqrt(2*np.pi*variance[None,:]),axis=1)
        g[tail_mask]=gt
    if not np.all(g>0):
        raise FloatingPointError('Positive Bessel mixture quadrature underflow')
    logr = logf-np.log(g)
    a = np.exp((q-1)*logr)
    rq = np.exp(q*logr)
    mass, elasticity = small_ball(eps,b)
    sharp = mass**(q-1)
    u = sharp*np.fft.ifft(shat*(q*np.fft.fft(a)-(q-1)*jhat*np.fft.fft(rq))).real
    # The perspective itself is evaluated against f, not against a clipped g.
    face = float(sharp*np.sum(f*a)*dx)
    u_periodic = np.r_[u, u[0]]
    grid_periodic = np.r_[grid, grid[0]+length]
    spline = CubicSpline(grid_periodic,u_periodic,bc_type='periodic')
    floor_marks = dx/4
    top_marks = length/2-max(abs(cc))-2*dx
    marks = np.geomspace(floor_marks,top_marks,8193)
    individual=[]
    if prior_sd:
        hn, hw = np.polynomial.hermite.hermgauss(hermite_order)
        source_centers = (cc[:,None]+math.sqrt(2)*prior_sd*hn[None,:]).ravel()
        source_weights = (ww[:,None]*hw[None,:]/math.sqrt(math.pi)).ravel()
    else:
        source_centers, source_weights = cc, ww
    for vi,wi in zip(source_centers,source_weights):
        if wi < 1e-20:
            continue
        if abs(vi)+top_marks>=length/2:
            # The test itself is periodic in this numerical convolution.
            # Reducing each source's positive-mark interval avoids wrapping
            # within the quadrature. The omitted tail is still charged below.
            local_top=length/2-abs(vi)-2*dx
            if local_top <= floor_marks:
                raise ValueError('The box is too small for this Gaussian prior')
            marks=np.geomspace(floor_marks,local_top,8193)
        else:
            local_top=top_marks
            marks=np.geomspace(floor_marks,local_top,8193)
        ui=float(spline(vi))
        d2=spline(vi+marks)+spline(vi-marks)-2*ui
        # Even physical row: select Lambda on positive second differences,
        # lambda=1 on negative ones. In d=1 the positive-w integral already
        # accounts for both original marks and the factor 1/2.
        density=marks**(-1-sigma)
        neg=simpson(np.minimum(d2,0)*density,x=marks)
        pos=simpson(np.maximum(d2,0)*density,x=marks)
        second=float(spline(vi,2))
        core=second*floor_marks**(2-sigma)/(2-sigma)
        if core<0:neg+=core
        else:pos+=core
        # In the nonperiodic problem U(v) tends to zero. The excluded far
        # tail is approximated by that limit, rather than deleted.
        tail=-2*ui*local_top**(-sigma)/sigma
        if tail<0:neg+=tail
        else:pos+=tail
        individual.append({'center':float(vi),'weight':float(wi),'test_at_source':ui,
                           'negative_collision':float(neg),'positive_collision':float(pos),
                           'worst_collision':float(neg+contrast*pos),
                           'transport':float(vi*spline(vi,1)/(2*h)),
                           'tail_receipt':float(tail),'core_receipt':float(core)})
    neg=sum(x['weight']*x['negative_collision'] for x in individual)
    pos=sum(x['weight']*x['positive_collision'] for x in individual)
    transport=sum(x['weight']*x['transport'] for x in individual)
    reaction_h=(q-1)*elasticity*face/sigma
    return {'sigma':sigma,'b':b,'q':q,'epsilon':eps,'h':h,'lambda':1.0,'Lambda':contrast,
            'centers':centers,'weights':weights,'prior_sd':prior_sd,
            'hermite_order':hermite_order if prior_sd else 0,'grid':size,'box_length':length,
            'small_ball_mass':mass,'small_ball_elasticity':elasticity,'face':face,
            'scaled_negative_collision':eps**sigma*neg,
            'scaled_positive_collision':eps**sigma*pos,
            'scaled_worst_collision':eps**sigma*(neg+contrast*pos),
            'h_times_worst_collision':h*(neg+contrast*pos),
            'h_times_transport':h*transport,'h_times_weight_reaction':reaction_h,
            'minimum_fft_g':float(graw.min()),'gamma_tail_replacement_points':int(tail_mask.sum()),
            'gamma_tail_quadrature_order':gamma_order,'f_mass_on_grid':float(np.sum(f)*dx),
            'test_box_edge_max_abs':float(max(abs(u[0]),abs(u[-1]))),
            'row_details':individual,
            'scope':'Numerical finite-prior diagnostic; FFT/box/tail errors not rigorously enclosed.'}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',required=True)
    ap.add_argument('--grid-power',type=int,default=16)
    ap.add_argument('--length',type=float,default=64)
    ap.add_argument('--epsilon',type=float,default=0.12)
    ap.add_argument('--contrast',type=float,default=10)
    ap.add_argument('--sigmas',type=float,nargs='+',default=[0.6,1.0,1.4,1.8])
    ap.add_argument('--powers',type=float,nargs='+',default=[1.02,1.1,1.4])
    ap.add_argument('--separations',type=float,nargs='+',default=[0,1,3,8,20])
    args=ap.parse_args()
    records=[]
    for sigma in args.sigmas:
        for q in args.powers:
            for sep in args.separations:
                centers=[-sep*args.epsilon/2,sep*args.epsilon/2] if sep else [0.0]
                weights=[0.5,0.5] if sep else [1.0]
                records.append(compute(sigma,q,args.epsilon,centers,weights,args.contrast,
                                       2**args.grid_power,args.length))
    dest=Path(args.output);dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps({'method':'one-dimensional exact variational reduction; numerical convolutions',
                               'records':records},indent=2)+'\n')
    print(json.dumps({'output':str(dest),'cases':len(records),
                      'positive_worst_collisions':sum(x['scaled_worst_collision']>0 for x in records),
                      'largest_scaled_worst':max(x['scaled_worst_collision'] for x in records),
                      'point_prior_all_negative':all(x['scaled_worst_collision']<0 for x in records if len(x['centers'])==1)}))


if __name__=='__main__':main()
