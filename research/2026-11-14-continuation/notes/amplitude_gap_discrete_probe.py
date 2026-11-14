"""Deterministic Cauchy quadrature for the fixed-label projected amplitude probe.

Diagnostic only: finite atomic priors, sigma=1, no native-law assertion.
The matrix quadratic form is the dh/h integral of V(h,k0)-V(h,k1).
Every tested binary vector is fixed across all ages and amplitudes.
"""
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss


def matrix_gap(x, v, *, qn=80, hn=240, lo=-11.0, hi=3.0, k0=1.0, k1=2.0):
    n = len(x)
    zn, zw = leggauss(qn)
    noise = np.tan(np.pi * zn / 2)
    qw = zw / 2
    sn, sw = leggauss(hn)
    ss = lo + (sn + 1) * (hi - lo) / 2
    sw = sw * (hi - lo) / 2
    out = np.zeros((n, n))
    dx = x[:, None] - x[None, :]
    dv = v[:, None] - v[None, :]
    for s, wt in zip(ss, sw):
        h = np.exp(s)
        dif = dx / (h * h) + dv / h
        for k, sign in [(k0, 1), (k1, -1)]:
            distances = dif[:, None, :] / k + noise[None, :, None]
            likelihood = 1 / (1 + distances * distances)
            post = likelihood / likelihood.sum(axis=2, keepdims=True)
            rows = (post * np.sqrt(qw[None, :, None] / n)).reshape(-1, n)
            out += sign * wt * (rows.T @ rows)
    return (out + out.T) / 2


def best_signs(a, seed=37):
    rng = np.random.default_rng(seed)
    vals, vecs = np.linalg.eigh(a)
    candidates = [np.sign(vecs[:, -k]) for k in range(1, min(5, len(a)) + 1)]
    candidates += [rng.choice([-1.0, 1.0], size=len(a)) for _ in range(50)]
    best = (-1.0, None)
    for c in candidates:
        c[c == 0] = 1
        for _ in range(100):
            gains = -4 * c * (a @ c) + 4 * np.diag(a)
            j = int(np.argmax(gains))
            if gains[j] <= 1e-12:
                break
            c[j] *= -1
        val = float(c @ a @ c)
        if val > best[0]:
            best = (val, c.copy())
    # For c in {0,1}, the gap is one quarter of the +/-1 quadratic form.
    return best[0] / 4, ((best[1] + 1) / 2).tolist(), float(vals[-1] * len(a) / 4)


def run():
    rng = np.random.default_rng(20261114)
    cases = {}
    for n in [8, 16, 32]:
        cases[f"random_{n}"] = (rng.uniform(-1, 1, n), rng.uniform(-1, 1, n))
        vv = np.linspace(-1, 1, n)
        cases[f"parabola_{n}"] = (-vv * vv, vv)
    for m in [3, 4, 5]:
        bits = ((np.arange(2**m)[:, None] >> np.arange(m)) & 1) - 0.5
        r = 0.18
        vv = bits @ (r ** np.arange(m))
        xx = -(bits @ (r ** (2 * np.arange(m))))
        cases[f"digital_{2**m}"] = (xx, vv)
    for m in [3, 4, 5]:
        xx, vv = np.meshgrid(np.arange(m), np.arange(m), indexing="ij")
        cases[f"grid_{m*m}"] = (xx.ravel() / m, vv.ravel() / m)
    records = []
    for name, (x, v) in cases.items():
        a = matrix_gap(x, v)
        value, colors, spectral_upper = best_signs(a)
        row = {"case": name, "n": len(x), "binary_gap": value,
               "spectral_binary_upper": spectral_upper,
               "minimum_eigenvalue": float(np.linalg.eigvalsh(a)[0]),
               "constant_vector_error": float(np.max(np.abs(a @ np.ones(len(x))))),
               "colors": colors, "x": x.tolist(), "v": v.tolist()}
        records.append(row)
        print(json.dumps({k: row[k] for k in ["case", "binary_gap", "spectral_binary_upper", "minimum_eigenvalue", "constant_vector_error"]}), flush=True)
    dest = Path(__file__).with_name("amplitude_gap_discrete_probe_results.json")
    dest.write_text(json.dumps({"sigma": 1, "kappa": [1, 2], "log_age_interval": [-11, 3],
                               "quadrature": {"cauchy_nodes": 80, "log_age_nodes": 240},
                               "warning": "Finite quadrature diagnostics, not rigorous bounds or a native-law construction.",
                               "results": records}, indent=2) + "\n")


if __name__ == "__main__":
    run()
