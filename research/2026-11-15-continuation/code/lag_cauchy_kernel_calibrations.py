#!/usr/bin/env python3
"""Reproduce numerical diagnostics for CCR, KSR and KLF.

The mathematical signs and asymptotics are proved in the notes. These
floating-point checks are supporting diagnostics, not interval certificates.
No physical jump cutoff or spatial tail truncation is used by the quadrature.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
from fractions import Fraction
from functools import lru_cache
from math import atan, comb, log, pi, sqrt
from pathlib import Path
import json

import numpy as np
from scipy.integrate import quad, quad_vec


SOURCE_HASHES = {
    "CCR_v1": "776098ece4fbf838c51a286e64122c263dbc4543",
    "KSR_v1": "b3c92373f04c223ea2f61f792bde3e2ff1847871",
    "KLF_v1": "52d4fba40310d3071e370307ccd058ba784e9094",
}


def critical_cauchy(a: float, y: float) -> float:
    y = abs(y)
    return atan(y / a) / (pi * y) if y else 1.0 / (pi * a)


def cauchy_face(a: float, y: float) -> float:
    return a / (pi * (a * a + y * y))


def ccr_source_gradient(a: float) -> dict:
    centers = (-1.0, 0.0, 1.0)
    masses = (0.1, 0.1, 1.0)
    bits = (0.0, 0.0, 1.0)

    def integrand(x: float) -> float:
        kernels = [critical_cauchy(a, x - s) for s in centers]
        faces = [cauchy_face(a, x - s) for s in centers]
        p = sum(m * k for m, k in zip(masses, kernels))
        u = sum(m * i * k for m, i, k in zip(masses, bits, kernels)) / p
        covariance_face = sum(
            m * (i - u) * face for m, i, face in zip(masses, bits, faces)
        )
        value = cauchy_face(a, x + 1) * u * u
        value += 2 * critical_cauchy(a, x + 1) * covariance_face * u / p
        return value / a

    split = sorted(
        {-20.0, 20.0}
        | {s + shift for s in centers for shift in (-0.25, 0.0, 0.25)}
        | {s + shift * a for s in centers for shift in (-5.0, -1.0, 1.0, 5.0)}
    )
    intervals = [(-np.inf, split[0]), *zip(split[:-1], split[1:]), (split[-1], np.inf)]
    values = [
        quad(integrand, lo, hi, epsabs=2e-10, epsrel=2e-9, limit=300)
        for lo, hi in intervals
    ]
    return {
        "a": a,
        "source_derivative_divided_by_a": sum(v for v, _ in values),
        "quadrature_error_estimate": sum(e for _, e in values),
    }


# Stable series from the exact KSR7 rational integral. It avoids subtracting
# two O(x^-2) terms to recover a much smaller O(x^-4) Cauchy kinetic tail.
TAIL_COEFFICIENTS = []
for n in range(1, 21):
    moment = Fraction(1, 2 ** (4 * n + 1)) * sum(
        (Fraction(comb(2 * n, j), 2 * j + 1) for j in range(2 * n + 1)),
        Fraction(0),
    )
    coefficient = ((-1) ** n) * (Fraction(1, 4**n) - 2 * (2 * n + 1) * moment)
    TAIL_COEFFICIENTS.append(float(coefficient) / (2 * pi * pi))


@lru_cache(maxsize=32768)
def kinetic_slice_and_derivative(x: float) -> tuple[float, float]:
    y = abs(x)
    if y > 2.0:
        density = sum(c * y ** (-2 * n - 2) for n, c in enumerate(TAIL_COEFFICIENTS, 1))
        derivative = sum(
            (-2 * n - 2) * c * y ** (-2 * n - 3)
            for n, c in enumerate(TAIL_COEFFICIENTS, 1)
        )
        return density, derivative if x >= 0 else -derivative

    def inner(h: float) -> np.ndarray:
        q2 = (h * h + 0.25) ** 2
        denominator = q2 + y * y
        return np.array(
            [
                (q2 - y * y) / denominator**2,
                2 * y * (y * y - 3 * q2) / denominator**3,
            ]
        )

    integral, _ = quad_vec(inner, 0.0, 0.5, epsabs=1e-12, epsrel=1e-12)
    outer = 1.0 / (y * y + 0.25)
    outer_derivative = -2 * y / (y * y + 0.25) ** 2
    density = (outer + 2 * integral[0]) / (2 * pi * pi)
    derivative = (outer_derivative + 2 * integral[1]) / (2 * pi * pi)
    return float(density), float(derivative if x >= 0 else -derivative)


def klf_ballistic_integrals(epsilon: float) -> dict:
    def integrand(s: float) -> np.ndarray:
        if s <= 0:
            return np.zeros(3)
        z = (1.0 - s) / (epsilon * s * s)
        f, derivative = kinetic_slice_and_derivative(float(z))
        return np.array([s**-4 * f, s**-5 * f, s**-5 * (-z * derivative)])

    split = {0.0, 0.5, 1.0, 2.0}
    split.update(
        point
        for k in (-20.0, -5.0, -1.0, 1.0, 5.0, 20.0)
        if 0.5 < (point := 1.0 + k * epsilon) < 2.0
    )
    if 1.0 / epsilon > 2:
        split.add(1.0 / epsilon)
    split = sorted(split)
    intervals = [*zip(split[:-1], split[1:]), (split[-1], np.inf)]
    total = np.zeros(3)
    error = 0.0
    for lo, hi in intervals:
        result, estimate = quad_vec(
            integrand, lo, hi, epsabs=1e-11 * epsilon, epsrel=1e-9, limit=500
        )
        total += result
        error += estimate
    j3, j4, epsilon_j4_prime = total
    return {
        "epsilon": epsilon,
        "J3_over_epsilon": float(j3 / epsilon),
        "J4_over_epsilon": float(j4 / epsilon),
        "J4_prime": float(epsilon_j4_prime / epsilon),
        "expected_limit_for_previous_three": 1.0 / pi,
        "A_LK_over_H_at_zero_floor": float(-3 + 2 * epsilon_j4_prime / j4),
        "expected_ratio_limit": -1.0,
        "quadrature_error_estimate_for_vector": float(error),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root161 = sqrt(161)
    root89 = sqrt(89)
    i_minus = -2900 / 25921 + (53600 * root161 / 4173281) * log(
        ((root161 - 11) * (root161 - 9)) / ((root161 + 11) * (root161 + 9))
    )
    i_plus = -8639 / 15842 + (20000 * root89 / 704969) * log(
        ((27 - root89) * (11 + root89)) / ((27 + root89) * (11 - root89))
    )
    result = {
        "observed_utc": datetime.now(timezone.utc).isoformat(),
        "source_hashes": SOURCE_HASHES,
        "scope": "Floating-point diagnostics only; exact proofs are in CCR/KSR/KLF.",
        "CCR": {
            "I_minus": i_minus,
            "I_plus": i_plus,
            "exact_expression_limit": (i_minus + i_plus + 0.5) / pi,
            "proved_coarse_upper_bound": -1.0 / (5 * pi),
            "positive_floor_checks": [ccr_source_gradient(a) for a in (0.01, 0.003, 0.001)],
        },
        "KSR_tail": [
            {
                "x": x,
                "20_pi_squared_x_fourth_f": 20 * pi * pi * x**4 * kinetic_slice_and_derivative(x)[0],
                "expected_limit": 1.0,
            }
            for x in (2.0, 5.0, 10.0, 30.0, 100.0)
        ],
        "KLF_ballistic": [
            klf_ballistic_integrals(epsilon) for epsilon in (0.1, 0.03, 0.01, 0.003)
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()

