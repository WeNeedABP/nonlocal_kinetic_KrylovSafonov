"""GSP27: symbolic covariance check and a finite-shell potential check.

The mathematical claims are proved in the note. This script checks the
covariance factors and illustrates the exact finite Fourier formula;
it is not a simulation of an actual kinetic law.
"""

import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import quad


def main():
    a, r = sp.symbols("a r", positive=True)
    covariance = r ** (a + 1) / (a + 1) * sp.Matrix(
        [
            [2 * r**2 / ((a + 2) * (a + 3)), -r / (a + 2)],
            [-r / (a + 2), 1],
        ]
    )
    inverse_vv = sp.simplify(covariance.inv()[1, 1])
    inverse_expected = 2 * (a + 2) * r ** (-a - 1)
    schur_v = sp.simplify(
        covariance[1, 1] - covariance[0, 1] ** 2 / covariance[0, 0]
    )
    schur_expected = r ** (a + 1) / (2 * (a + 2))
    assert sp.simplify(inverse_vv - inverse_expected) == 0
    assert sp.simplify(schur_v - schur_expected) == 0

    sigma = 1.3
    delta = 0.4
    amplitude = 0.2
    theta0, theta1 = 0.2, 0.4
    separation = 4
    eta = 0.2
    alpha = (2 - sigma) / sigma
    c_delta = delta ** (2 - sigma) * (1 - 2 ** (-(2 - sigma))) / (2 - sigma)

    def per_band(number_of_finer_bands):
        def integrand(u):
            total = 0.0
            for ell in range(number_of_finer_bands + 1):
                phase = (u * separation**ell) ** 2 / (alpha + 1)
                coefficient_square = (separation ** (-ell) / u) ** (4 - 2 * sigma)
                total += coefficient_square * (
                    np.exp(-theta0 * phase) - np.exp(-theta1 * phase)
                )
            difference = 0.5 * amplitude**2 * c_delta**2 * total
            return sigma * difference / u

        value, error = quad(integrand, 1.0, 1.0 + eta, epsabs=1e-13, epsrel=1e-12)
        return value, error

    counts = [1, 2, 4, 8, 16, 32]
    rows = []
    for count in counts:
        values = [per_band(count - 1 - j) for j in range(count)]
        total = sum(v for v, _ in values)
        rows.append(
            {
                "shell_count": count,
                "logarithmic_potential_integral": total,
                "integral_per_shell": total / count,
                "quadrature_error_bound": sum(e for _, e in values),
                "fine_absolute_power_on_normalized_torus": 1.0,
            }
        )

    result = {
        "identifier": "GSP27",
        "scope": "Static periodic coefficient potential; not an actual-law simulation.",
        "symbolic_checks": {
            "inverse_vv": str(inverse_vv),
            "velocity_schur_complement": str(schur_v),
            "checks_passed": True,
        },
        "parameters": {
            "sigma": sigma,
            "delta": delta,
            "amplitude": amplitude,
            "theta0": theta0,
            "theta1": theta1,
            "separation": separation,
            "eta": eta,
        },
        "rows": rows,
    }
    output = Path(__file__).resolve().parent.parent / "results" / "alternative_gaussian_scale_potential_probe.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
