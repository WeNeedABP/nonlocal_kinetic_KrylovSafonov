"""An exact finite-matrix strictness example, evaluated in floating arithmetic.

No physical-cell or kinetic generator certificate is asserted. The
integer example distinguishes adaptive common capacity from fixed floor.
"""
import itertools
import json
from pathlib import Path

import numpy as np

from signed_mass_box_duality_probe_20261026b import adaptive_dual_milp, dual_milp, primal


def main():
    a, upper = 1., 2.
    mu = np.array([1.])
    cost = np.array([[0., 1., 1.], [1., 10., 10.], [1., 10., 10.]])
    total = 9.
    vertices = []
    for left_mass, right_mass in itertools.product([a, upper], repeat=2):
        left, right = np.full(2, left_mass), np.full(2, right_mass)
        fixed = primal(cost, left, right, total, np.ones(2))
        cap = max(a, left_mass + right_mass - upper)
        adaptive = primal(cost, left, right, total, np.full(2, cap))
        vertices.append({"masses": [left_mass, right_mass],
                         "fixed_value": fixed, "adaptive_value": adaptive})
    fixed_dual = dual_milp(cost, mu, a, upper, sync=True)
    adaptive_dual = adaptive_dual_milp(cost, mu, a, upper)
    assert abs(max(v["fixed_value"] for v in vertices) - 4) < 1e-12
    assert abs(max(v["adaptive_value"] for v in vertices) - 2) < 1e-12
    assert abs(fixed_dual["value"] - 4) < 1e-12
    assert abs(adaptive_dual["value"] - 2) < 1e-12
    report = {"status": "finite abstract matrix strictness check; no physical cost certificate",
              "cost": cost.tolist(), "vertices": vertices,
              "fixed_dual": fixed_dual, "adaptive_dual": adaptive_dual,
              "exact_expected_worst_values": {"fixed": 4, "adaptive": 2}}
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
