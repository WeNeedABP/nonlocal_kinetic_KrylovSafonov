"""Exact Fourier arithmetic for nonlinear mass-smoothing commutator.

No floating-point quadrature or third-party packages are used.
Cosine derivatives are Laurent polynomials in exp(ix); their mean is the
constant coefficient. Run from the repository root.
"""
from fractions import Fraction as F
import json
from pathlib import Path


def mul(a, b):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, F(0)) + x * y
    return out


def check(a):
    # cos(x) + 2*a*cos(2*x)
    z = {1: F(1, 2), -1: F(1, 2), 2: a, -2: a}
    z2 = mul(z, z)
    z3 = mul(z2, z)
    assert z2[0] == F(1, 2) + 2 * a * a
    assert z3[0] == F(3, 2) * a
    eps = F(1, 8)
    rows = []
    for k in [1, 2, 4, 8, 16, 32, 64, 128]:
        fisher = 2 * eps**2 * k**2 * z2[0]
        commutator = -2 * eps**3 * k**3 * z3[0]
        pressure = F(1, 4) - eps**2 * (1 + a*a) / 2
        rows.append({"k": k, "fisher_mean": str(fisher),
                     "commutator_mean": str(commutator),
                     "pressure_mean": str(pressure),
                     "commutator_over_fisher": str(commutator / fisher)})
    return {"a": str(a), "epsilon": str(eps),
            "mean_derivative_square": str(z2[0]),
            "mean_derivative_cube": str(z3[0]), "rows": rows}


result = {"arithmetic": "exact rational Fourier coefficients",
          "cases": [check(F(-1, 4)), check(F(1, 4))]}
out = Path("cubic_commutator_exact_output_20261025b.json")
out.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
