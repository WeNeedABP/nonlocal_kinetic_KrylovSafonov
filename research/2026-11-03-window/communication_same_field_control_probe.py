#!/usr/bin/env python3
"""Same-field finite-grid kinetic total-variation control probe.

This is an explicitly finite, periodic, cutoff Markov model, not the
original full-space stable process and not a proof of its regularity.
Both initial colors use exactly the same state/time/shell coefficient.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import time
import numpy as np


def make_model(nx, nv, sigma, contrast, horizon, lx=4.0, lv=8.0):
    assert nv % 2 == 1 and nx % 2 == 0
    dx, dv = lx / nx, lv / nv
    vel = (np.arange(nv) - nv // 2) * dv
    offsets = np.arange(1, nv // 2 + 1)
    cs = sigma * 2 ** (sigma - 1) * math.gamma((1 + sigma) / 2)
    cs /= math.sqrt(math.pi) * math.gamma(1 - sigma / 2)
    weights = cs * dv * (offsets * dv) ** (-1 - sigma)
    bands = []
    edge = 1
    while edge <= nv // 2:
        keep = (offsets >= edge) & (offsets < 2 * edge)
        bands.append((offsets[keep], weights[keep]))
        edge *= 2
    qmax = float(2 * contrast * weights.sum() + np.max(np.abs(vel)) / dx)
    nt = math.ceil(2.0 * horizon * qmax)
    dt = horizon / nt
    return dict(nx=nx, nv=nv, sigma=sigma, contrast=contrast, horizon=horizon,
                lx=lx, lv=lv, dx=dx, dv=dv, vel=vel, bands=bands,
                nt=nt, dt=dt, qmax=qmax)


def jump_band(u, band):
    offsets, weights = band
    out = np.zeros_like(u)
    for m, c in zip(offsets, weights):
        out += c * (np.roll(u, int(m), axis=1)
                    + np.roll(u, -int(m), axis=1) - 2 * u)
    return out


def adv_forward(u, m):
    pos = m["vel"] >= 0
    rate = np.abs(m["vel"]) / m["dx"]
    return rate * (np.where(pos[None, :], np.roll(u, 1, axis=0),
                           np.roll(u, -1, axis=0)) - u)


def adv_backward(u, m):
    pos = m["vel"] >= 0
    rate = np.abs(m["vel"]) / m["dx"]
    return rate * (np.where(pos[None, :], np.roll(u, -1, axis=0),
                           np.roll(u, 1, axis=0)) - u)


def evolve(initial, controls, m, history=False):
    u = np.array(initial, dtype=np.float64, copy=True)
    hist = np.empty((m["nt"] + 1, m["nx"], m["nv"])) if history else None
    if history:
        hist[0] = u
    for n in range(m["nt"]):
        rhs = adv_forward(u, m)
        for j, band in enumerate(m["bands"]):
            rhs += jump_band(controls[n, j] * u, band)
        u = u + m["dt"] * rhs
        if history:
            hist[n + 1] = u
    return (u, hist) if history else u


def objective(controls, g0, m, history=False):
    if history:
        end, hist = evolve(g0, controls, m, True)
        return float(0.5 * np.abs(end).sum()), hist
    end = evolve(g0, controls, m)
    return float(0.5 * np.abs(end).sum())


def gradient(controls, hist, m):
    back = 0.5 * np.sign(hist[-1])
    grad = np.empty_like(controls)
    for n in range(m["nt"] - 1, -1, -1):
        rhs = adv_backward(back, m)
        for j, band in enumerate(m["bands"]):
            lb = jump_band(back, band)
            grad[n, j] = m["dt"] * hist[n] * lb
            rhs += controls[n, j] * lb
        back = back + m["dt"] * rhs
    return grad, back


def run(args):
    m = make_model(args.nx, args.nv, args.sigma, args.contrast, args.horizon)
    nb = len(m["bands"])
    shape = (m["nt"], nb, m["nx"], m["nv"])
    # Two distinct physical cells at zero velocity; default separation 1/2.
    cells = max(1, round(args.separation / m["dx"]))
    assert cells < m["nx"] // 2
    left = m["nx"] // 2 - cells // 2
    right = left + cells
    p0, p1 = np.zeros((m["nx"], m["nv"])), np.zeros((m["nx"], m["nv"]))
    p0[left, m["nv"] // 2] = 1.0
    p1[right, m["nv"] // 2] = 1.0
    g0 = p0 - p1
    base = np.ones(shape, dtype=np.float64)
    high = np.full(shape, args.contrast, dtype=np.float64)
    baseline_tv = objective(base, g0, m)
    high_tv = objective(high, g0, m)
    controls = base.copy()
    curve = [baseline_tv]
    step_curve = []
    start = time.monotonic()

    # One independent signed-direction finite-difference/duality check.
    mid = np.full(shape, (1 + args.contrast) / 2, dtype=np.float64)
    mid_tv, mid_hist = objective(mid, g0, m, True)
    mid_grad, mid_back = gradient(mid, mid_hist, m)
    rng = np.random.default_rng(20261103)
    direction = rng.standard_normal(shape)
    direction /= np.max(np.abs(direction))
    eps = 1e-5
    fd = (objective(mid + eps * direction, g0, m)
          - objective(mid - eps * direction, g0, m)) / (2 * eps)
    predicted = float(np.sum(mid_grad * direction))
    adjoint_duality_error = abs(float(np.sum(g0 * mid_back)) - mid_tv)
    del mid, mid_hist, mid_grad, mid_back, direction

    for iteration in range(args.iterations):
        old, hist = objective(controls, g0, m, True)
        grad, _ = gradient(controls, hist, m)
        endpoint = np.where(grad > 0, args.contrast, 1.0)
        endpoint[grad == 0] = controls[grad == 0]
        accepted = False
        for step in (0.5, 0.25, 0.125, 0.0625, 0.03125, 0.015625):
            candidate = controls + step * (endpoint - controls)
            new = objective(candidate, g0, m)
            if new > old + 1e-11:
                controls = candidate
                curve.append(new)
                step_curve.append(step)
                accepted = True
                break
        if not accepted:
            break
        if iteration % 5 == 0:
            print(json.dumps(dict(iteration=iteration + 1, tv=curve[-1],
                                  elapsed_seconds=time.monotonic() - start)), flush=True)
    end0, end1 = evolve(p0, controls, m), evolve(p1, controls, m)
    overlap = float(np.minimum(end0, end1).sum())
    band_summaries = []
    for j, band in enumerate(m["bands"]):
        a = controls[:, j]
        band_summaries.append(dict(offsets=band[0].tolist(), min=float(a.min()),
                                   max=float(a.max()), mean=float(a.mean()),
                                   fraction_above_mid=float(np.mean(a > (1 + args.contrast) / 2))))
    result = dict(
        statement="Finite periodic cutoff Markov diagnostic; no full-row or continuum conclusion.",
        common_field=True,
        numerical_model=dict(nx=args.nx, nv=args.nv, sigma=args.sigma,
                             lower=1.0, upper=args.contrast, horizon=args.horizon,
                             lx=m["lx"], lv=m["lv"], dx=m["dx"], dv=m["dv"],
                             nt=m["nt"], dt=m["dt"], euler_max_exit_probability=m["dt"] * m["qmax"],
                             start_x=[(left - m["nx"] // 2) * m["dx"],
                                      (right - m["nx"] // 2) * m["dx"]],
                             start_v=0.0,
                             streaming="positive upwind generator, periodic x",
                             velocity="periodic finite velocity grid, dyadic shell rows; unresolved small and outside marks omitted"),
        baseline_tv=baseline_tv, constant_high_tv=high_tv,
        optimized_tv=float(0.5 * np.abs(end0 - end1).sum()),
        optimized_common_mass=overlap, objective_curve=curve,
        accepted_steps=step_curve, band_summaries=band_summaries,
        checks=dict(mass0=float(end0.sum()), mass1=float(end1.sum()),
                    min_probability0=float(end0.min()), min_probability1=float(end1.min()),
                    common_mass_plus_tv=overlap + float(0.5 * np.abs(end0 - end1).sum()),
                    gradient_finite_difference=fd, gradient_prediction=predicted,
                    gradient_absolute_error=abs(fd - predicted),
                    adjoint_duality_error=adjoint_duality_error),
        elapsed_seconds=time.monotonic() - start,
        code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    )
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("baseline_tv", "constant_high_tv", "optimized_tv",
                                          "optimized_common_mass", "checks", "elapsed_seconds")}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--nx", type=int, default=32)
    parser.add_argument("--nv", type=int, default=33)
    parser.add_argument("--sigma", type=float, default=1.0)
    parser.add_argument("--contrast", type=float, default=4.0)
    parser.add_argument("--horizon", type=float, default=1.0)
    parser.add_argument("--separation", type=float, default=0.5)
    parser.add_argument("--iterations", type=int, default=20)
    parser.add_argument("--output", required=True)
    run(parser.parse_args())
