"""Exercise successful and timeout returns of the floating adaptive MILP.

Random costs test the solver interface only; they are not kinetic costs.
The timed run may finish on faster hardware. Bound direction is checked
whenever both an incumbent and a finite global bound are returned.
"""
import json
from pathlib import Path

import numpy as np

from signed_mass_box_duality_probe_20261026b import adaptive_dual_milp


def main():
    toy = np.array([[0., 1., 1.], [1., 10., 10.], [1., 10., 10.]])
    exact = adaptive_dual_milp(toy, np.array([1.]), 1., 2.)
    assert exact["success"] and abs(exact["value"] - 2) < 1e-12
    assert abs(exact["solver_upper"] - 2) < 1e-12
    seed, n = 20261026, 25
    rng = np.random.default_rng(seed)
    cost = rng.uniform(-2, 2, (2 * n + 1, 2 * n + 1))
    cost[0, 0] = 0
    cost[1:, 0] = rng.uniform(.2, 1.5, 2 * n)
    cost[0, 1:] = rng.uniform(.2, 1.5, 2 * n)
    reports = {"exact_toy": exact}
    for label, limit in [("empty_incumbent_timeout", 0.), ("bounded_timeout", .2)]:
        result = adaptive_dual_milp(cost, np.ones(n), 1., 2., time_limit=limit)
        assert result["status"] in (0, 1)
        if result["value"] is not None and result["solver_upper"] is not None:
            assert result["solver_upper"] >= result["value"] - 1e-7
        reports[label] = result
    output = {
        "status": "floating solver-interface checks only; no certificate",
        "random_seed": seed, "positive_bin_count": n,
        "bound_direction": "solver_upper = - minimization mip_dual_bound; value = - incumbent fun",
        "results": reports,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2))
    print(json.dumps({name: {key: result[key] for key in
                            ["status", "success", "value", "solver_upper",
                             "has_incumbent", "has_finite_upper"]}
                      for name, result in reports.items()}, indent=2))


if __name__ == "__main__":
    main()
