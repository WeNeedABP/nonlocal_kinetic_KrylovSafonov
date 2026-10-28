"""Exploratory quadrature for PM5, not an interval/proof certificate.

Uses the exact characteristic formula, with finite tau/time cutoffs and
ordinary quadrature.  The written proof establishes the asymptotic; this
script only checks its constants and signs in one fixed parameter example.
Run from any directory with Python, NumPy, and SciPy available.
"""

import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import cumulative_trapezoid, simpson


def main():
    sigma = 1.5
    a = gamma = n = 1.0
    b = a / (gamma * sigma)
    nodes, weights = leggauss(48)
    y = 1.5 + 0.5 * nodes
    weights = weights * y ** (-1 - sigma)

    def q_symbol(x):
        x = np.asarray(x)
        out = np.zeros_like(x, dtype=float)
        for yy, ww in zip(y, weights):
            out += ww * (1 - np.cos(x * yy))
        return out

    def phi(x):
        return np.exp(-b * np.abs(x) ** sigma)

    q1 = float(q_symbol(1.0))
    kappa = (2 ** (2 - sigma) - 1) / (2 - sigma)
    s = np.linspace(0, 14, 1801)
    xi = (2 * n / gamma) * (-np.expm1(-gamma * s))
    survival = np.exp(-a * cumulative_trapezoid(xi ** sigma, s, initial=0))
    coefficient = kappa * q1 / (2 * a) * simpson(
        survival * xi ** 2 * phi(xi), x=s
    )

    rows = []
    for m in (20, 40, 80, 160):
        tau_max = min(55.0, 0.2 * m ** sigma)
        tau = np.linspace(0, tau_max, 3001)
        decay = np.exp(-gamma * tau / m ** sigma)
        sideband_pair = np.zeros_like(xi)
        for sign in (-1, 1):
            eta = n / gamma + (
                sign * m + xi[:, None] - n / gamma
            ) * decay[None, :]
            local_survival = np.exp(
                -a * cumulative_trapezoid(
                    np.abs(eta / m) ** sigma, tau, axis=1, initial=0
                )
            )
            sideband_pair += -0.5 * simpson(
                local_survival * q_symbol(eta / m)
                * (phi(eta - m) + phi(eta + m)),
                x=tau, axis=1,
            )
        forcing = -0.5 * m ** sigma * q_symbol(xi / m) * sideband_pair
        response = float(simpson(survival * forcing, x=s))
        rows.append({
            "m": m,
            "r2_hat_0": response,
            "r2_hat_0_div_m_sigma_minus_2": response / m ** (sigma - 2),
            "m_times_remainder": m * (
                response - coefficient * m ** (sigma - 2)
            ),
        })
    print(json.dumps({
        "status": "exploratory_noncertified_quadrature",
        "parameters": {"sigma": sigma, "a": a, "gamma": gamma, "n": n},
        "C_n": float(coefficient),
        "rows": rows,
    }, indent=2))


if __name__ == "__main__":
    main()
