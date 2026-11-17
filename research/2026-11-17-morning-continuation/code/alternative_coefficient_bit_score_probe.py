"""Static Gaussian-mixture probe for BCV27; not an actual-law simulation.

All mixture atoms carry one immutable bit and one positive coefficient.
Quadrature evaluates J_B - b*(-d_tau Psi_b), divided by B, with unit
Gaussian observation covariance. A growing positive ratio would disprove
a proposed universal C*B score remainder for this particular potential.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import logsumexp, expit


def metrics(centers, logweights, tags, coefficients, contrast=100.0,
            theta=0.125, order=64):
    z = np.asarray(centers, float)
    lw = np.asarray(logweights, float)
    lw -= logsumexp(lw)
    tag = np.asarray(tags, int)
    av = np.asarray(coefficients, float)
    b = 3.0 * contrast
    spread = max(1.0, np.ptp(z))
    knots = [z.min() - 12.0, z.max() + 12.0]
    for zk in z:
        knots.extend(zk + np.array([-8., -4., -1., 0., 1., 4., 8.]))
    for i in range(len(z)):
        for j in range(i):
            gap = z[i] - z[j]
            if abs(gap) < 1e-12:
                continue
            crossing = (z[i] + z[j]) / 2 + (lw[j] - lw[i]) / gap
            if z.min() - 12 < crossing < z.max() + 12:
                width = min(2.0, 1.0 / abs(gap))
                knots.extend(crossing + width * np.array([-8., -4., -1., 0., 1., 4., 8.]))
    knots = np.unique(np.clip(knots, z.min() - 12, z.max() + 12))

    def fields(y):
        y = np.asarray(y)
        lp = lw[None, :] - (y[:, None] - z[None, :]) ** 2 / 2 - math.log(2 * math.pi) / 2
        color = []
        for i in (0, 1):
            mask = tag == i
            lpi = logsumexp(lp[:, mask], axis=1)
            weights = np.exp(lp[:, mask] - lpi[:, None])
            mean_z = weights @ z[mask]
            mean_a = weights @ av[mask]
            a_prime = weights @ (z[mask] * av[mask]) - mean_z * mean_a
            color.append((lpi, mean_z, mean_a, a_prime))
        lp0, m0, a0, ap0 = color[0]
        lp1, m1, a1, ap1 = color[1]
        lpall = np.logaddexp(lp0, lp1)
        u = expit(lp1 - lp0)
        one_u = expit(lp0 - lp1)
        log_U = lp0 + lp1 - 2 * lpall
        U = np.exp(log_U)
        delta_m = m1 - m0
        delta_a = a1 - a0
        A = one_u * a0 + u * a1
        g = one_u * m0 + u * m1 - y
        up = U * delta_m
        Ap = one_u * ap0 + u * ap1 + delta_a * up
        C = U * delta_a
        Cp_over_U = (1 - 2 * u) * delta_m * delta_a + ap1 - ap0
        Cp = U * Cp_over_U
        D0 = A * (2 * b - A)
        zeta = C * Ap / D0
        # Divide quadratic integrands by U analytically to avoid 0/0.
        J_over_B = -2 * U * ((Cp_over_U + delta_a * g) * delta_m
                            + (A - theta) * delta_m ** 2)
        Q_over_B = U * (2 / D0 * (Cp_over_U + 2 * (A - b) * delta_a * Ap / D0) ** 2
                       + 2 * (delta_a * Ap / D0 - delta_m) ** 2
                       - 2 * delta_m ** 2)
        dprime_over_U = Cp_over_U / A - delta_a * Ap / A ** 2
        QA_over_B = U * (2 * A * dprime_over_U ** 2
                        - 4 * delta_a / A * delta_m * Ap)
        return lpall + log_U, J_over_B, Q_over_B, QA_over_B

    lg, wg = leggauss(order)
    left, right = knots[:-1], knots[1:]
    ys = ((left + right)[:, None] / 2 + (right - left)[:, None] / 2 * lg).ravel()
    ws = ((right - left)[:, None] / 2 * np.broadcast_to(wg, (len(left), order))).ravel()
    logB, J, Q, QA = fields(ys)
    peak = float(np.max(logB))
    mass = ws * np.exp(logB - peak)
    denom = float(np.sum(mass))
    j = float(np.sum(mass * J) / denom)
    q = float(np.sum(mass * Q) / denom)
    qa = float(np.sum(mass * QA) / denom)
    return {"log_B": peak + math.log(denom), "J_over_B": j,
            "bQ_over_B": b * q, "residual_over_B": j - b * q,
            "half_QA_over_B": qa / 2,
            "positive_A_residual_over_B": j - qa / 2,
            "order": order}


def run(seed=27017, samples=120, contrast=100.0):
    rng = np.random.default_rng(seed)
    candidates = []
    for case in range(samples):
        n = int(rng.integers(3, 7))
        base = np.sort(rng.uniform(-2, 2, n))
        tags = rng.integers(0, 2, n)
        tags[0], tags[-1] = 0, 1
        coeff = np.where(rng.random(n) < .5, 1., contrast)
        if case % 3 == 0:
            coeff = np.exp(rng.uniform(0, math.log(contrast), n))
        lwbase = rng.uniform(-1, 1, n)
        for scale in (1., 2., 4., 8., 16.):
            lw = lwbase * (scale ** 2 if case % 2 else 1.)
            data = {"case": case, "scale": scale,
                    "centers": (base * scale).tolist(), "logweights": lw.tolist(),
                    "tags": tags.tolist(), "coefficients": coeff.tolist()}
            data.update(metrics(data["centers"], data["logweights"], tags, coeff,
                                contrast=contrast, order=48))
            candidates.append(data)
    candidates.sort(key=lambda d: d["residual_over_B"], reverse=True)
    best = candidates[:8]
    for item in best:
        item["verification_96"] = metrics(item["centers"], item["logweights"],
                                          item["tags"], item["coefficients"],
                                          contrast=contrast, order=96)
    best_a = sorted(candidates, key=lambda d: d["positive_A_residual_over_B"], reverse=True)[:4]
    return {"scope": "Static Gaussian prior only; no native positive-age law asserted.",
            "seed": seed, "samples": samples, "contrast": contrast,
            "theta": .125, "b": 3 * contrast, "top_centered_residuals": best,
            "top_positive_A_residuals": best_a,
            "tested_mixtures": len(candidates)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=120)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run(samples=args.samples)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"tested_mixtures": result["tested_mixtures"],
                      "best_residual_over_B": result["top_centered_residuals"][0]["residual_over_B"],
                      "best_positive_A_residual_over_B": result["top_positive_A_residuals"][0]["positive_A_residual_over_B"]}))
