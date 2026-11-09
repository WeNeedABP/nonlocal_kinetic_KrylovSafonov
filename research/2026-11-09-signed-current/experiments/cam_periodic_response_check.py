"""Numerical check of CAM's Cauchy cell response, not a proof or target test.

Frozen analytic source: CAM v2, c22972f64af2276be112be5378467986d201d616.
The original common-row coupling and the two-scale limit are analytic inputs;
this script checks only their finite periodic Fourier response and the local
binary-perspective Taylor coefficient. Run from any directory.
"""

from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad, solve_ivp


def response(delta, band=48, harmonics=12):
    s, rho, rate, amplitude = 0.5, 0.5, 1.0, 0.25
    total = s + rho
    ns = np.arange(-band, band + 1, dtype=float)[None, :]
    ks = np.arange(1, harmonics + 1, dtype=float)[:, None]
    initial = np.zeros((harmonics, 2 * band + 1))
    for row, k in enumerate(range(1, harmonics + 1)):
        initial[row, band - k] = 1.0

    def rhs(time, flat):
        values = flat.reshape(initial.shape)
        neighbors = np.zeros_like(values)
        neighbors[:, 1:] += values[:, :-1]
        neighbors[:, :-1] += values[:, 1:]
        a = 1.0 - time / total
        return (-np.abs(ks * a + ns) *
                (rate * values + 0.5 * delta * neighbors)).ravel()

    solution = solve_ivp(rhs, (0.0, s), initial.ravel(), method="DOP853",
                         rtol=2e-11, atol=1e-13, max_step=0.02)
    if not solution.success:
        raise RuntimeError(solution.message)
    terminal = solution.y[:, -1].reshape(initial.shape)[:, band]
    copy_clock = rho * rho / (2 * total)
    coefficients = terminal * np.exp(-amplitude * copy_clock * ks[:, 0])
    d_value = np.exp(-amplitude * copy_clock) * quad(
        lambda r: (1-r/total) * np.exp(
            -rate * (r*r + (total-r)**2 - rho*rho) / (2*total)),
        0, s, epsabs=1e-13, epsrel=1e-13)[0]
    theta = np.arange(4096) * (2*np.pi/4096)
    density = 1 + 2 * np.sum(
        coefficients[:, None] * np.cos(ks * theta[None, :]), axis=0)
    # Local equal slow weights p0=p1=1/2: analytic leading gap is delta²D²/32.
    risk = np.mean(0.5 * density / (1+density))
    leading_gap = delta*delta*d_value*d_value/32
    return {
        "delta": delta,
        "band": band,
        "harmonics": harmonics,
        "D_formula": float(d_value),
        "first_fourier_coefficient": float(coefficients[0]),
        "first_order_coefficient": float(-delta*d_value/2),
        "first_coefficient_relative_error": float(
            abs(coefficients[0]+delta*d_value/2)/(delta*d_value/2)),
        "density_minimum": float(density.min()),
        "density_maximum": float(density.max()),
        "density_mean": float(density.mean()),
        "local_risk_gap": float(0.25-risk),
        "leading_local_risk_gap": float(leading_gap),
        "gap_over_leading": float((0.25-risk)/leading_gap),
        "last_retained_harmonic": float(abs(coefficients[-1])),
        "coefficients": coefficients.tolist(),
    }


def main():
    rows = [response(delta) for delta in (0.02, 0.05, 0.1, 0.2)]
    comparison = response(0.1, band=32)
    residual = float(np.max(np.abs(
        np.array(comparison["coefficients"]) - np.array(rows[2]["coefficients"]))))
    result = {
        "analytic_source_blob": "c22972f64af2276be112be5378467986d201d616",
        "parameters": {"sigma": 1, "s": 0.5, "rho": 0.5,
                       "m": 1.0, "A0": 0.25},
        "method": "DOP853 for the finite Fourier hierarchy; independent quadrature of CAM10",
        "scope": "Cell response and local perspective expansion only; not a kinetic proof or target counterexample",
        "band_32_to_48_coefficient_difference_at_delta_0_1": residual,
        "rows": rows,
    }
    output = Path(__file__).with_name("cam_periodic_response_results.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(output), "band_difference": residual,
                      "rows": [{key: row[key] for key in
                                ("delta", "D_formula", "first_coefficient_relative_error",
                                 "local_risk_gap", "gap_over_leading", "density_minimum")}
                               for row in rows]}, indent=2))


if __name__ == "__main__":
    main()
