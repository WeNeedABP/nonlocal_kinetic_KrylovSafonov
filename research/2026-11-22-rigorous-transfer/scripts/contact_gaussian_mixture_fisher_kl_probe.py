#!/usr/bin/env python3
"""Reconstructed numerical screen; exact diagnostics are proved in the notes.

The exploratory terminal snippets used earlier in this research window were
not saved verbatim. This script preserves their mathematical quantities and
case families; its default seed is NEW and must not be reported as the seed
of those earlier runs. It is not a reproduction of missing raw output.
"""
import argparse
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp


def experiment(x, logmass, weights, p, variance=1.0):
    x = np.asarray(x, dtype=float)
    logmass = np.asarray(logmass, dtype=float)
    weights = np.asarray(weights, dtype=float)
    logmass -= logsumexp(logmass)
    logw = np.full_like(weights, -np.inf)
    np.log(weights, out=logw, where=weights > 0)
    norm = 0.5 * math.log(2 * math.pi * variance)

    def integrand(y):
        logs = logmass - (y - x)**2 / (2 * variance) - norm
        lp = logsumexp(logs)
        base = np.exp(logs - lp)
        base_score = np.dot(base, (x - y) / variance)
        ans = np.zeros(1 + 2 * len(weights))
        for i, (w, lw) in enumerate(zip(weights, logw)):
            la = logsumexp(logs + lw)
            if not np.isfinite(la):
                continue
            posterior = np.exp(logs + lw - la)
            lr = la - lp
            density = math.exp(lp + p * lr)
            score = np.dot(posterior, (x - y) / variance) - base_score
            positive = w > 0
            kl = np.dot(posterior[positive], lw[positive]) - lr
            ans[0] += density
            ans[1 + 2*i] = p * (1-p) * density * score**2
            ans[2 + 2*i] = density * max(0.0, kl)
        return ans

    sd = math.sqrt(variance)
    lo, hi = min(x) - 14 * sd, max(x) + 14 * sd
    # Include every pairwise equality of the Gaussian component densities.
    points = list(x)
    for i in range(len(x)):
        for j in range(i):
            if x[i] != x[j]:
                y = (x[i] + x[j])/2 - variance * (logmass[i]-logmass[j])/(x[i]-x[j])
                if lo < y < hi:
                    points.append(y)
    points = sorted(set([lo, hi] + [v for v in points if lo < v < hi]))
    result = np.zeros(1 + 2 * len(weights))
    for left, right in zip(points[:-1], points[1:]):
        for j in range(len(result)):
            result[j] += quad(lambda y: integrand(y)[j], left, right,
                              epsabs=1e-13, epsrel=3e-8, limit=150)[0]
    fisher = result[1::2].tolist()
    kl = result[2::2].tolist()
    return {"N": float(result[0]), "M": 1.0, "fisher": fisher,
            "native_kl": kl,
            "variance_fisher_over_kl": [variance*v/j if j > 0 else None
                                         for v, j in zip(fisher, kl)],
            "sum_ratio": variance*sum(fisher)/sum(kl) if sum(kl) > 0 else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--trials", type=int, default=250)
    ap.add_argument("--p", type=float, nargs="+", default=[0.1, 0.25])
    ap.add_argument("--seed", type=int, default=20261122)
    ap.add_argument("--random", action="store_true")
    args = ap.parse_args()
    rng = np.random.default_rng(args.seed)
    out = {"status": "reconstructed script, newly executed output",
           "settings": vars(args), "cases": []}
    for p in args.p:
        for D in [2., 4., 6., 8., 12.]:
            out["cases"].append({"family": "NFK positive two weights", "p": p, "D": D,
                **experiment([-D/2, D/2], [0., 0.], [[0.25, 1.]], p)})
            out["cases"].append({"family": "BIF rare binary prior", "p": p, "D": D,
                **experiment([0., D], [0., -(0.5-p)*D*D], [[1., 0.], [0., 1.]], p)})
        if args.random:
            for trial in range(args.trials):
                n = int(rng.integers(2, 7))
                positions = np.sort(rng.uniform(-12., 12., n))
                masses = rng.uniform(-20., 0., n)
                labels = rng.integers(0, 2, n)
                if labels.min() == labels.max():
                    labels[0], labels[-1] = 0, 1
                binary = np.stack([labels == 0, labels == 1]).astype(float)
                out["cases"].append({"family": "random complementary binary", "p": p,
                    "trial": trial, "positions": positions.tolist(),
                    "logmass": masses.tolist(), "weights": binary.tolist(),
                    **experiment(positions, masses, binary, p)})
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
