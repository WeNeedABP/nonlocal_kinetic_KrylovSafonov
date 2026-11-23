"""Numerical diagnostic of the exact PCD37 paired dual and literal Gaussian copy.

This is NOT a native-history construction or a proof. Two equal-mass spatial
color sheets have the same active height u. A correlated phase Gaussian reduces
their posterior to logistic X, X~N(-a/2,a) at its own source. A normalized
physical velocity shift changes X by rho*sqrt(a)*w. All receivers in the
diagnostic remain on their own spatial sheet, so opposite-color births are zero.
The paired receiver values are minimized independently at each mark using the
exact capped convex dual. Adding M times the fixed-c receiving Bregman models
a possible paid baseline allocation; it does not assert its sufficiency.

The physical mark integral includes an analytic quadratic core and a constant
tail asymptote. The literal passive covariance addition is recomputed at its
new Gaussian decision, rather than replaced by its frozen-decision upper bound.
All numbers are floating-point quadrature diagnostics and must be refined
before use even as numerical evidence. Run with --quick for a smaller matrix.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.special import expit, gammaln, log_ndtr, logsumexp, ndtri_exp
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss


def quadratures(nh=160, nq=64, nw=360):
    hx, hw = hermgauss(nh)
    qx, qw = leggauss(nq)
    wx, ww = leggauss(nw)
    return np.sqrt(2)*hx, hw/np.sqrt(np.pi), (qx+1)/2, qw/2, wx, ww


def bounded_power(x, p):
    l0 = -np.logaddexp(0., x)
    l1 = -np.logaddexp(0., -x)
    z0, z1 = expit(-x), expit(x)
    f0, f1 = np.exp(p*l0), np.exp(p*l1)
    f = f0+f1
    fp = p*(z0*f1-z1*f0)
    fpp = p*((p*z0*z0-z0*z1)*f1+(p*z1*z1-z0*z1)*f0)
    return f, fp, fpp


def tests(means, a, p, quad):
    """A=(1-p)E f_p(X), log B=log[p E(1+exp X)^(1-p)]."""
    hx, hw, qt, qw, _, _ = quad
    means = np.asarray(means)
    x = means[..., None]+np.sqrt(a)*hx
    ff, fp, fpp = bounded_power(x, p)
    aa = (1-p)*np.sum(ff*hw, axis=-1)
    ap = (1-p)*np.sum(fp*hw, axis=-1)
    app = (1-p)*np.sum(fpp*hw, axis=-1)
    power = 1-p
    logs = []
    log_g1 = []
    log_g2 = []
    # X<=0 plus exponentially tilted X>0, reflected back to a left tail.
    for mean, tilt, reflected in [(means, np.zeros_like(means), False),
                                  (-(means+power*a), power*means+power**2*a/2, True)]:
        lp = log_ndtr(-mean/np.sqrt(a))
        xx = mean[..., None]+np.sqrt(a)*ndtri_exp(lp[..., None]+np.log(qt))
        # xx is nonpositive, so every quadrature integrand here is bounded.
        logg = power*np.logaddexp(0., xx)
        zz = expit(-xx) if reflected else expit(xx)
        logs.append(tilt+lp+logsumexp(logg+np.log(qw), axis=-1))
        log_g1.append(tilt+lp+logsumexp(logg+np.log(np.maximum(zz, 1e-300))+np.log(qw), axis=-1))
        fac = zz*(1-zz)+power*zz*zz
        log_g2.append(tilt+lp+logsumexp(logg+np.log(np.maximum(fac, 1e-300))+np.log(qw), axis=-1))
    lb = np.log(p)+np.logaddexp(*logs)
    bp = p*power*np.exp(np.logaddexp(*log_g1))
    bpp = p*power*np.exp(np.logaddexp(*log_g2))
    return aa, lb, ap, app, bp, bpp


def receivers(ell, ar, logbr, r, k, cap, m, c):
    ell = np.asarray(ell)
    le = np.log(np.maximum(ell, 1e-300))
    lo = np.minimum(-80., (le-np.log(k)-logbr)/(k-1)-5.)
    hi = np.full_like(lo, math.log(cap))
    for _ in range(48):
        mid = (lo+hi)/2
        ld = np.logaddexp(np.log(r*ar)+(r-1)*mid, np.log(k)+logbr+(k-1)*mid)
        if m:
            ld = np.logaddexp(ld, np.log(m*c)+(c-1)*mid)
        mask = ld > le
        hi = np.where(mask, mid, hi)
        lo = np.where(mask, lo, mid)
    return np.exp((lo+hi)/2)


def paired_min(ar, logbr, a0, b0, p, eta, cap, m, r=2., c=4.):
    k = r+(c-r)/p
    price = r*a0+k*b0
    low = np.full(ar.shape[1], (1-eta)*price+m*c)
    high = np.full(ar.shape[1], (1+eta)*price+m*c)
    for _ in range(35):
        ell = (low+high)/2
        s = receivers(ell[None, :], ar, logbr, r, k, cap, m, c)
        # Concave dual derivative is 2-s_+-s_-.
        mask = np.sum(s, axis=0) < 2
        low = np.where(mask, ell, low)
        high = np.where(mask, high, ell)
    ell = (low+high)/2
    s = receivers(ell[None, :], ar, logbr, r, k, cap, m, c)
    ls = np.log(s)
    vals = ar*s**r+np.exp(np.minimum(700., logbr+k*ls))+m*s**c
    drift = np.sum(s, axis=0)-2
    phi = np.sum(vals, axis=0)-2*(a0+b0+m)-(price+m*c)*drift+eta*price*np.abs(drift)
    central = (ell > (1-eta)*price+m*c+1e-7) & (ell < (1+eta)*price+m*c-1e-7)
    return phi, central, s


def entropy(a, p, quad):
    hx, hw = quad[:2]
    aa = np.asarray(a)
    x = -aa[..., None]/2+np.sqrt(aa[..., None])*hx
    f, fp, fpp = bounded_power(x, p)
    return np.sum(f*hw, axis=-1), .5*np.sum((fpp-fp)*hw, axis=-1)


def run_case(p, ad, eta, cap, m, sigmas, quad, rho=.8):
    r, c = 2., 4.
    k = r+(c-r)/p
    a = ad/p if ad else 1.
    norm, normprime = entropy(a, p, quad)
    a0, lb0, ap0, app0, bp0, bpp0 = tests(np.array(-a/2), a, p, quad)
    b0 = math.exp(float(lb0))
    scale = rho*np.sqrt(a)
    core = scale**2*(app0+bpp0-(r*ap0+k*bp0)**2/(r*(r-1)*a0+k*(k-1)*b0+m*c*(c-1)))
    w0 = 2e-3/max(1., scale)
    w1 = 2e3*max(1., k/max(scale, 1e-12))
    gx, gw = quad[-2:]
    l0, l1 = np.log(w0), np.log(w1)
    lw = (l0+l1)/2+(l1-l0)*gx/2
    w = np.exp(lw)
    means = -a/2+np.array([1., -1.])[:, None]*scale*w[None, :]
    ar, logbr, *_ = tests(means, a, p, quad)
    phi, central, rec = paired_min(ar, logbr, a0, b0, p, eta, cap, m)
    # A far mark computes the bounded tail limit to very high accuracy.
    mt = -a/2+np.array([1., -1.])[:, None]*scale*(w1*1e3)
    at, bt, *_ = tests(mt, a, p, quad)
    tail = float(paired_min(at, bt, a0, b0, p, eta, cap, m)[0][0])
    # Exact new-decision copy at each added variance v in whitened units.
    v0, v1 = 1e-6, 1e7
    lv = (np.log(v0)+np.log(v1))/2+(np.log(v1)-np.log(v0))*gx/2
    v = np.exp(lv)
    anew = a*(1-rho*rho+rho*rho/(1+v))
    nn, _ = entropy(anew, p, quad)
    ninf, _ = entropy(a*(1-rho*rho), p, quad)
    rows = []
    for sigma in sigmas:
        beta = sigma/2
        phys = float(core*w0**(2-sigma)/(2-sigma)+(l1-l0)/2*np.dot(gw, phi*np.exp(-sigma*lw))+tail*w1**(-sigma)/sigma)
        cc = np.sqrt(np.pi)*np.exp(-beta*np.log(2)-gammaln(beta+.5))
        copy = float(cc*((-a*rho*rho*normprime)*v0**(1-beta)/(1-beta)
                      +(np.log(v1)-np.log(v0))/2*np.dot(gw, (nn-norm)*np.exp(-beta*lv))
                      +(ninf-norm)*v1**(-beta)/beta))
        cint = .05*(1-2**(sigma-2))
        rows.append(dict(p=p,k=k,mahalanobis_squared=a,scaled_a=ad,delta_over_q=eta,
                         receiver_cap=cap,baseline_multiplier=m,sigma=sigma,rho=rho,
                         N_over_u_c=float(norm),Z_over_u_c=float(norm-1),
                         physical_min_over_u_c_kappa_sigma=phys,
                         literal_copy_over_u_c_kappa_sigma=copy,
                         chosen_copy_intensity=cint,
                         adverse_over_pN=max(0.,cint*copy-phys)/(p*float(norm)),
                         central_log_grid_fraction=float(np.mean(central)),
                         min_receiver=float(np.min(rec)),max_receiver=float(np.max(rec)),
                         core_coefficient=float(core),tail_pair_limit=tail,
                         w_core=w0,w_tail=w1))
    return rows


def main():
    pa = argparse.ArgumentParser()
    pa.add_argument('--quick', action='store_true')
    pa.add_argument('--output', type=Path, required=True)
    pa.add_argument('--refine', action='store_true')
    args = pa.parse_args()
    quad = quadratures(240 if args.refine else 160,96 if args.refine else 64,600 if args.refine else 360)
    ps = [.2,.02,.002] if args.quick else [.2,.05,.01,.002]
    ads = [0.,1.] if args.quick else [0.,1.,4.]
    etas = [.1] if args.quick else [.02,.2]
    caps = [1.001,2.]
    sigmas = [.6,1.,1.4,1.8]
    rows = []
    count = 0
    for p in ps:
        for ad in ads:
            for eta in etas:
                for cap in caps:
                    for m in [0., math.sqrt(2+2/p)]:
                        rows += run_case(p,ad,eta,cap,m,sigmas,quad)
                        count += 1
                        if count % 4 == 0:
                            print(json.dumps({'completed_parameter_cases':count,'rows':len(rows)}), flush=True)
    out = {'status':'floating_point_diagnostic_not_proof','quadrature':{'hermite':len(quad[0]),'truncated_normal':len(quad[2]),'log_mark':len(quad[4])},'rows':rows}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'saved':str(args.output),'rows':len(rows),'max_adverse_over_pN':max(r['adverse_over_pN'] for r in rows)}),flush=True)


if __name__ == '__main__':
    main()
