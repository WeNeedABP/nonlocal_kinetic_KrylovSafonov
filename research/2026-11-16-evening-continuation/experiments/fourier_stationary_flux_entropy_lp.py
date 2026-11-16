#!/usr/bin/env python3
"""Finite even-row stationary flux LP; a diagnostic, not a continuum theorem.

The state space is Z/NZ. For each dyadic distance band k, flux a[i,k]
equals rho[i] q[i,k]. Constraints are linear:
    sum_k L_k a[:,k] = 0,
    low*rho[i] <= a[i,k] <= rho[i],
    sum_i rho[i] = 1.
The reference jump weights are cell integrals of the periodized stable
Levy density, evaluated by 20-point Gauss-Legendre quadrature. Overall
rate normalization has no effect on stationarity.

A point-mass objective is a genuine LP optimum. Iterated linearization
of convex entropy produces only feasible lower diagnostics for the
maximum entropy, never a globally certified entropy maximizer.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack
from scipy.special import zeta


def stable_weights(n: int, sigma: float, quadrature: int = 20) -> np.ndarray:
    nodes, weights = np.polynomial.legendre.leggauss(quadrature)
    m = np.arange(1, n, dtype=float)[:, None]
    x = (m + nodes[None, :] / 2.0) / n
    # The derivative of Hurwitz zeta gives the periodized Levy density.
    density = zeta(1.0 + sigma, x) + zeta(1.0 + sigma, 1.0 - x)
    b = np.sum(density * weights[None, :], axis=1) / 2.0
    b /= n ** (1.0 + sigma)
    b = (b + b[::-1]) / 2.0
    b /= b.sum()
    return np.r_[0.0, b]


@dataclass
class FluxModel:
    n: int
    sigma: float
    contrast: float
    single_band: bool = False

    def __post_init__(self):
        n = self.n
        self.low = 1.0 / self.contrast
        self.weights = stable_weights(n, self.sigma)
        distance = np.minimum(np.arange(n), n - np.arange(n))
        band_index = np.full(n, -1, dtype=int)
        if self.single_band:
            band_index[1:] = 0
        else:
            band_index[1:] = np.floor(np.log2(distance[1:])).astype(int)
        self.bands = [np.flatnonzero(band_index == k)
                      for k in range(int(band_index.max()) + 1)]
        self.nb = len(self.bands)
        self.nvar = n * (self.nb + 1)
        rows, cols, values = [], [], []
        base = np.arange(n)
        for k, offsets in enumerate(self.bands):
            col = n + k * n + base
            rate = self.weights[offsets].sum()
            rows.append(base)
            cols.append(col)
            values.append(np.full(n, -rate))
            for m in offsets:
                rows.append((base + m) % n)
                cols.append(col)
                values.append(np.full(n, self.weights[m]))
        self.stationary = coo_matrix(
            (np.concatenate(values), (np.concatenate(rows), np.concatenate(cols))),
            shape=(n, self.nvar)).tocsr()
        mass = coo_matrix((np.ones(n), (np.zeros(n, dtype=int), base)),
                          shape=(1, self.nvar)).tocsr()
        self.aeq = vstack([self.stationary[:n - 1], mass], format="csr")
        self.beq = np.r_[np.zeros(n - 1), 1.0]

        ii = np.tile(base, self.nb)
        ff = n + np.arange(self.nb * n)
        rr = np.arange(self.nb * n)
        # upper: a-rho<=0; lower: low*rho-a<=0.
        self.aub = coo_matrix(
            (np.r_[np.ones_like(ff), -np.ones_like(ff),
                   self.low * np.ones_like(ff), -np.ones_like(ff)],
             (np.r_[rr, rr, rr + len(rr), rr + len(rr)],
              np.r_[ff, ii, ii, ff])),
            shape=(2 * self.nb * n, self.nvar)).tocsr()
        self.bub = np.zeros(2 * self.nb * n)

    def solve(self, reward: np.ndarray, time_limit: float):
        objective = np.r_[-np.asarray(reward, dtype=float),
                          np.zeros(self.nb * self.n)]
        tic = time.monotonic()
        result = linprog(
            objective, A_ub=self.aub, b_ub=self.bub,
            A_eq=self.aeq, b_eq=self.beq,
            bounds=(0.0, None), method="highs",
            options={"primal_feasibility_tolerance": 1e-9,
                     "dual_feasibility_tolerance": 1e-9,
                     "time_limit": time_limit})
        duration = time.monotonic() - tic
        if not result.success:
            raise RuntimeError(
                f"LP failed: N={self.n}, sigma={self.sigma}, "
                f"kappa={self.contrast}: {result.status} {result.message}")
        return result, duration

    def certificate(self, x: np.ndarray):
        rho = x[:self.n]
        flux = x[self.n:].reshape(self.nb, self.n)
        safe = np.maximum(rho, 1e-300)
        q = flux / safe[None, :]
        return {
            "normalization_error": float(abs(rho.sum() - 1.0)),
            "stationarity_max_abs": float(np.max(np.abs(self.stationary @ x))),
            "ellipticity_constraint_violation": float(
                max(0.0, np.max(self.aub @ x))),
            "negative_variable_violation": float(max(0.0, -x.min())),
            "min_mass": float(rho.min()),
            "q_min": float(q.min()),
            "q_max": float(q.max()),
        }


def entropy(rho: np.ndarray) -> float:
    positive = rho > 0
    return float(np.sum(rho[positive] * np.log(len(rho) * rho[positive])))


def run_case(n, sigma, contrast, steps, restarts, seed, time_limit):
    model = FluxModel(n, sigma, contrast)
    rng = np.random.default_rng(seed)
    candidates = []
    point_reward = np.zeros(n)
    point_reward[0] = 1.0
    result, elapsed = model.solve(point_reward, time_limit)
    point_x = result.x.copy()
    point_summary = {
        "mass_optimum": float(point_x[0]),
        "entropy": entropy(point_x[:n]),
        "entropy_over_logN": entropy(point_x[:n]) / math.log(n),
        "solve_seconds": elapsed,
        "solver_iterations": int(result.nit),
        "certificate": model.certificate(point_x),
    }
    candidates.append(("point", point_x, elapsed))
    for j in range(restarts):
        if j == 0:
            # Smooth but multiscale spatial signal, a different exposed face.
            locations = 2 * np.pi * np.arange(n) / n
            reward = sum(np.cos((2 ** k) * locations + rng.uniform(-np.pi, np.pi))
                         for k in range(max(1, int(math.log2(n)) - 1)))
        else:
            reward = rng.standard_normal(n)
        result, elapsed = model.solve(reward, time_limit)
        candidates.append((f"seed{j}", result.x.copy(), elapsed))

    histories = []
    best_x, best_e = point_x, entropy(point_x[:n])
    for label, current, first_elapsed in candidates:
        values = [entropy(current[:n])]
        durations = [first_elapsed]
        for _ in range(steps):
            # The positive floor affects the search direction only, never a
            # feasibility constraint or the recorded entropy.
            gradient = np.log(np.maximum(n * current[:n], 1e-14)) + 1.0
            result, elapsed = model.solve(gradient, time_limit)
            new = result.x
            e = entropy(new[:n])
            durations.append(elapsed)
            values.append(e)
            if e + 2e-7 < values[-2]:
                raise RuntimeError("Convex entropy ascent decreased materially")
            current = new.copy()
            if e - values[-2] <= 1e-8 * max(1.0, abs(e)):
                break
        e = entropy(current[:n])
        if e > best_e:
            best_x, best_e = current.copy(), e
        histories.append({"seed": label, "entropy_values": values,
                          "solve_seconds": durations})
    theta = ((contrast - 1.0) / (contrast + 1.0)) ** 2
    summary = {
        "N": n, "sigma": sigma, "contrast": contrast,
        "lambda_normalized": model.low, "Lambda_normalized": 1.0,
        "bands": model.nb, "variables": model.nvar,
        "stationary_nonzeros": int(model.stationary.nnz),
        "theta": theta, "rigorous_finite_entropy_ceiling": theta * math.log(n),
        "point_lp": point_summary,
        "best_feasible_entropy": best_e,
        "best_entropy_over_logN": best_e / math.log(n),
        "fraction_of_sector_ceiling": best_e / (theta * math.log(n)) if theta else 0.0,
        "best_certificate": model.certificate(best_x),
        "ascent_histories": histories,
    }
    if best_e > theta * math.log(n) + 1e-6:
        raise RuntimeError("Finite-group sector entropy ceiling violated")
    return summary, point_x, best_x, model.weights


def self_check(time_limit):
    records = []
    for contrast, single, n in [(1.0, False, 8), (4.0, True, 8), (4.0, False, 2)]:
        model = FluxModel(n, 1.0, contrast, single_band=single)
        reward = np.eye(1, n, 0)[0]
        result, elapsed = model.solve(reward, time_limit)
        expected = contrast / (contrast + n - 1.0)
        assert abs(result.x[0] - expected) < 1e-8
        assert model.certificate(result.x)["stationarity_max_abs"] < 1e-8
        if contrast == 1:
            assert np.max(np.abs(result.x[:n] - 1.0 / n)) < 1e-8
        records.append({"N": n, "contrast": contrast, "single_band": single,
                        "point_mass": float(result.x[0]), "exact": expected,
                        "solve_seconds": elapsed})
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", default="32,64,128,256")
    parser.add_argument("--sigmas", default="0.5,1.0,1.5")
    parser.add_argument("--contrasts", default="2,4,16")
    parser.add_argument("--steps", type=int, default=8)
    parser.add_argument("--restarts", type=int, default=1)
    parser.add_argument("--seed", type=int, default=20261116)
    parser.add_argument("--time-limit", type=float, default=120.0)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "description": "finite nonkinetic torus stationary even-row flux polytope",
        "continuum_claim": False,
        "entropy_search_global_certificate": False,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "numpy_version": np.__version__, "scipy_version": scipy.__version__,
        "args": vars(args),
        "self_checks": self_check(args.time_limit),
        "cases": [],
    }
    arrays = {}
    start = time.monotonic()
    for sigma in map(float, args.sigmas.split(",")):
        for contrast in map(float, args.contrasts.split(",")):
            for n in map(int, args.sizes.split(",")):
                summary, point, best, weights = run_case(
                    n, sigma, contrast, args.steps, args.restarts,
                    args.seed + n + int(100 * sigma + contrast),
                    args.time_limit)
                record["cases"].append(summary)
                key = f"n{n}_s{sigma:g}_k{contrast:g}"
                arrays[key + "_point_flux"] = point
                arrays[key + "_best_flux"] = best
                arrays[key + "_weights"] = weights
                record["elapsed_seconds"] = time.monotonic() - start
                out.write_text(json.dumps(record, indent=2) + "\n")
                np.savez_compressed(out.with_suffix(".npz"), **arrays)
                print(json.dumps({k: summary[k] for k in
                       ["N", "sigma", "contrast", "best_feasible_entropy",
                        "best_entropy_over_logN", "theta",
                        "fraction_of_sector_ceiling"]}), flush=True)
    print("SAVED " + str(out), flush=True)


if __name__ == "__main__":
    main()
