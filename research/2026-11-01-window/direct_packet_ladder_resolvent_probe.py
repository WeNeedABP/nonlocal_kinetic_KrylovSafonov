"""Finite, deterministic killed-frequency resolvent calibration.

This is a restricted sigma=1, d=1 velocity ladder.  It is not an
arbitrary-packet kinetic spatial estimate.  Lower and upper boundary
values bracket the infinite integer-state eventual-hit probability;
the contraction error is certified from the last sup-norm update.
"""
import argparse
import json
import time
from pathlib import Path

import numpy as np
from scipy.special import sici


def primitive(u):
    """Integral_0^u (1-cos z)/z^2 dz, with cancellation removed near 0."""
    u = np.asarray(u, dtype=float)
    out = np.empty_like(u)
    small = u < 1e-3
    z = u[small]
    out[small] = z / 2 - z**3 / 72 + z**5 / 3600 - z**7 / 282240
    z = u[~small]
    out[~small] = sici(z)[0] - 2 * np.sin(z / 2) ** 2 / z
    return out


def solve(levels, q, base=4, band_upper=3.0, padding=4, tol=2e-11):
    shifts = np.asarray([base**j for j in range(levels)], dtype=np.int64)
    observation = base**levels
    extent = padding * observation
    k = np.arange(extent + 1)
    rows = []
    for shift in shifts:
        u = k / shift
        probability = q * (2 / np.pi) * (primitive(band_upper * u) - primitive(u))
        probability[0] = 0.0
        if probability.min() < -1e-12:
            raise ValueError("negative band rate from numerical cancellation")
        rows.append(np.maximum(probability, 0.0) / 2)
    row_mass = 2 * np.sum(rows, axis=0)
    contraction = float(row_mass.max())
    if contraction >= q + 2e-11:
        raise ValueError("disjoint-band row contraction violated")

    lower = np.zeros(extent + 1)
    upper = np.ones(extent + 1)
    lower[0] = 1.0
    iterations = 0
    error = 1.0
    while error > tol:
        next_lower = np.zeros_like(lower)
        next_upper = np.zeros_like(upper)
        for shift, halfprob in zip(shifts, rows):
            minus = np.abs(k - shift)
            plus = k + shift
            valid = plus <= extent
            next_lower += halfprob * lower[minus]
            next_upper += halfprob * upper[minus]
            next_lower[valid] += halfprob[valid] * lower[plus[valid]]
            next_upper[valid] += halfprob[valid] * upper[plus[valid]]
            next_upper[~valid] += halfprob[~valid]
        next_lower[0] = next_upper[0] = 1.0
        update = max(float(np.max(abs(next_lower - lower))),
                     float(np.max(abs(next_upper - upper))))
        lower, upper = next_lower, next_upper
        error = contraction * update / (1 - contraction)
        iterations += 1
        if iterations > 10000:
            raise RuntimeError("contraction iteration limit")
    observed_lower = np.maximum(lower[:observation + 1] - error, 0)
    observed_upper = np.minimum(upper[:observation + 1] + error, 1)
    lower_energy = 2 * float(observed_lower @ observed_lower) - observed_lower[0] ** 2
    upper_energy = 2 * float(observed_upper @ observed_upper) - observed_upper[0] ** 2
    return dict(levels=levels, q=q, base=base, band_upper=band_upper,
                observation=observation, extent=extent,
                row_contraction=contraction, iterations=iterations,
                certified_iteration_error=error,
                central_boundary_gap=float(np.max(observed_upper - observed_lower)),
                energy_lower=lower_energy, energy_upper=upper_energy,
                coefficient_one_lower=float(observed_lower[1]),
                coefficient_one_upper=float(observed_upper[1]))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--levels", nargs="+", type=int, default=[2, 3, 4, 5, 6])
    parser.add_argument("--q", nargs="+", type=float, default=[.5, .8, .95, .99])
    parser.add_argument("--padding", type=int, default=4)
    parser.add_argument("--base", type=int, default=4)
    parser.add_argument("--band-upper", type=float, default=3.0)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.time()
    records = []
    for q in args.q:
        for level in args.levels:
            if args.band_upper > args.base:
                raise ValueError("mark bands must be disjoint")
            record = solve(level, q, base=args.base, band_upper=args.band_upper,
                           padding=args.padding)
            records.append(record)
            print(json.dumps(record), flush=True)
    args.output.write_text(json.dumps(dict(
        model="sigma1 finite calibrated velocity ladder, eventual hit zero",
        elapsed_seconds=time.time() - started, records=records), indent=2) + "\n")


if __name__ == "__main__":
    main()
