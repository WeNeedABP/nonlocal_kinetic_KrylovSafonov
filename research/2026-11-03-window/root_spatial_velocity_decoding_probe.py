#!/usr/bin/env python3
"""Finite-grid probe of persistent spatial decoding of current velocity.

Uses the already audited finite periodic cutoff model from the same-field
probe. The objective is the explained variance of bounded circular velocity
features from current position, with unconditional velocity bias subtracted.
This is a finite local optimization, never a continuum/graph certificate.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from communication_same_field_control_probe import make_model, jump_band, adv_backward, evolve


def feature_statistics(p, features, need_gradient=False):
    rho = p.sum(axis=1)
    denom = np.maximum(rho, 1e-300)
    scores, risks, marginal_variances = [], [], []
    grad = np.zeros_like(p)
    for psi in features:
        m = p @ psi
        b = m / denom
        global_mean = m.sum()
        predictability = float(np.sum(np.abs(m)**2 / denom))
        bias = float(abs(global_mean)**2)
        scores.append(predictability - bias)
        risks.append(1.0 - predictability)
        marginal_variances.append(1.0 - bias)
        if need_gradient:
            grad += (2.0 * np.real(np.conj(b)[:, None] * psi[None, :])
                     - np.abs(b)[:, None]**2
                     - 2.0 * np.real(np.conj(global_mean) * psi[None, :]))
    grad /= len(features)
    return float(np.mean(scores)), grad, {
        "explained_by_position": float(np.mean(scores)),
        "conditional_risk": float(np.mean(risks)),
        "marginal_feature_variance": float(np.mean(marginal_variances)),
        "per_feature_explained": scores,
        "per_feature_risk": risks,
    }


def weights_for_model(m, objective_kind, buffer):
    w = np.zeros(m["nt"] + 1)
    if objective_kind == "terminal":
        w[-1] = 1.0
    else:
        t = np.arange(m["nt"]) * m["dt"]
        selected = t >= buffer
        if not np.any(selected):
            raise ValueError("empty observation interval")
        w[:-1][selected] = 1.0 / np.count_nonzero(selected)
    return w


def objective(a, initial, m, features, weights, keep=False):
    end, hist = evolve(initial, a, m, True)
    value = 0.0
    for n in np.flatnonzero(weights):
        value += weights[n] * feature_statistics(hist[n], features)[0]
    return (value, hist) if keep else value


def gradient(a, hist, m, features, weights):
    back = weights[-1] * feature_statistics(hist[-1], features, True)[1]
    grad = np.empty_like(a)
    for n in range(m["nt"] - 1, -1, -1):
        rhs = adv_backward(back, m)
        for j, band in enumerate(m["bands"]):
            lb = jump_band(back, band)
            grad[n, j] = m["dt"] * hist[n] * lb
            rhs += a[n, j] * lb
        back = back + m["dt"] * rhs
        if weights[n]:
            back += weights[n] * feature_statistics(hist[n], features, True)[1]
    return grad, back


def run(args):
    m = make_model(args.nx, args.nv, args.sigma, args.contrast,
                   args.horizon, args.lx, args.lv)
    features = np.array([np.exp(2j * np.pi * h * m["vel"] / m["lv"])
                         for h in range(1, args.features + 1)])
    weights = weights_for_model(m, args.objective, args.buffer)
    initial = np.full((m["nx"], m["nv"]), 1.0 / (m["nx"] * m["nv"]))
    shape = (m["nt"], len(m["bands"]), m["nx"], m["nv"])
    x = (np.arange(m["nx"]) - m["nx"] // 2) * m["dx"]
    t = np.arange(m["nt"]) * m["dt"]
    rng = np.random.default_rng(args.seed)
    phase = (2*np.pi*args.mode/m["lx"] *
             (x[None, :, None] + (args.horizon-t)[:, None, None] *
              m["vel"][None, None, :])
             - 2*np.pi*m["vel"][None, None, :]/m["lv"])
    center = (1.0 + args.contrast) / 2
    amplitude = (args.contrast - 1.0) / 5
    a = np.broadcast_to(center + amplitude*np.cos(phase)[:, None, :, :], shape).copy()
    a += 0.02 * (args.contrast - 1.0) * rng.uniform(-1, 1, size=shape)
    a = np.clip(a, 1.0, args.contrast)
    started = time.monotonic()

    # Smooth perspective objective: an independent central directional check.
    initial_value, hist = objective(a, initial, m, features, weights, True)
    grad, _ = gradient(a, hist, m, features, weights)
    direction = rng.standard_normal(shape)
    direction /= np.max(np.abs(direction))
    eps = 1e-5
    finite_difference = (objective(a+eps*direction, initial, m, features, weights)
                         - objective(a-eps*direction, initial, m, features, weights))/(2*eps)
    prediction = float(np.sum(grad*direction))
    del direction, hist, grad
    curve, steps = [initial_value], []
    for iteration in range(args.iterations):
        old, hist = objective(a, initial, m, features, weights, True)
        grad, _ = gradient(a, hist, m, features, weights)
        endpoint = np.where(grad > 0, args.contrast, 1.0)
        endpoint[grad == 0] = a[grad == 0]
        accepted = False
        for step in (0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625):
            candidate = a + step*(endpoint-a)
            new = objective(candidate, initial, m, features, weights)
            if new > old + 1e-12:
                a = candidate
                curve.append(new)
                steps.append(step)
                accepted = True
                break
        if iteration % 5 == 0 or not accepted:
            print(json.dumps({"iteration": iteration+1, "objective": curve[-1],
                              "elapsed_seconds": time.monotonic()-started}), flush=True)
        if not accepted:
            break

    final_value, hist = objective(a, initial, m, features, weights, True)
    all_stats = [feature_statistics(p, features)[2] for p in hist]
    stride = max(1, m["nt"] // 40)
    sampled = [dict(time=n*m["dt"], **all_stats[n])
               for n in sorted(set(range(0, m["nt"]+1, stride)) | {m["nt"]})]
    window_ids = np.flatnonzero(np.arange(m["nt"]+1)*m["dt"] >= args.buffer)
    time_score = float(np.mean([all_stats[n]["explained_by_position"] for n in window_ids]))
    time_risk = float(np.mean([all_stats[n]["conditional_risk"] for n in window_ids]))
    baseline = np.ones(shape)
    baseline_value = objective(baseline, initial, m, features, weights)
    result = {
        "statement": "Finite periodic cutoff Markov local optimization; no continuum or graph conclusion.",
        "objective": args.objective,
        "features": args.features,
        "initial_law": "Uniform probability on the finite periodic phase grid.",
        "numerical_model": {
            "nx": args.nx, "nv": args.nv, "sigma": args.sigma,
            "lower": 1.0, "upper": args.contrast, "horizon": args.horizon,
            "buffer": args.buffer, "lx": args.lx, "lv": args.lv,
            "dx": m["dx"], "dv": m["dv"], "nt": m["nt"], "dt": m["dt"],
            "euler_max_exit_probability": m["dt"]*m["qmax"],
            "streaming": "positive upwind generator, periodic position",
            "velocity": "periodic finite velocity grid; dyadic symmetric increment bands",
            "omissions": "unresolved small marks and all outside velocity-grid marks",
        },
        "seed": args.seed, "seed_spatial_mode": args.mode,
        "baseline_objective": baseline_value,
        "optimized_objective": final_value,
        "objective_curve": curve, "accepted_steps": steps,
        "terminal": all_stats[-1],
        "buffer_sample_average_explained": time_score,
        "buffer_sample_average_conditional_risk": time_risk,
        "sampled_time_statistics": sampled,
        "control_band_means": [float(a[:, j].mean()) for j in range(len(m["bands"]))],
        "checks": {
            "max_mass_error_over_time": float(np.max(np.abs(hist.sum(axis=(1,2))-1))),
            "minimum_probability": float(hist.min()),
            "max_identity_error": max(abs(s["explained_by_position"]+
                s["conditional_risk"]-s["marginal_feature_variance"]) for s in all_stats),
            "gradient_finite_difference": finite_difference,
            "gradient_prediction": prediction,
            "gradient_absolute_error": abs(finite_difference-prediction),
            "control_min": float(a.min()), "control_max": float(a.max()),
        },
        "elapsed_seconds": time.monotonic()-started,
        "control_sha256": hashlib.sha256(a.tobytes()).hexdigest(),
        "code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "model_code_sha256": hashlib.sha256(Path(__file__).with_name(
            "communication_same_field_control_probe.py").read_bytes()).hexdigest(),
    }
    Path(args.output).write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k:result[k] for k in ("optimized_objective","terminal",
                    "buffer_sample_average_conditional_risk","checks","elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--nx", type=int, default=32)
    parser.add_argument("--nv", type=int, default=33)
    parser.add_argument("--sigma", type=float, default=1.0)
    parser.add_argument("--contrast", type=float, default=16.0)
    parser.add_argument("--horizon", type=float, default=1.0)
    parser.add_argument("--buffer", type=float, default=0.5)
    parser.add_argument("--lx", type=float, default=4.0)
    parser.add_argument("--lv", type=float, default=8.0)
    parser.add_argument("--objective", choices=("terminal","time_average"), default="time_average")
    parser.add_argument("--features", type=int, default=2)
    parser.add_argument("--iterations", type=int, default=30)
    parser.add_argument("--mode", type=int, default=2)
    parser.add_argument("--seed", type=int, default=20261103)
    parser.add_argument("--output", required=True)
    run(parser.parse_args())
