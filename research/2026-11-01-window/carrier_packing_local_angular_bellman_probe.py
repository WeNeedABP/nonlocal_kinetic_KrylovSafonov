"""Numerical diagnostic only: local sigma=2 angular logarithmic Bellman ODE.

Solve min_{a in [1/contrast,1]} a g''+u(1-u g')=gamma.
Matching the two logarithmic tail constants asks integral g'=0
in symmetric principal-value convention. No proof or target claim.
"""
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def mismatch(gamma, contrast, radius=18.0):
    lo = 1.0 / contrast

    def rhs(u, state):
        h = state[0]
        numerator = gamma - u + u*u*h
        diffusivity = lo if numerator >= 0 else 1.0
        return [numerator/diffusivity, h]

    def jac(u, state):
        numerator = gamma-u+u*u*state[0]
        diffusivity = lo if numerator >= 0 else 1.0
        return [[u*u/diffusivity, 0], [1, 0]]

    h_right = 1/radius-gamma/radius**2-1/radius**4
    solution = solve_ivp(rhs, (radius, -radius), [h_right, 0.0],
                         method="Radau", jac=jac, rtol=2e-8, atol=2e-10,
                         max_step=0.1)
    if not solution.success:
        raise RuntimeError(solution.message)
    # The even tail terms -gamma/u^2 and -1/u^4 give this correction.
    value = -solution.y[1, -1]-2*gamma/radius-2/(3*radius**3)
    return float(value)


if __name__ == "__main__":
    output = []
    for contrast in [1, 2, 5, 10, 30, 100, 300, 1000]:
        gamma = brentq(lambda g: mismatch(g, contrast), -3, 3,
                       xtol=1e-8)
        output.append({"contrast": contrast, "gamma": gamma,
                       "mismatch_at_zero": mismatch(0, contrast),
                       "radius": 18.0,
                       "check_radius_24": mismatch(gamma, contrast, 24)})
        print(json.dumps(output[-1]), flush=True)
    print(json.dumps(output, indent=2))
