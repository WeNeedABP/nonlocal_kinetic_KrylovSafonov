#!/usr/bin/env python3
"""Reproducible Cauchy critical-kernel source-direction probe.

This is numerical evidence, not a proof. It tests the Shannon analogue
of the compensated Brier face in NCD/CCR, retaining the entire real line.
The reference age is one; spatial scaling covers all other ages.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.special import erf

KERNEL_KIND = 'cauchy'


def kernels(z: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    z = np.asarray(z, dtype=float)
    az = np.abs(z)
    if KERNEL_KIND == 'gaussian':
        critical = np.divide(erf(az / 2.0), az,
                             out=np.full_like(az, 1.0 / np.sqrt(np.pi)), where=az > 0)
        stable = np.exp(-z * z / 4.0) / np.sqrt(4.0 * np.pi)
        return critical, stable
    critical = np.divide(np.arctan(az), az, out=np.ones_like(az), where=az > 0) / np.pi
    stable = 1.0 / (np.pi * (1.0 + z * z))
    return critical, stable


def nodes(centers: np.ndarray, order: int) -> tuple[np.ndarray, np.ndarray]:
    radius = max(20.0, 2.0 * float(np.max(np.abs(centers))) + 20.0)
    offsets = np.array([-16.0, -4.0, -1.0, -0.25, 0.0, 0.25, 1.0, 4.0, 16.0])
    cuts = np.unique(np.r_[-radius, radius, (centers[:, None] + offsets).ravel()])
    cuts = cuts[(cuts >= -radius) & (cuts <= radius)]
    g, w = leggauss(order)
    lo, hi = cuts[:-1], cuts[1:]
    finite_x = ((lo[:, None] + hi[:, None]) / 2.0 + (hi - lo)[:, None] * g / 2.0).ravel()
    finite_w = ((hi - lo)[:, None] * w / 2.0).ravel()
    gt, wt = leggauss(max(48, 2 * order))
    t = (gt + 1.0) / 2.0
    tail_x = radius / (1.0 - t)
    tail_w = radius * (wt / 2.0) / (1.0 - t) ** 2
    return np.r_[finite_x, -tail_x, tail_x], np.r_[finite_w, tail_w, tail_w]


def derivative_grid(x: np.ndarray, mass: np.ndarray, bit: np.ndarray,
                    source_x: np.ndarray, order: int = 18) -> np.ndarray:
    f, w = nodes(np.r_[x, source_x], order)
    k, p = kernels(f[:, None] - x[None, :])
    n0 = k @ (mass * (1 - bit))
    n1 = k @ (mass * bit)
    m0 = p @ (mass * (1 - bit))
    m1 = p @ (mass * bit)
    total = n0 + n1
    face = m0 + m1
    ks, ps = kernels(f[:, None] - source_x[None, :])
    result = []
    for nc, mc in [(n0, m0), (n1, m1)]:
        # d_beta B_log = -p_source log(u_color)
        #                 +K_source (face/total-face_color/n_color).
        integrand = -ps * np.log(nc / total)[:, None]
        integrand += ks * (face / total - mc / nc)[:, None]
        result.append(w @ integrand)
    return np.asarray(result)


def derivative_quad(case: dict, tolerance: float = 2e-10) -> dict:
    x = np.asarray(case['x'], dtype=float)
    mass = np.asarray(case['mass'], dtype=float)
    bit = np.asarray(case['bit'], dtype=float)
    sx, si = float(case['source_x']), int(case['source_bit'])

    def integrand(f: float) -> float:
        k, p = kernels(f - x)
        nc = float(k @ (mass * (bit if si else 1 - bit)))
        mc = float(p @ (mass * (bit if si else 1 - bit)))
        total, face = float(k @ mass), float(p @ mass)
        ks, ps = kernels(np.array(f - sx))
        return float(-ps * math.log(nc / total) + ks * (face / total - mc / nc))

    radius = max(20.0, 2.0 * max(abs(sx), float(np.max(np.abs(x)))) + 20.0)
    points = np.unique(np.r_[x, sx, x - 1, x + 1, sx - 1, sx + 1])
    middle, em = quad(integrand, -radius, radius, points=points,
                      epsabs=tolerance, epsrel=tolerance, limit=800)
    def tail(t: float, sign: float) -> float:
        f = sign * radius / (1.0 - t)
        return integrand(f) * radius / (1.0 - t) ** 2

    left, el = quad(lambda t: tail(t, -1.0), 0.0, 1.0, epsabs=tolerance,
                    epsrel=tolerance, limit=500)
    right, er = quad(lambda t: tail(t, 1.0), 0.0, 1.0, epsabs=tolerance,
                     epsrel=tolerance, limit=500)
    return {'value': middle + left + right, 'estimated_error': em + el + er,
            'parts': {'left': left, 'middle': middle, 'right': right}}


def main() -> None:
    global KERNEL_KIND
    parser = argparse.ArgumentParser()
    parser.add_argument('--cases', type=int, default=10000)
    parser.add_argument('--seed', type=int, default=20261115)
    parser.add_argument('--order', type=int, default=18)
    parser.add_argument('--kernel', choices=['cauchy', 'gaussian'], default='cauchy')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    KERNEL_KIND = args.kernel
    rng = np.random.default_rng(args.seed)
    started = time.perf_counter()
    best: list[dict] = []
    negative = 0
    evaluated = 0
    args.output.parent.mkdir(parents=True, exist_ok=True)

    def save(done: bool) -> None:
        record = {'status': 'NUMERICAL_PROBE_NOT_PROOF', 'complete': done,
                  'seed': args.seed, 'requested_cases': args.cases,
                  'completed_cases': evaluated, 'quadrature_order': args.order,
                  'negative_grid_cases': negative,
                  'elapsed_seconds': time.perf_counter() - started,
                  'kernel_kind': KERNEL_KIND,
                  'kernel': ('K_1(z)=atan(|z|)/(pi |z|), p_1(z)=1/(pi(1+z^2))'
                             if KERNEL_KIND == 'cauchy' else
                             'K_1(z)=erf(|z|/2)/|z|, p_1(z)=exp(-z^2/4)/sqrt(4pi)'),
                  'quantity': 'source derivative of Shannon stable-face risk under critical-kernel posterior',
                  'best_cases': best}
        args.output.write_text(json.dumps(record, indent=2) + '\n')

    for index in range(args.cases):
        count = int(rng.integers(3, 9))
        scale = 10.0 ** rng.uniform(-1.5, 3.0)
        x = np.sort(rng.uniform(-scale, scale, count))
        if index % 3 == 0:
            x += rng.normal(0, 1, count)
        log_mass = rng.uniform(-10.0, 5.0, count)
        mass = np.exp(log_mass - np.max(log_mass)); mass /= mass.sum()
        bit = rng.integers(0, 2, count)
        bit[0], bit[-1] = 0, 1
        sx = np.unique(np.r_[x, (x[:-1] + x[1:]) / 2.0, 0.0])
        values = derivative_grid(x, mass, bit, sx, args.order)
        at = np.unravel_index(np.argmin(values), values.shape)
        value = float(values[at])
        if value < -1e-7:
            negative += 1
        if len(best) < 12 or value < best[-1]['grid_value']:
            case = {'case_index': index, 'grid_value': value, 'x': x.tolist(),
                    'mass': mass.tolist(), 'bit': bit.tolist(),
                    'source_x': float(sx[at[1]]), 'source_bit': int(at[0])}
            best.append(case); best.sort(key=lambda z: z['grid_value']); best = best[:12]
        evaluated = index + 1
        if evaluated % 2000 == 0:
            save(False)
            print(json.dumps({'completed': evaluated, 'negative_grid_cases': negative,
                              'minimum': best[0]['grid_value'],
                              'elapsed_seconds': time.perf_counter() - started}), flush=True)

    for case in best:
        case['adaptive_check'] = derivative_quad(case)
        case['order_36_check'] = float(derivative_grid(
            np.array(case['x']), np.array(case['mass']), np.array(case['bit']),
            np.array([case['source_x']]), 36)[case['source_bit'], 0])
    save(True)
    print(json.dumps({'complete': True, 'completed': evaluated,
                      'negative_grid_cases': negative,
                      'minimum_verified': min(c['adaptive_check']['value'] for c in best),
                      'elapsed_seconds': time.perf_counter() - started}), flush=True)


if __name__ == '__main__':
    main()
