#!/usr/bin/env python3
"""Targeted Cauchy Shannon source probe. Numerical diagnostic, never proof.

Tests cancellation of the logarithmic pure opposite-color center cost by
placing both colors at that center. Imports the root-owned exact formulas.
"""
import itertools
import json
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

import shannon_compensated_source_probe as base


def geometric_nodes(centers, order):
    radius = max(32.0, 2 * np.max(np.abs(centers)) + 32)
    offsets = 2.0 ** np.arange(-2, int(np.ceil(np.log2(2 * radius))) + 1)
    cuts = np.unique(np.r_[-radius, radius, centers,
                          (centers[:, None] + offsets).ravel(),
                          (centers[:, None] - offsets).ravel()])
    cuts = cuts[(cuts >= -radius) & (cuts <= radius)]
    g, w = leggauss(order)
    lo, hi = cuts[:-1], cuts[1:]
    xx = ((lo[:, None] + hi[:, None]) / 2 + (hi - lo)[:, None] * g / 2).ravel()
    ww = ((hi - lo)[:, None] * w / 2).ravel()
    g, w = leggauss(max(48, 2 * order))
    t = (g + 1) / 2
    tx = radius / (1 - t)
    tw = radius * w / (2 * (1 - t) ** 2)
    return np.r_[xx, -tx, tx], np.r_[ww, tw, tw]


def main():
    base.nodes = geometric_nodes
    base.KERNEL_KIND = "cauchy"
    started = time.perf_counter()
    best = []
    count = 0
    for L, c, satellite, opposite, mixed in itertools.product(
            [10., 100., 1000., 10000.], [.25, 1., 4., 16.],
            [.01, .1, 1., 10., 100.], [.1, 1., 10., 100.],
            [.001, .01, .1, 1., 10.]):
        x = np.array([-L, 0., c * L, c * L])
        mass = np.array([satellite, 1., mixed * opposite, opposite])
        bit = np.array([0., 0., 0., 1.])
        value = float(base.derivative_grid(x, mass, bit, np.array([0.]), 20)[0, 0])
        count += 1
        case = dict(x=x.tolist(), mass=mass.tolist(), bit=bit.tolist(),
                    source_x=0., source_bit=0, grid_value=value,
                    normalized_value=value * mass.sum() / opposite)
        best.append(case)
        best.sort(key=lambda z: z["normalized_value"])
        best = best[:12]
        if count % 1000 == 0:
            print(json.dumps(dict(completed=count, best=best[0],
                                  elapsed=time.perf_counter() - started)), flush=True)
    for case in best:
        case["adaptive_check"] = base.derivative_quad(case)
        case["order_40_check"] = float(base.derivative_grid(
            np.array(case["x"]), np.array(case["mass"]), np.array(case["bit"]),
            np.array([0.]), 40)[0, 0])
    result = dict(status="NUMERICAL_DIAGNOSTIC_NOT_PROOF", kernel="cauchy",
                  completed=count, elapsed=time.perf_counter()-started, best=best)
    target = Path(__file__).parents[1] / "results/alternate_cauchy_mixed_cluster_probe.json"
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
