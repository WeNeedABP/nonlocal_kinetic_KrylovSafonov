#!/usr/bin/env python3
"""Explore other attraction basins of the common paired-row screening problem.

Freeze a prescribed multiscale/velocity-dependent initial field, optimize
the complete shared row, then release the initial field to its exact free
sign optimizer. This is a new numerical phase; prior artifacts are read
only. Achieved finite-grid values are not global or continuum certificates.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import time

import numpy as np

import challenge_adversarial_kinetic_oscillation as base

EXECUTED_CODE_SHA256 = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
EXPECTED_BASE_SHA256 = "4fab68db73170e806a4f3dfb7148493c49c2bf3bb06ed5b957d5a20f0bdb1caa"
assert base.EXECUTED_CODE_SHA256 == EXPECTED_BASE_SHA256


class BranchProbe(base.Probe):
    fixed_initial = None

    def objective(self, q, return_covector=False):
        rho = self.pullback(q)
        value = float(np.maximum(rho, 0).sum() if self.fixed_initial is None
                      else (rho*self.fixed_initial).sum())
        return (value, rho) if return_covector else value

    def value_gradient(self, q):
        value, rho0 = self.objective(q, return_covector=True)
        f0 = ((rho0 > 0).astype(float) if self.fixed_initial is None
              else self.fixed_initial.copy())
        fT, checkpoints = self.forward(q, f0, checkpoints=True)
        agreement = abs(value-float((self.terminal*fT).sum()))
        assert agreement < 2.e-11, agreement
        qq = self.expand(q)
        grad = np.zeros_like(qq)
        rho = self.terminal.copy()
        for b in reversed(range(self.blocks)):
            f = checkpoints[b]
            saved = []
            for _ in range(self.edges[b], self.edges[b+1]):
                f = self.transport(f)
                sub = []
                for _ in range(self.nsub):
                    sub.append(f)
                    f = self.collision(f, qq[b])
                saved.append(sub)
                f = self.transport(f)
            for sub in reversed(saved):
                rho = self.transport(rho, adjoint=True)
                for f in reversed(sub):
                    if self.accelerator is None:
                        grad[b] += self.ds*rho[None, :, :]*self.band_operator(f)
                    else:
                        self.accelerator.gradient(grad[b], f, rho, self.pair_weight, self.ds)
                    rho = self.collision_adjoint(rho, qq[b])
                rho = self.transport(rho, adjoint=True)
        return value, self.restrict_gradient(grad), dict(
            minimum_fT=float(fT.min()), maximum_fT=float(fT.max()),
            initial_covector_mass=float(rho0.sum()), dual_agreement_error=agreement,
            free_initial_objective=float(np.maximum(rho0, 0).sum())), f0, fT, rho0


PATTERNS = ("checker_2x2", "checker_4x3", "diagonal_1x2v",
            "sheared_2x1v", "multiscale", "random_spectral")


def initial_pattern(model, name, seed):
    xx = 2*np.pi*model.x[:, None]/model.xperiod
    vv = 2*np.pi*model.v[None, :]/(2*model.radius)
    if name == "checker_2x2":
        field = np.sin(2*xx+.21)*np.sin(2*vv+.37)
    elif name == "checker_4x3":
        field = np.sin(4*xx+.29)*np.sin(3*vv-.19)
    elif name == "diagonal_1x2v":
        field = np.sin(xx+2*vv+.17)
    elif name == "sheared_2x1v":
        field = np.sin(2*xx+vv-.23)
    elif name == "multiscale":
        field = np.sin(xx+.31)+.8*np.sin(3*xx-2*vv+.71)+.55*np.sin(7*xx+3*vv-.22)
    else:
        assert name == "random_spectral"
        rng = np.random.default_rng(seed)
        field = sum(rng.uniform(.5, 1.5)*np.cos(kx*xx+kv*vv+rng.uniform(0, 2*np.pi))
                    for kx, kv in ((1, 1), (2, -1), (3, 2), (5, -3), (7, 1)))
    return (field > 0).astype(float)


def patterned_row(model, seed):
    """One legal full-contrast source/time/mark seed, not a restricted family."""
    xx = 2*np.pi*model.x[None, None, :, None]/model.xperiod
    vv = 2*np.pi*model.v[None, None, None, :]/(2*model.radius)
    tt = np.arange(model.blocks)[:, None, None, None]/model.blocks
    bb = np.arange(model.nb)[None, :, None, None]/model.nb
    phase = .371*seed
    signal = (np.sin(2*xx+vv+2*np.pi*(tt+bb)+phase)
              +.55*np.cos(3*xx-2*vv+2*np.pi*(2*tt-3*bb)-phase))
    return np.ascontiguousarray(1+(model.contrast-1)*(signal > 0))


def geometry(model, rho, f0):
    free = float(np.maximum(rho, 0).sum())
    xcov = rho.sum(axis=1)
    vel_independent = float(np.maximum(xcov, 0).sum())
    half_scores = [float(xcov[(np.arange(model.nx//2)+j) % model.nx].sum())
                   for j in range(model.nx)]
    half = max(half_scores)
    spectral = np.abs(np.fft.fft2(f0-f0.mean()))**2
    top = np.argsort(spectral.ravel())[-10:][::-1]
    kx = np.fft.fftfreq(model.nx)*model.nx
    kv = np.fft.fftfreq(model.nv)*model.nv
    return dict(
        free_initial_objective=free,
        best_velocity_independent_objective=vel_independent,
        best_vertical_halfperiod_objective=half,
        best_vertical_halfperiod_start=int(np.argmax(half_scores)),
        relative_loss_velocity_independent=(free-vel_independent)/max(free, 1.e-300),
        relative_loss_vertical_halfperiod=(free-half)/max(free, 1.e-300),
        initial_field_mean=float(f0.mean()),
        velocity_dependence_fraction=float(np.mean(f0 != (f0.mean(axis=1)[:, None] > .5))),
        strongest_initial_fourier_modes=[dict(kx=int(round(kx[i//model.nv])),
            kv=int(round(kv[i % model.nv])), power=float(spectral.ravel()[i])) for i in top])


def optimize_phase(model, q, fixed_initial, output, phase, iterations, max_seconds,
                   seed, pattern, tolerance=1.e-8):
    model.fixed_initial = fixed_initial
    began = time.monotonic()
    history = []
    last_save = -np.inf
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)

    def save(final):
        result = dict(metadata=model.metadata(), pattern=pattern, phase=phase, seed=seed,
            fixed_initial=bool(fixed_initial is not None), history=history,
            elapsed_seconds=time.monotonic()-began, forward_adjoint_calls=model.calls,
            optimization="fixed-pattern row ascent, then exact free-initial sign release; nonconvex Frank-Wolfe/Armijo",
            code_sha256=EXECUTED_CODE_SHA256, base_code_sha256=base.EXECUTED_CODE_SHA256,
            numpy_version=np.__version__, precision="float64", final=bool(final),
            control_sha256=hashlib.sha256(q.tobytes()).hexdigest(),
            initial_field_sha256=hashlib.sha256(f0.tobytes()).hexdigest(),
            geometry=geometry(model, rho0, f0),
            control_statistics=dict(minimum=float(q.min()), maximum=float(q.max()),
                mean=float(q.mean()), std=float(q.std()),
                near_lower_fraction=float(np.mean(q < 1+1.e-3*(model.contrast-1))),
                near_upper_fraction=float(np.mean(q > model.contrast-1.e-3*(model.contrast-1)))))
        output.write_text(json.dumps(result, indent=2)+"\n")
        np.savez_compressed(output.with_suffix(".npz"), q=q, f0=f0, fT=fT, rho0=rho0,
                            x=model.x, v=model.v)

    with output.with_suffix(".jsonl").open("w") as stream:
        for it in range(iterations+1):
            value, grad, metrics, f0, fT, rho0 = model.value_gradient(q)
            direction = np.where(grad > 0, model.contrast, 1.)-q
            gap = float((grad*direction).sum())
            item = dict(iteration=it, objective=value, frank_wolfe_gap=gap,
                        elapsed_seconds=time.monotonic()-began, **metrics)
            history.append(item)
            if it % 10 == 0:
                print(json.dumps(dict(pattern=pattern, phase=phase, **item)), flush=True)
            if time.monotonic()-last_save > 45:
                save(False)
                last_save = time.monotonic()
            if it == iterations or gap < tolerance or time.monotonic()-began > max_seconds:
                item["stop_reason"] = ("iterations" if it == iterations else
                    "small_directional_gap" if gap < tolerance else "runtime_budget")
                stream.write(json.dumps(item)+"\n"); stream.flush()
                break
            step = min(.5, 2./(it+2.))
            accepted = False
            for attempt in range(14):
                trial = q+step*direction
                trial_value = model.objective(trial)
                if trial_value >= value+1.e-4*step*gap-1.e-13:
                    q = trial; accepted = True; break
                step *= .5
            item["accepted_step"] = step if accepted else 0.
            item["line_search_attempts"] = attempt+1
            stream.write(json.dumps(item)+"\n"); stream.flush()
            if not accepted:
                item["stop_reason"] = "line_search_failed"
                break
        save(True)
    print(json.dumps(dict(pattern=pattern, phase=phase, final_objective=history[-1]["objective"],
        elapsed_seconds=time.monotonic()-began, saved=str(output))), flush=True)
    return q, json.loads(output.read_text())


def verify(output):
    kwargs = dict(nx=12, nv=16, contrast=3., steps=12, blocks=3, horizon=.3,
                  mark_mode="paired", paired_engine="native")
    model = BranchProbe(**kwargs)
    q = model.control("random", seed=9241)
    f0 = initial_pattern(model, "multiscale", 9242)
    model.fixed_initial = f0
    value, grad, metrics, *_ = model.value_gradient(q)
    direction = np.random.default_rng(9243).normal(size=q.shape)
    direction /= np.max(np.abs(direction))
    predicted = float((grad*direction).sum())
    checks = []
    for eps in (1.e-3, 1.e-4, 1.e-5):
        finite = (model.objective(q+eps*direction)-model.objective(q-eps*direction))/(2*eps)
        checks.append(dict(epsilon=eps, predicted=predicted, observed=finite,
                           absolute_error=abs(predicted-finite)))
    assert min(item["absolute_error"] for item in checks) < 1.e-8, checks
    model.fixed_initial = None
    free, gg, *_ = model.value_gradient(q)
    reference = base.Probe(**kwargs)
    base_free, base_grad, *_ = reference.value_gradient(q)
    comparison = dict(value_error=abs(free-base_free), gradient_error=float(np.max(np.abs(gg-base_grad))))
    assert max(comparison.values()) < 1.e-12, comparison
    result = dict(fixed_objective=value, metrics=metrics, directional_checks=checks,
        free_release_comparison=comparison, code_sha256=EXECUTED_CODE_SHA256,
        base_code_sha256=base.EXECUTED_CODE_SHA256, metadata=model.metadata())
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result), flush=True)


def main(args):
    if args.verify:
        return verify(args.output)
    patterns = PATTERNS if args.pattern == "all" else (args.pattern,)
    batch_began = time.monotonic()
    batch = []
    for ix, pattern in enumerate(patterns):
        seed = args.seed+ix
        model = BranchProbe(nx=args.nx, nv=args.nv, contrast=args.contrast,
            steps=args.steps, blocks=args.blocks, cfl=args.cfl, mark_mode="paired", paired_engine="native")
        q = patterned_row(model, seed)
        f0 = initial_pattern(model, pattern, seed)
        model.fixed_initial = f0
        complemented = model.objective(q) < 0
        if complemented:
            f0 = 1-f0
        prefix = Path(args.output)
        fixed_file = prefix.with_name(prefix.name+"_"+pattern+"_fixed.json")
        free_file = prefix.with_name(prefix.name+"_"+pattern+"_released.json")
        q, fixed = optimize_phase(model, q, f0, fixed_file, "fixed_pattern",
            args.fixed_iterations, args.fixed_seconds, seed, pattern)
        q, released = optimize_phase(model, q, None, free_file, "free_release",
            args.free_iterations, args.free_seconds, seed, pattern)
        batch.append(dict(pattern=pattern, seed=seed, initial_complemented=bool(complemented),
            fixed_artifact=str(fixed_file), released_artifact=str(free_file),
            fixed_objective=fixed["history"][-1]["objective"],
            free_objective_before_release=fixed["geometry"]["free_initial_objective"],
            released_objective=released["history"][-1]["objective"],
            fixed_geometry=fixed["geometry"], released_geometry=released["geometry"]))
        prefix.with_name(prefix.name+"_batch.json").write_text(json.dumps(dict(
            code_sha256=EXECUTED_CODE_SHA256, base_code_sha256=base.EXECUTED_CODE_SHA256,
            elapsed_seconds=time.monotonic()-batch_began, configuration=vars(args), runs=batch,
            final=(ix == len(patterns)-1)), indent=2)+"\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--nx", type=int, default=32)
    parser.add_argument("--nv", type=int, default=64)
    parser.add_argument("--steps", type=int, default=128)
    parser.add_argument("--blocks", type=int, default=32)
    parser.add_argument("--contrast", type=float, default=10.)
    parser.add_argument("--cfl", type=float, default=.7)
    parser.add_argument("--pattern", choices=("all",)+PATTERNS, default="all")
    parser.add_argument("--seed", type=int, default=6000)
    parser.add_argument("--fixed-iterations", type=int, default=300)
    parser.add_argument("--free-iterations", type=int, default=300)
    parser.add_argument("--fixed-seconds", type=float, default=180.)
    parser.add_argument("--free-seconds", type=float, default=180.)
    parser.add_argument("--output", required=True)
    main(parser.parse_args())
