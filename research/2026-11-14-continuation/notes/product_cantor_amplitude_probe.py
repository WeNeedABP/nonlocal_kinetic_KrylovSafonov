"""Exploratory fixed-bit amplitude losses for product Cantor phase priors.

This is a periodic observation diagnostic, not a native kinetic law or a
certified integral. The exact Cauchy Fourier multiplier retains every mark.
Log-age bands use seeded stratified random samples; reported sample spread
is descriptive and is not a rigorous confidence interval. Finite products
approximate centered Cantor characteristic functions far beyond the resolved
Fourier range. No all-scale claim is inferred from those finite products.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np


def centered_cantor_characteristic(freq, base, scale, tolerance=1e-9):
    """Product for sum (base-1)*(bit-1/2)*base**(-k), scaled."""
    max_freq = float(np.max(np.abs(freq))) * abs(scale)
    depth = max(1, math.ceil(math.log(max(1.0, max_freq / tolerance), base)))
    ans = np.ones_like(freq, dtype=float)
    for k in range(1, depth + 1):
        ans *= np.cos(np.pi * freq * scale * (base - 1) * base ** (-k))
    return ans, depth


class Experiment:
    def __init__(self, base_x, base_v, x_scale=0.4, v_scale=0.1):
        self.base_x = base_x
        self.base_v = base_v
        self.x_scale = x_scale
        self.v_scale = v_scale
        self.cache = {}

    def gap(self, h, fft_multiplier=1):
        # At Nyquist the smaller Cauchy multiplier is at most exp(-16*pi).
        n = 1 << math.ceil(math.log2(16.0 * fft_multiplier / h**2))
        if n not in self.cache:
            freq = np.arange(n // 2 + 1, dtype=float)
            cx, dx = centered_cantor_characteristic(freq, self.base_x, self.x_scale)
            # Center X at 1/2. Integer Fourier phase is exactly (-1)^n.
            cx[1::2] *= -1
            self.cache[n] = (freq, cx, dx)
        freq, cx, dx = self.cache[n]
        cv, dv = centered_cantor_characteristic(freq, self.base_v, self.v_scale * h)
        raw = cx * cv
        phase = np.exp(-2j * np.pi * freq * h)
        risks = []
        minima = []
        masses = []
        for kappa in (1.0, 2.0):
            coeff = raw * np.exp(-2 * np.pi * kappa * h**2 * freq)
            p0 = np.fft.irfft(coeff, n=n) * n
            p1 = np.fft.irfft(coeff * phase, n=n) * n
            minima.append(float(min(p0.min(), p1.min())))
            masses.append([float(p0.mean()), float(p1.mean())])
            if minima[-1] < -1e-10:
                raise RuntimeError(f"Negative reconstructed density {minima[-1]} at h={h}")
            p0 = np.maximum(p0, 0)
            p1 = np.maximum(p1, 0)
            den = p0 + p1
            risks.append(float(0.5 * np.mean(np.divide(p0 * p1, den,
                                                      out=np.zeros_like(den), where=den > 0))))
        gap = risks[1] - risks[0]
        if gap < -1e-9:
            raise RuntimeError(f"Negative amplitude gap {gap} at h={h}")
        return {"h": h, "gap": gap, "risks": risks, "fft_n": n,
                "cantor_depths": [dx, dv], "min_density": min(minima),
                "density_masses": masses}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--bands", type=int, nargs=2, default=[3, 8])
    parser.add_argument("--bases", type=int, nargs="+", default=[3, 4, 8])
    parser.add_argument("--seed", type=int, default=202611141)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.perf_counter()
    result = {"scope": __doc__, "parameters": vars(args) | {"output": str(args.output)},
              "sigma": 1.0, "kappas": [1.0, 2.0], "x_scale": 0.4,
              "v_scale": 0.1, "cases": []}
    for base in args.bases:
        ex = Experiment(base, base)
        case = {"bases": [base, base], "sum_cantor_dimensions": 2 * math.log(2) / math.log(base),
                "bands": []}
        for j in range(args.bands[0], args.bands[1] + 1):
            rng = np.random.default_rng(args.seed + 1009 * base + 7919 * j)
            u = (np.arange(args.samples) + rng.random(args.samples)) / args.samples
            hs = np.exp((-j + u) * math.log(2))
            values = [ex.gap(float(h)) for h in hs]
            gaps = np.array([v["gap"] for v in values])
            band = {"j": j, "h_interval": [2.0**(-j), 2.0**(1-j)],
                    "integral_estimate": float(math.log(2) * gaps.mean()),
                    "sample_spread_over_sqrt_n": float(math.log(2) * gaps.std(ddof=1) / math.sqrt(args.samples)),
                    "min_gap": float(gaps.min()), "max_gap": float(gaps.max()),
                    "samples": values}
            case["bands"].append(band)
            print(json.dumps({"base": base, "band": j,
                              "integral_estimate": band["integral_estimate"],
                              "spread_over_sqrt_n": band["sample_spread_over_sqrt_n"],
                              "max_fft_n": max(v["fft_n"] for v in values),
                              "elapsed_seconds": time.perf_counter() - started}), flush=True)
            # Checkpoint only completed bands, retaining exact parameters and samples.
            result["cases"] = result["cases"][:-1] + [case] if result["cases"] and result["cases"][-1]["bases"] == case["bases"] else result["cases"] + [case]
            result["elapsed_seconds"] = time.perf_counter() - started
            args.output.write_text(json.dumps(result, indent=2))
        case["integral_estimate"] = sum(b["integral_estimate"] for b in case["bands"])
    result["elapsed_seconds"] = time.perf_counter() - started
    args.output.write_text(json.dumps(result, indent=2))
    print(json.dumps({"complete": True, "output": str(args.output),
                      "elapsed_seconds": result["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
