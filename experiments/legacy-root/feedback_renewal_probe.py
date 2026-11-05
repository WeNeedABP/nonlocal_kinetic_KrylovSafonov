"""Exact finite-proposal feedback coupling diagnostic in d=1.

The difference has full common lambda-stable small noise below delta, which
cancels identically and need not be sampled.  Above delta, coordinate one has
lambda nu and coordinate two has Lambda nu.  A truncated-overlap baseline
coupling sends q=Vdiff+b sign(Xdiff)|Xdiff|^(1/(1+sigma)) to 0 or 2q.
Baseline proposals synchronize when |q|<cap.  All marginal jump rates are
exact; no Euler time step is used.  Different constant marginals are a toy
for pre-coalescence behavior, not a same-kernel Holder counterexample.
"""
from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import gamma as gammafn


def psi(delta, sigma, xi=1.0):
    full = math.pi * abs(xi) ** sigma / (gammafn(1 + sigma) * math.sin(math.pi * sigma / 2))
    missing = 2 * quad(lambda w: 2 * math.sin(xi * w / 2) ** 2 * w ** (-1 - sigma),
                       0, delta, epsabs=1e-11)[0]
    return full - missing


def mean_se(a):
    return {"mean": float(np.mean(a)), "standard_error": float(np.std(a, ddof=1) / math.sqrt(len(a)))}


def simulate(n, sigma, delta, cap, b, horizon, threshold, radius, lower, upper, seed, infall=False):
    rng = np.random.default_rng(seed)
    start = time.monotonic()
    power = 1 / (1 + sigma)
    rate = 2 * upper / sigma * delta ** (-sigma)
    t = np.zeros(n)
    x0 = (1 / (1 + b)) ** (1 + sigma) if infall else 1.0
    v0 = -b / (1 + b) if infall else 0.0
    x = np.full(n, x0)
    v1 = np.full(n, v0 / 2)
    v2 = np.full(n, -v0 / 2)
    first_hit = np.full(n, np.nan)
    first_exit = np.full(n, np.nan)
    stopped_radius = np.full(n, np.nan)
    events = 0
    baseline_events = 0
    resets = 0
    doubles = 0
    max_probability_sum = 0.0
    iterations = 0
    while True:
        inds = np.flatnonzero(t < horizon)
        if not len(inds):
            break
        iterations += 1
        oldt = t[inds]
        y = x[inds]
        v = v1[inds] - v2[inds]
        wait = rng.exponential(1 / rate, size=len(inds))
        dt = np.minimum(wait, horizon - oldt)
        # Exact first passage of the piecewise affine position during this flight.
        undecided = np.isnan(stopped_radius[inds])
        hit_time = np.full(len(inds), np.inf)
        exit_time = np.full(len(inds), np.inf)
        eligible = np.abs(v) < threshold
        hwidth = np.maximum(threshold - np.abs(v), 0) ** (1 / power)
        hit_time[eligible & (np.abs(y) <= hwidth)] = 0
        left = eligible & (y > hwidth) & (v < 0)
        right = eligible & (y < -hwidth) & (v > 0)
        hit_time[left] = (y[left] - hwidth[left]) / (-v[left])
        hit_time[right] = (-hwidth[right] - y[right]) / v[right]
        owidth = np.maximum(radius - np.abs(v), 0) ** (1 / power)
        exit_time[(np.abs(v) >= radius) | (np.abs(y) >= owidth)] = 0
        plus = (v > 0) & (exit_time > 0)
        minus = (v < 0) & (exit_time > 0)
        exit_time[plus] = (owidth[plus] - y[plus]) / v[plus]
        exit_time[minus] = (-owidth[minus] - y[minus]) / v[minus]
        hit = undecided & (hit_time <= dt) & (hit_time <= exit_time)
        leave = undecided & (exit_time <= dt) & (exit_time < hit_time)
        first_hit[inds[hit]] = oldt[hit] + hit_time[hit]
        first_exit[inds[leave]] = oldt[leave] + exit_time[leave]
        stopped_radius[inds[hit]] = threshold
        stopped_radius[inds[leave]] = radius
        x[inds] = y + v * dt
        t[inds] = oldt + dt
        occurring = wait < horizon - oldt
        ev = inds[occurring]
        if not len(ev):
            continue
        events += len(ev)
        w = delta * rng.random(len(ev)) ** (-1 / sigma)
        w *= rng.choice(np.array([-1.0, 1.0]), size=len(ev))
        base = rng.random(len(ev)) < lower / upper
        ib = ev[base]
        wb = w[base]
        baseline_events += len(ib)
        if len(ib):
            difference = v1[ib] - v2[ib]
            q = difference + b * np.sign(x[ib]) * abs(x[ib]) ** power
            wp, wm = wb + q, wb - q
            enabled = abs(q) >= cap
            pp, pm = np.zeros(len(ib)), np.zeros(len(ib))
            okp = enabled & (abs(wp) >= delta)
            okm = enabled & (abs(wm) >= delta)
            pp[okp] = 0.5 * np.minimum(1, (abs(wb[okp]) / abs(wp[okp])) ** (1 + sigma))
            pm[okm] = 0.5 * np.minimum(1, (abs(wb[okm]) / abs(wm[okm])) ** (1 + sigma))
            max_probability_sum = max(max_probability_sum, float(np.max(pp + pm)))
            mark = rng.random(len(ib))
            reset = mark < pp
            double = (mark >= pp) & (mark < pp + pm)
            second = wb + q * reset - q * double
            v1[ib] += wb
            v2[ib] += second
            resets += int(reset.sum())
            doubles += int(double.sum())
        v2[ev[~base]] += w[~base]
        r = abs(v1[ev] - v2[ev]) + abs(x[ev]) ** power
        undecided = np.isnan(stopped_radius[ev])
        hit = undecided & (r <= threshold)
        leave = undecided & (r >= radius)
        first_hit[ev[hit]] = t[ev[hit]]
        first_exit[ev[leave]] = t[ev[leave]]
        stopped_radius[ev[hit | leave]] = r[hit | leave]
    terminal_radius = abs(v1 - v2) + abs(x) ** power
    stopped_radius[np.isnan(stopped_radius)] = terminal_radius[np.isnan(stopped_radius)]
    capture = np.isfinite(first_hit)
    marginal_checks = {}
    ps = psi(delta, sigma)
    for label, v, coefficient in [("first", v1-v0/2, lower), ("second", v2+v0/2, upper)]:
        empirical = mean_se(np.cos(v))
        expected = math.exp(-coefficient * horizon * ps)
        empirical["expected_large_jump_characteristic"] = expected
        empirical["z_score"] = (empirical["mean"] - expected) / empirical["standard_error"]
        marginal_checks[label] = empirical
    powers = [min(0.05, sigma / 4), min(0.1, sigma / 3), min(0.25, sigma / 2)]
    costs = {}
    for gamma in sorted(set(powers)):
        costs[str(gamma)] = {
            "terminal_radius_power": mean_se(terminal_radius ** gamma),
            "stopped_radius_power": mean_se(stopped_radius ** gamma),
            "stopped_cost_with_ball_capture_set_to_zero": mean_se(np.where(capture, 0, stopped_radius ** gamma)),
        }
    return {"n": n, "sigma": sigma, "delta": delta, "cap": cap, "b": b,
            "initial_position_difference": x0, "initial_velocity_difference": v0,
            "initial_kinetic_radius": abs(v0) + abs(x0) ** power, "infall": infall,
            "horizon": horizon, "threshold": threshold, "exit_radius": radius,
            "lower": lower, "upper": upper, "seed": seed,
            "capture_before_exit": mean_se(capture.astype(float)),
            "exit_before_capture": mean_se(np.isfinite(first_exit).astype(float)),
            "mean_capture_time_given_capture": float(np.nanmean(first_hit)) if capture.any() else None,
            "costs": costs, "marginal_checks": marginal_checks,
            "events": events, "baseline_events": baseline_events,
            "reset_events": resets, "doubling_events": doubles,
            "max_branch_probability_sum": max_probability_sum,
            "iterations": iterations, "elapsed_seconds": time.monotonic() - start}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sigma", type=float, required=True)
    parser.add_argument("--delta", type=float, nargs="+", default=[0.08, 0.04, 0.02])
    parser.add_argument("--b", type=float, nargs="+", default=[0.25, 1, 4])
    parser.add_argument("--n", type=int, default=10000)
    parser.add_argument("--horizon", type=float, default=2)
    parser.add_argument("--threshold", type=float, default=0.1)
    parser.add_argument("--cap-factor", type=float, default=1)
    parser.add_argument("--infall", action="store_true")
    parser.add_argument("--flight-factor", type=float, default=None)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    results = []
    for delta in args.delta:
        for b in args.b:
            horizon = args.horizon if args.flight_factor is None else args.flight_factor * (1 + b) ** (-args.sigma) / b
            result = simulate(args.n, args.sigma, delta, delta * args.cap_factor, b,
                              horizon, args.threshold, 4, 1, 2, 7121600 + len(results), args.infall)
            results.append(result)
            Path(args.out).write_text(json.dumps({"scope": __doc__, "results": results}, indent=2) + "\n")
            print(json.dumps({"sigma": args.sigma, "delta": delta, "b": b,
                              "capture": result["capture_before_exit"],
                              "zeroed_cost_005": result["costs"]["0.05"]["stopped_cost_with_ball_capture_set_to_zero"],
                              "marginal_z": {k: v["z_score"] for k, v in result["marginal_checks"].items()},
                              "elapsed_seconds": result["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
