"""Independent floating checks of FTC3, not a mathematical certificate."""
import itertools
import json
from pathlib import Path

import numpy as np
from mass_box_chord_tightening_20261026b import adaptive_dual_milp


def main():
    rng = np.random.default_rng(992877)
    max_feas = max_chord = max_sat = 0.0
    count = 7
    marks = np.r_[0., np.arange(1, 4), -np.arange(1, 4)]
    order = np.argsort(marks)
    for _ in range(200):
        cost = rng.normal(size=(count, count))
        cost[0, 0] = 0
        psi = np.r_[0., cost[0, 1:] - rng.exponential(size=count - 1)]
        phi = np.min(cost - psi[None, :], axis=1)
        assert phi[0] == 0
        new_psi = np.min(cost - phi[:, None], axis=0)
        assert new_psi[0] == 0
        max_feas = max(max_feas, float(np.max(phi[:, None] + new_psi[None, :] - cost)))
        max_sat = max(max_sat, float(np.max(abs(np.min(cost - new_psi[None, :], axis=1) - phi))))
        for i, k, ell in itertools.combinations(order, 3):
            theta = (marks[ell] - marks[k]) / (marks[ell] - marks[i])
            row_residual = theta * phi[i] + (1 - theta) * phi[ell] - phi[k]
            row_residual -= np.max(theta * cost[i] + (1 - theta) * cost[ell] - cost[k])
            col_residual = theta * new_psi[i] + (1 - theta) * new_psi[ell] - new_psi[k]
            col_residual -= np.max(theta * cost[:, i] + (1 - theta) * cost[:, ell] - cost[:, k])
            max_chord = max(max_chord, float(row_residual), float(col_residual))
    differences = []
    for _ in range(10):
        cost = rng.normal(size=(count, count))
        cost[0, 0] = 0
        baseline = adaptive_dual_milp(cost, np.ones(3), .7, 1.6)
        for mode in ["adjacent", "multiscale"]:
            result = adaptive_dual_milp(cost, np.ones(3), .7, 1.6,
                                       chord_marks=marks, chord_mode=mode)
            differences.append(abs(baseline["value"] - result["value"]))
    report = {
        "status": "floating diagnostic only; exact proof is FTC3",
        "seed": 992877,
        "random_c_transform_cases": 200,
        "all_triples_each_case": 35,
        "null_included": True,
        "max_feasibility_error": max_feas,
        "max_mutual_saturation_error": max_sat,
        "max_chord_error": max_chord,
        "random_milp_cases": 10,
        "modes": ["adjacent", "multiscale"],
        "max_milp_value_difference": max(differences),
    }
    assert max_feas < 1e-12 and max_sat < 1e-12 and max_chord < 1e-12
    assert max(differences) < 1e-8
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
