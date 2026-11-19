"""Exploratory positivity tests for a NONSTABLE, transport-paid observer.

This is numerical evidence only, not a Bochner-positivity certificate.
sigma=1, d=1, row birth b(s,w)=1_{|w|<=c*s}.
M_h=int_0^h b(s,w) (D_(s-h))_* |w|^-2 dw ds.
It has ordinary kinetic scaling and a positive transport-paid age flow.
We test exp[-F_L + kappa*F_1], the only possible convolution factor.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import sici


def truncated_cauchy_symbol(k: np.ndarray, radius: float) -> np.ndarray:
    z = np.abs(k) * radius
    si, _ = sici(z)
    out = z * si + np.cos(z) - 1.0
    small = z < 1e-3
    z2 = z[small] ** 2
    out[small] = z2 * (0.5 + z2 * (-1 / 72 + z2 * (1 / 3600 - z2 / 282240)))
    return 2 * out / radius


def exponent(xi: np.ndarray, eta: np.ndarray, h: float, c: float, order: int) -> np.ndarray:
    nodes, weights = leggauss(order)
    ss = h * (nodes + 1) / 2
    weights = h * weights / 2
    answer = np.zeros(np.broadcast_shapes(xi.shape, eta.shape))
    for s, weight in zip(ss, weights):
        answer += weight * truncated_cauchy_symbol(eta + (s - h) * xi, c * s)
    return answer


def run(c: float, L: float, kappa: float, n: int, freq: float, order: int) -> dict:
    start = time.monotonic()
    kk = np.arange(-n // 2, n // 2) * (2 * freq / n)
    # Normalize BOTH phase coordinates by sqrt(c), keeping the kinetic shear.
    xi = kk[:, None] / np.sqrt(c)
    eta = kk[None, :] / np.sqrt(c)
    fine = exponent(xi, eta, 1.0, c, order)
    coarse = exponent(xi, eta, L, c, order)
    difference = coarse - kappa * fine
    factor = np.exp(-difference)
    dx = np.pi / freq
    density_complex = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(factor))) / dx**2
    density = density_complex.real
    at = np.unravel_index(np.argmin(density), density.shape)
    xx = (np.arange(n) - n // 2) * dx
    border = np.concatenate((factor[0], factor[-1], factor[:, 0], factor[:, -1]))
    return {
        "c": c,
        "L": L,
        "kappa": kappa,
        "grid": n,
        "frequency_halfwidth": freq,
        "gauss_legendre_order": order,
        "normalized_phase_spacing": dx,
        "normalized_phase_period": n * dx,
        "minimum_exponent_difference": float(difference.min()),
        "maximum_factor_modulus": float(factor.max()),
        "factor_frequency_boundary_max": float(border.max()),
        "periodized_inverse_minimum": float(density[at]),
        "minimum_normalized_phase": [float(xx[at[0]]), float(xx[at[1]])],
        "periodized_negative_mass": float(-density[density < 0].sum() * dx**2),
        "inverse_imaginary_sup": float(np.abs(density_complex.imag).max()),
        "discrete_total_mass": float(density.sum() * dx**2),
        "elapsed_seconds": time.monotonic() - start,
        "status": "EXPLORATORY_NOT_CERTIFIED",
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", type=int, default=512)
    ap.add_argument("--freq", type=float, default=25.0)
    ap.add_argument("--order", type=int, default=80)
    ap.add_argument("--c", type=float, nargs="+", default=[1.0, 0.3, 0.1, 0.03])
    ap.add_argument("--L", type=float, nargs="+", default=[2.0, 3.0])
    ap.add_argument("--kappa", type=float, default=2.0)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    results = []
    for c in args.c:
        for L in args.L:
            item = run(c, L, args.kappa, args.grid, args.freq, args.order)
            results.append(item)
            print(json.dumps(item), flush=True)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps({"definition": __doc__, "results": results}, indent=2) + "\n")


if __name__ == "__main__":
    main()
