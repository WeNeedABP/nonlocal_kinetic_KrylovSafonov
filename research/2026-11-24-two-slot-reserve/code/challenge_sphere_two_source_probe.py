"""Finite Gaussian diagnostic for the exact square-partition QSE current.

Two source atoms; arbitrary nonnegative unit feature vectors; literal
canonical receiver with the sending feature vector held constant on its
physical sheet. No original native law is claimed. Gaussian quadratures
and nonlinear solves are numerical, not a proof or certified calculation.
The negative-power convolution is evaluated in logarithmic form with
mode-aware one-dimensional integration rather than a fixed Gaussian grid.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize, minimize_scalar, brentq
from scipy.special import logsumexp, expit, roots_hermitenorm


class Probe:
    def __init__(self, p, k, weight, vectors, distance=1.0, parallel=0.7,
                 quad_order=80, relative_tolerance=2e-8):
        self.p, self.k = float(p), float(k)
        self.m = 2.0 / p
        self.c = (k + 1.0) / k
        self.weights = np.array([weight, 1.0 - weight], dtype=float)
        self.v = np.array(vectors, dtype=float)
        assert self.v.shape[0] == 2 and np.min(self.v) >= 0
        assert np.max(np.abs(np.sum(self.v ** 2, axis=1) - 1)) < 1e-10
        self.N = self.v.shape[1]
        self.D = distance / math.sqrt(p)
        self.parallel = parallel
        self.phase_distance = distance
        self.centers = np.array([-self.D / 2, self.D / 2])
        self.logodds = math.log((1 - weight) / weight)
        self.rtol = relative_tolerance
        hx, hw = roots_hermitenorm(quad_order)
        self.hx, self.hw = hx, hw / math.sqrt(2 * math.pi)
        self.output_x = np.concatenate([a + hx for a in self.centers])
        self.output_w = np.concatenate([w * self.hw for w in self.weights])
        self.logpost = self.log_posterior(self.output_x)
        self.s = np.zeros_like(self.v)
        self.opt_records = []
        for i in range(self.N):
            self.s[:, i], rec = self.optimize_slot(self.v[:, i])
            self.opt_records.append(rec)
        self.logsm = np.where(self.s > 0, self.m * np.log(np.maximum(self.s, 1e-300)), -np.inf)
        self.cache = {}

    def log_posterior(self, x):
        a = self.logodds + self.D * np.asarray(x)
        return np.stack([-np.logaddexp(0, a), -np.logaddexp(0, -a)], axis=-1)

    def slot_values(self, s, positive):
        logs = np.full(2, -np.inf)
        logs[positive] = self.m * np.log(np.maximum(s, 1e-300))
        terms = self.logpost + logs
        lr = logsumexp(terms, axis=1)
        rpow = np.exp(self.p * lr)
        colored = np.exp(terms - lr[:, None])
        mass = self.output_w * rpow
        n = mass.sum()
        gradient = 2 * (mass[:, None] * colored[:, positive]).sum(axis=0) / s
        return n, gradient

    def optimize_slot(self, v):
        pos = np.flatnonzero(v > 1e-15)
        s = np.zeros(2)
        if not len(pos):
            return s, {"success": True, "zero_slot": True}
        vp, wp = v[pos], self.weights[pos]
        def fg(x):
            n, dn = self.slot_values(x, pos)
            return n + self.k * np.dot(wp, (vp - x) ** 2), dn + 2 * self.k * wp * (x - vp)
        result = minimize(fg, vp / self.c, method="L-BFGS-B", jac=True,
                          bounds=[(1e-100, float(z)) for z in vp],
                          options={"ftol": 2e-14, "gtol": 2e-10, "maxiter": 2000,
                                   "maxls": 100})
        s[pos] = result.x
        return s, {"success": bool(result.success), "message": str(result.message),
                   "gradient_max": float(np.max(np.abs(fg(result.x)[1]))),
                   "objective": float(result.fun), "iterations": int(result.nit)}

    def log_R_and_score(self, x, i):
        lp = self.log_posterior(x)
        terms = lp + self.logsm[:, i]
        lr = logsumexp(terms, axis=-1)
        col1 = np.exp(terms[..., 1] - lr)
        base1 = np.exp(lp[..., 1])
        # Derivative along the original physical direction (Gamma=p I).
        score = (self.phase_distance * self.parallel / self.p) * (col1 - base1)
        return lr, score

    def log_B(self, mean, i):
        key = (float(mean), i)
        if key in self.cache:
            return self.cache[key]
        if np.all(self.s[:, i] == 0):
            return math.inf
        lower, upper = mean - self.D - 12, mean + self.D + 12
        transitions = [-self.logodds / self.D]
        if np.all(self.s[:, i] > 0):
            transitions.append((-self.logodds + self.logsm[0, i] - self.logsm[1, i]) / self.D)
        points = [lower, upper, mean, mean - self.D, mean + self.D]
        for t in transitions:
            for off in [-12, -4, -1, 0, 1, 4, 12]:
                points.append(t + off / max(1.0, self.D))
        points = sorted(set(max(lower, min(upper, a)) for a in points))
        def logf(x):
            lr, _ = self.log_R_and_score(x, i)
            return -0.5 * (x - mean) ** 2 - 0.5 * math.log(2 * math.pi) + (self.p - 1) * float(lr)
        peaks = [logf(x) for x in points]
        for left, right in zip(points[:-1], points[1:]):
            if right - left > 1e-8:
                fit = minimize_scalar(lambda x: -logf(x), bounds=(left, right), method="bounded",
                                      options={"xatol": 1e-9})
                peaks.append(-fit.fun)
        top = max(peaks)
        total = 0.0
        for left, right in zip(points[:-1], points[1:]):
            if right > left:
                val, _ = quad(lambda x: math.exp(logf(x) - top), left, right,
                              epsabs=1e-12, epsrel=self.rtol, limit=150)
                total += val
        ans = top + math.log(total)
        self.cache[key] = ans
        return ans

    def canonical_source(self, v, lb):
        if v <= 0:
            return 0.0
        if math.isinf(lb):
            return 0.0
        ltarget, lk = math.log(v), math.log(self.k)
        def equation(t):
            return np.logaddexp(t, lb - lk + (self.m - 1) * t) - ltarget
        hi = math.log(v)
        lo = min(hi - 5, (lk + ltarget - lb) / (self.m - 1) - 5)
        t = brentq(equation, lo, hi, xtol=3e-14, rtol=3e-14)
        return math.exp(t)

    def raw(self, source_index, h):
        mean = self.centers[source_index] + self.parallel * h / math.sqrt(self.p)
        ans = 0.0
        for i in range(self.N):
            if np.all(self.s[:, i] == 0):
                ans += (self.k + 1) * self.v[source_index, i] ** 2
                continue
            lr, _ = self.log_R_and_score(mean + self.hx, i)
            j = np.dot(self.hw, np.exp(self.p * lr))
            v = self.v[source_index, i]
            ss = self.canonical_source(v, self.log_B(mean, i))
            r = v - ss
            ans += self.c * ((1 - self.p) * j + self.p * self.k * ss * r + self.k * r * r)
        return float(ans)

    def run(self, mark_order=20, mark_variance=4.0, row_upper=4.0):
        V = 0.0
        for i in range(self.N):
            if np.any(self.s[:, i] > 0):
                lr, score = self.log_R_and_score(self.output_x, i)
                V += self.c * self.p * (1 - self.p) * np.dot(self.output_w, np.exp(self.p * lr) * score ** 2)
        mx, mw = roots_hermitenorm(mark_order)
        mw = mw / math.sqrt(2 * math.pi)
        hvals = math.sqrt(mark_variance / self.k) * mx
        old = [self.raw(j, 0) for j in range(2)]
        current = best = adverse = 0.0
        per_source = []
        for j in range(2):
            cc = bb = aa = 0.0
            for h, w in zip(hvals, mw):
                paired = (self.raw(j, h) + self.raw(j, -h)) / 2 - old[j]
                cc += w * paired
                bb += w * paired * (row_upper if paired > 0 else 1.0)
                aa += w * paired * (row_upper if paired < 0 else 1.0)
            per_source.append({"current": cc, "best": bb, "adverse": aa})
            current += self.weights[j] * cc
            best += self.weights[j] * bb
            adverse += self.weights[j] * aa
        pV = self.p * V
        return {"p": self.p, "k": self.k, "weight": float(self.weights[0]),
                "distance": self.phase_distance, "parallel_cosine": self.parallel,
                "vectors": self.v.tolist(), "optimized_sources": self.s.tolist(),
                "optimizer": self.opt_records, "V_Q": float(V), "pV_Q": float(pV),
                "gaussian_current": current, "gaussian_best_row": best,
                "gaussian_adverse_row": adverse, "per_source": per_source,
                "current_over_pV": current / pV if pV else None,
                "best_over_pV": best / pV if pV else None,
                "adverse_over_pV": adverse / pV if pV else None,
                "mark_order": mark_order, "mark_variance_constant": mark_variance,
                "observation_order": len(self.hx), "logB_relative_tolerance": self.rtol,
                "scope": "Numerical static Gaussian diagnostic; no certified bound or native history."}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    configurations = json.loads(Path(args.config).read_text())
    records = []
    for conf in configurations:
        run = conf.pop("run", {})
        model = Probe(**conf)
        records.append(model.run(**run))
        Path(args.output).write_text(json.dumps(records, indent=2) + "\n")
        print(json.dumps({k: records[-1][k] for k in
                          ["p", "k", "weight", "pV_Q", "current_over_pV", "best_over_pV", "adverse_over_pV"]}), flush=True)


if __name__ == "__main__":
    main()
