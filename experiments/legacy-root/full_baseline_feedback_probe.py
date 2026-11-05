"""Exact event simulation of the full-baseline capped feedback difference.

Both marginals have the full common lambda-stable baseline.  The second
has the additional constant residual B*nu on |w|>=delta.  The coupling
uses the *full* stable overlap, yielding difference atoms +/-q each at
kappa*|q|^-sigma, kappa=lambda*2**sigma/sigma.  These channels are
disabled for |q|<cap.  Remaining common jumps cancel from the difference.
The actual joint Levy kernel and its marginal identity are documented in
full_baseline_feedback_20261025.md; no discretization of the small noise
or Euler time step is used here.

An exact spatial-flight inversion locates adaptive q-bands. Inside each
band a valid rate upper bound permits ordinary rejection thinning.
"""
from __future__ import annotations

import argparse
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np


def stats(values):
    values = np.asarray(values, dtype=float)
    return {"mean": float(values.mean()),
            "standard_error": float(values.std(ddof=1) / math.sqrt(len(values)))}


def simulate(n, sigma, residual_cutoff, cap, b, horizon, thresholds,
             exit_radius, lower, upper, seed, infall=True, stopped=False):
    begin = time.monotonic()
    utc_begin = datetime.now(timezone.utc).isoformat()
    rng = np.random.default_rng(seed)
    power = 1 / (1 + sigma)
    kappa = lower * 2**sigma / sigma
    residual_rate = 2 * (upper - lower) / sigma * residual_cutoff**(-sigma)
    x0 = (1 / (1 + b)) ** (1 + sigma) if infall else 1.0
    v0 = -b / (1 + b) if infall else 0.0
    t = np.zeros(n)
    x = np.full(n, x0)
    v = np.full(n, v0)
    min_radius = np.full(n, abs(v0) + abs(x0)**power)
    first_exit = np.full(n, np.inf)
    first_exit_radius = np.full(n, np.nan)
    done = np.zeros(n, dtype=bool)
    first_hit = np.full((len(thresholds), n), np.inf)
    capture_cost = np.full((len(thresholds), n), np.nan)
    base_proposals = resets = doubles = residuals = band_advances = 0
    iterations = 0
    max_acceptance = 0.0
    min_flight = math.inf
    while True:
        ix = np.flatnonzero((t < horizon) & (~done))
        if ix.size == 0:
            break
        iterations += 1
        if iterations > 2_000_000:
            raise RuntimeError("Exceeded event-iteration guard; no incomplete output accepted")
        oldt = t[ix].copy()
        oldx = x[ix].copy()
        oldv = v[ix].copy()
        q = oldv + b * np.sign(oldx) * abs(oldx)**power
        aq = abs(q)
        direction = np.sign(oldv)
        toward = q * oldv < 0
        # At an outward cap crossing, subtractive cancellation in q can put
        # the recomputed value a few ulps below cap.  Treat only that roundoff
        # strip as outward-active; the exact true rate still enforces |q|>=cap.
        inside = (aq < cap * (1 - 1e-11)) | (toward & (aq <= cap * (1 + 1e-11)))
        target_q = np.zeros(ix.size)
        rate_bound = np.zeros(ix.size)
        target_q[inside] = direction[inside] * cap
        away = (~inside) & (~toward)
        target_q[away] = 2 * q[away]
        rate_bound[away] = 2 * kappa * aq[away]**(-sigma)
        inward = (~inside) & toward
        lower_band = np.maximum(cap, aq[inward] / 2)
        target_q[inward] = np.sign(q[inward]) * lower_band
        rate_bound[inward] = 2 * kappa * lower_band**(-sigma)

        band_time = np.full(ix.size, np.inf)
        moving = oldv != 0
        phase_target = (target_q[moving] - oldv[moving]) / b
        target_x = np.sign(phase_target) * abs(phase_target)**(1 + sigma)
        band_time[moving] = (target_x - oldx[moving]) / oldv[moving]
        # A nonpositive boundary time beyond roundoff indicates a policy bug.
        if np.any(band_time[moving] < -1e-10):
            raise RuntimeError("Negative exact q-band crossing time")
        band_time[moving] = np.maximum(band_time[moving], 1e-15)
        base_time = np.full(ix.size, np.inf)
        active = rate_bound > 0
        base_time[active] = rng.exponential(1 / rate_bound[active])
        residual_time = (rng.exponential(1 / residual_rate, ix.size)
                         if residual_rate > 0 else np.full(ix.size, np.inf))
        remaining = horizon - oldt
        event = np.argmin(np.stack([remaining, band_time, base_time, residual_time]), axis=0)
        dt = np.minimum.reduce([remaining, band_time, base_time, residual_time])
        min_flight = min(min_flight, float(dt.min()))
        newx = oldx + oldv * dt

        # Exact continuous-flight radius minima and receiving-ball passages.
        crosses_zero = oldx * newx <= 0
        flight_absx_min = np.where(crosses_zero, 0, np.minimum(abs(oldx), abs(newx)))
        min_radius[ix] = np.minimum(min_radius[ix], abs(oldv) + flight_absx_min**power)
        outer_width = np.maximum(exit_radius - abs(oldv), 0)**(1 + sigma)
        exit_time = np.full(ix.size, np.inf)
        exit_time[(abs(oldv) >= exit_radius) | (abs(oldx) >= outer_width)] = 0
        pos = (oldv > 0) & (exit_time > 0)
        neg = (oldv < 0) & (exit_time > 0)
        exit_time[pos] = (outer_width[pos] - oldx[pos]) / oldv[pos]
        exit_time[neg] = (-outer_width[neg] - oldx[neg]) / oldv[neg]
        new_exit = np.isinf(first_exit[ix]) & (exit_time <= dt)
        first_exit[ix[new_exit]] = oldt[new_exit] + exit_time[new_exit]
        first_exit_radius[ix[new_exit]] = exit_radius
        for j, eps in enumerate(thresholds):
            width = np.maximum(eps - abs(oldv), 0)**(1 + sigma)
            ht = np.full(ix.size, np.inf)
            eligible = abs(oldv) < eps
            ht[eligible & (abs(oldx) <= width)] = 0
            left = eligible & (oldx > width) & (oldv < 0)
            right = eligible & (oldx < -width) & (oldv > 0)
            ht[left] = (oldx[left] - width[left]) / (-oldv[left])
            ht[right] = (-width[right] - oldx[right]) / oldv[right]
            hit = (np.isinf(first_hit[j, ix]) & (ht <= dt)
                   & (oldt + ht < first_exit[ix]))
            first_hit[j, ix[hit]] = oldt[hit] + ht[hit]
            capture_cost[j, ix[hit]] = eps
        x[ix] = newx
        t[ix] = oldt + dt
        t[ix[event == 0]] = horizon
        band_advances += int(np.count_nonzero(event == 1))

        ib = ix[event == 2]
        if ib.size:
            loc = np.flatnonzero(event == 2)
            qb = v[ib] + b * np.sign(x[ib]) * abs(x[ib])**power
            true_rate = np.where(abs(qb) >= cap, 2*kappa*abs(qb)**(-sigma), 0.0)
            acceptance = true_rate / rate_bound[loc]
            max_acceptance = max(max_acceptance, float(acceptance.max()))
            if np.any(acceptance > 1 + 1e-8):
                raise RuntimeError("Thinning upper bound violated")
            take = rng.random(ib.size) < np.minimum(acceptance, 1)
            signs = np.where(rng.random(ib.size) < 0.5, -1.0, 1.0)
            v[ib[take]] += signs[take] * qb[take]
            base_proposals += ib.size
            resets += int(np.count_nonzero(take & (signs < 0)))
            doubles += int(np.count_nonzero(take & (signs > 0)))
        ir = ix[event == 3]
        if ir.size:
            marks = residual_cutoff * rng.random(ir.size)**(-1/sigma)
            marks *= np.where(rng.random(ir.size) < 0.5, -1.0, 1.0)
            v[ir] += marks
            residuals += ir.size
        changed = ix[(event == 2) | (event == 3)]
        if changed.size:
            nowr = abs(v[changed]) + abs(x[changed])**power
            min_radius[changed] = np.minimum(min_radius[changed], nowr)
            new_exit = np.isinf(first_exit[changed]) & (nowr >= exit_radius)
            first_exit[changed[new_exit]] = t[changed[new_exit]]
            first_exit_radius[changed[new_exit]] = nowr[new_exit]
            for j, eps in enumerate(thresholds):
                hit = (np.isinf(first_hit[j, changed]) & (nowr <= eps)
                       & (t[changed] < first_exit[changed]))
                first_hit[j, changed[hit]] = t[changed[hit]]
                capture_cost[j, changed[hit]] = nowr[hit]
        if stopped:
            done |= np.isfinite(first_hit[-1]) | np.isfinite(first_exit)
        if not (np.isfinite(x).all() and np.isfinite(v).all()):
            raise RuntimeError("Nonfinite state; run rejected")

    terminal = abs(v) + abs(x)**power
    cost_radius = (np.where(np.isfinite(first_hit[-1]), capture_cost[-1],
                   np.where(np.isfinite(first_exit), first_exit_radius, terminal))
                   if stopped else terminal)
    captures = {}
    for j, eps in enumerate(thresholds):
        ok = np.isfinite(first_hit[j])
        captures[str(eps)] = {"before_exit_probability": stats(ok),
                             "mean_hit_time_given_hit": float(first_hit[j, ok].mean()) if ok.any() else None,
                             "count": int(ok.sum())}
    powers = sorted(set([min(0.05, sigma/4), min(0.1, sigma/3), min(0.25, sigma/2)]))
    return {"n": n, "sigma": sigma, "residual_cutoff": residual_cutoff,
            "feedback_cap": cap, "b": b, "horizon": horizon,
            "thresholds": thresholds, "exit_radius": exit_radius,
            "lower": lower, "upper": upper, "seed": seed, "infall": infall,
            "stopped_at_smallest_ball_or_exit": stopped,
            "initial_position": x0, "initial_velocity": v0,
            "initial_radius": abs(v0)+abs(x0)**power,
            "full_baseline_atom_rate_each": "lambda*2**sigma/sigma*abs(q)**(-sigma)",
            "residual_rate": residual_rate,
            "capture": captures,
            "stopped_costs" if stopped else "terminal_costs": {str(p): stats(cost_radius**p) for p in powers},
            "exit_probability": stats(np.isfinite(first_exit)),
            "minimum_radius_quantiles": {str(q): float(np.quantile(min_radius, q)) for q in [0,.01,.05,.1,.25,.5,.75,1]},
            "base_proposals": base_proposals, "resets": resets, "doublings": doubles,
            "residual_events": residuals,
            "residual_compensator_over_simulated_exposure": float(t.sum()*residual_rate),
            "unrestricted_horizon_residual_compensator": n*horizon*residual_rate,
            "band_advances": band_advances, "iterations": iterations,
            "max_thinning_acceptance": max_acceptance, "minimum_flight": min_flight,
            "started_utc": utc_begin, "finished_utc": datetime.now(timezone.utc).isoformat(),
            "elapsed_seconds": time.monotonic()-begin}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sigma", type=float, required=True)
    parser.add_argument("--delta", type=float, nargs="+", default=[.04])
    parser.add_argument("--cap", type=float, nargs="+", default=[.01,.002,.0004])
    parser.add_argument("--b", type=float, default=4)
    parser.add_argument("--n", type=int, default=2000)
    parser.add_argument("--horizon", type=float)
    parser.add_argument("--threshold", type=float, nargs="+", default=[.1,.05,.025,.0125])
    parser.add_argument("--generic", action="store_true")
    parser.add_argument("--stopped", action="store_true")
    parser.add_argument("--residual", type=float, default=1)
    parser.add_argument("--seed", type=int, default=25100800)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    if not (0 < args.sigma < 2 and args.b > 0 and args.n >= 2
            and args.residual >= 0 and all(c > 0 for c in args.cap)
            and all(d > 0 for d in args.delta)
            and all(x > 0 for x in args.threshold)
            and all(a > b for a,b in zip(args.threshold,args.threshold[1:]))):
        parser.error("Require valid positive parameters and strictly decreasing thresholds")
    horizon = args.horizon if args.horizon is not None else 2*(1+args.b)**(-args.sigma)/args.b
    results = []
    for delta in args.delta:
        for cap in args.cap:
            result = simulate(args.n,args.sigma,delta,cap,args.b,horizon,args.threshold,
                              4,1,1+args.residual,args.seed+len(results),not args.generic,args.stopped)
            results.append(result)
            Path(args.out).write_text(json.dumps({"argv": vars(args), "results": results}, indent=2)+"\n")
            print(json.dumps({k:result[k] for k in ["sigma","residual_cutoff","feedback_cap","capture","stopped_costs" if args.stopped else "terminal_costs","iterations","elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
