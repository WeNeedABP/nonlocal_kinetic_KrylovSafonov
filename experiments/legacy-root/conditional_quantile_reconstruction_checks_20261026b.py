"""Floating reconstruction tests for CBQ; no outward-arithmetic claim."""
import itertools
import json
from pathlib import Path

import numpy as np
from fractional_sync_mass_duality_20261026b import fractional_sync_dual_milp
from signed_mass_box_duality_probe_20261026b import primal


def envelopes(mu, a, upper, u):
    return (mu * a * u / (a * u + upper * (1 - u)),
            mu * upper * u / (upper * u + a * (1 - u)))


def main():
    rng = np.random.default_rng(7142610)
    a, upper, mu = .7, 1.6, 1.3
    u = np.linspace(0, 1, 1001)
    envelope_error = fixed_mass_error = extracted_error = 0.
    for _ in range(250):
        edges = np.r_[0., np.sort(rng.uniform(0, mu, 20)), mu]
        density = rng.uniform(a, upper, len(edges) - 1)
        cumulative = np.r_[0., np.cumsum(density * np.diff(edges))]
        total = cumulative[-1]
        quantile = np.interp(u * total, cumulative, edges)
        lo, hi = envelopes(mu, a, upper, u)
        envelope_error = max(envelope_error, float(np.max(lo - quantile)),
                             float(np.max(quantile - hi)))
        fixed_lo = np.maximum(u * total / upper, mu - (1 - u) * total / a)
        fixed_hi = np.minimum(u * total / a, mu - (1 - u) * total / upper)
        fixed_mass_error = max(fixed_mass_error, float(np.max(fixed_lo - quantile)),
                               float(np.max(quantile - fixed_hi)))
        theta = rng.uniform(0, .98)
        removal = rng.uniform(0, theta * a)
        remaining = np.r_[0., np.cumsum((density - removal) * np.diff(edges))]
        residual_quantile = np.interp(u * remaining[-1], remaining, edges)
        lo, hi = envelopes(mu, (1 - theta) * a, upper - theta * a, u)
        extracted_error = max(extracted_error, float(np.max(lo - residual_quantile)),
                              float(np.max(residual_quantile - hi)))

    sharpness_error = 0.
    for rank in [.01, .1, .25, .5, .8, .99]:
        lo, hi = envelopes(mu, a, upper, rank)
        sharpness_error = max(sharpness_error,
            abs(upper * lo - rank * (upper * lo + a * (mu - lo))),
            abs(a * hi - rank * (a * hi + upper * (mu - hi))))

    matrix_cases = []
    bin_masses = np.array([.8, 1.1])
    total_padding = 4 * upper * np.sum(bin_masses) + 1
    for case in range(4):
        cost = rng.normal(size=(5, 5))
        cost[0, 0] = 0.
        for theta in [0., .25, .5, .9, 1.]:
            result = fractional_sync_dual_milp(cost, bin_masses, a, upper,
                                               sync_fraction=theta)
            values = []
            for vertex in itertools.product([a, upper], repeat=4):
                left_positive = bin_masses * vertex[:2]
                right_positive = bin_masses * vertex[2:]
                left = np.r_[left_positive, left_positive]
                right = np.r_[right_positive, right_positive]
                caps = theta * a * np.tile(bin_masses, 2)
                values.append(primal(cost, left, right, total_padding,
                                     sync_cap=caps if theta else None))
            matrix_cases.append({"case": case, "theta": theta,
                                 "milp": result["value"],
                                 "exhaustive_vertex_primal": max(values),
                                 "error": abs(result["value"] - max(values))})

    report = {
        "status": "floating reconstruction checks; no physical certificate",
        "seed": 7142610,
        "piecewise_constant_density_cases": 250,
        "ranks_per_density": len(u),
        "max_universal_quantile_violation": envelope_error,
        "max_fixed_mass_quantile_violation": fixed_mass_error,
        "max_partial_extraction_quantile_violation": extracted_error,
        "max_bang_bang_sharpness_equation_error": sharpness_error,
        "fractional_capacity_cases": matrix_cases,
        "max_fractional_capacity_objective_difference": max(r["error"] for r in matrix_cases),
    }
    assert max(envelope_error, fixed_mass_error, extracted_error, sharpness_error) < 1e-12
    assert report["max_fractional_capacity_objective_difference"] < 1e-8
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "fractional_capacity_cases"}, indent=2))


if __name__ == "__main__":
    main()
