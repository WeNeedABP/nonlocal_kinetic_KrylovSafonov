"""Compare optional CRT bounds with saved exhaustive finite-matrix values.

Uses the same point and analytic-interval floating costs as the parent
duality probe; no outward physical-cell certificate is asserted.
"""
import json
import time
from pathlib import Path

import numpy as np

from signed_mass_box_duality_probe_20261026b import adaptive_dual_milp


def main():
    saved = json.loads(Path("signed_mass_box_duality_probe_20261026b.json").read_text())
    sigma, a, upper = saved["sigma"], saved["lower"], saved["upper"]
    edges = np.array(saved["positive_edges"])
    mu = (edges[:-1] ** (-sigma) - edges[1:] ** (-sigma)) / sigma
    positive = np.sqrt(edges[:-1] * edges[1:])
    marks = np.r_[0., positive, -positive]
    low = np.r_[0., edges[:-1], -edges[1:]]
    high = np.r_[0., edges[1:], -edges[:-1]]
    records, start = [], time.monotonic()
    for old in saved["results"]:
        if old["sync_floor"] != "mass_conditioned":
            continue
        w = old["angle"]
        g = lambda x: np.log1p((x + 3) ** 2)
        ell = 2 * (w + 3) / (1 + (w + 3) ** 2)
        diff = marks[:, None] - marks[None, :]
        cost = g(w + diff) - g(w) - ell * diff
        if old["cost_kind"] != "point":
            if abs(ell) < 1e-15:
                critical = [-w - 3]
            else:
                root = np.sqrt(max(0., 1 - ell ** 2))
                critical = [(1 + root) / ell - w - 3, (1 - root) / ell - w - 3]
            for i in range(len(marks)):
                for j in range(len(marks)):
                    lo, hi = low[i] - high[j], high[i] - low[j]
                    points = [lo, hi] + [x for x in critical if lo <= x <= hi]
                    cost[i, j] = max(float(g(w + x) - g(w) - ell * x) for x in points)
        for mode in ["adjacent", "all"]:
            case_start = time.monotonic()
            result = adaptive_dual_milp(cost, mu, a, upper, c_transform_bounds=mode)
            error = abs(result["value"] - old["vertex_maximum"])
            assert error < 1e-7, (w, old["cost_kind"], mode, error)
            records.append({"angle": w, "cost_kind": old["cost_kind"], "mode": mode,
                            "value": result["value"], "exhaustive_value": old["vertex_maximum"],
                            "absolute_difference": error, "nodes": result["nodes"],
                            "constraints_added": result["difference_constraint_count"],
                            "elapsed_seconds": time.monotonic() - case_start})
    report = {"status": "floating finite-matrix optimum preservation check; no physical certificate",
              "results": records,
              "maximum_absolute_difference": max(r["absolute_difference"] for r in records),
              "elapsed_seconds": time.monotonic() - start}
    Path(__file__).with_suffix(".json").write_text(json.dumps(report, indent=2))
    print({key: report[key] for key in ["maximum_absolute_difference", "elapsed_seconds"]})


if __name__ == "__main__":
    main()
