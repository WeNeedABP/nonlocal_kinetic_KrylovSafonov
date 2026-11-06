"""Independent finite-matrix diagnostic: paired-mass robust transport dual.

Compares exhaustive mass-box vertices with a positive-part dual MILP.
Inputs include point samples and analytic interval extrema evaluated in
floating arithmetic. They are NOT outward-arithmetic certificates.
This checks the finite optimization formulation, not a kinetic sign theorem.
"""
import itertools
import json
import time
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, milp


def primal(cost, left, right, total, sync_cap=None):
    n = len(left)
    rows = np.r_[total - sum(left), left]
    cols = np.r_[total - sum(right), right]
    ne = (n + 1) ** 2
    nextra = n if sync_cap is not None else 0
    mat = np.zeros((2 * (n + 1), ne + nextra))
    for i in range(n + 1):
        for j in range(n + 1):
            k = i * (n + 1) + j
            mat[i, k] = 1
            mat[n + 1 + j, k] = 1
    if sync_cap is not None:
        for i in range(n):
            mat[i + 1, ne + i] = 1
            mat[n + 2 + i, ne + i] = 1
    bounds = [(0, None)] * ne
    if sync_cap is not None:
        bounds += [(0, float(cap)) for cap in sync_cap]
    result = linprog(np.r_[cost.ravel(), np.zeros(nextra)], A_eq=mat,
                     b_eq=np.r_[rows, cols], bounds=bounds, method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    return float(result.fun)


def dual_milp(cost, mu, a, upper, sync=False):
    n = len(mu)
    ns = 2 * n
    # Potentials: left positive/negative, then right positive/negative.
    npot = 2 * ns
    ngroup = 2 * n
    base_nvar = npot + 2 * ngroup
    nvar = base_nvar + (ns if sync else 0)
    up_left = cost[1:, 0]
    up_right = cost[0, 1:]
    low_left = np.minimum(up_left, np.min(cost[1:, 1:] - up_right[None, :], axis=1))
    low_right = np.minimum(up_right, np.min(cost[1:, 1:] - up_left[:, None], axis=0))
    pot_low = np.r_[low_left, low_right]
    pot_up = np.r_[up_left, up_right]
    groups = [(i, i + n) for i in range(n)]
    groups += [(ns + i, ns + i + n) for i in range(n)]
    gl = np.array([pot_low[i] + pot_low[j] for i, j in groups])
    gu = np.array([pot_up[i] + pot_up[j] for i, j in groups])
    low = np.r_[pot_low, np.zeros(2 * ngroup)]
    high = np.r_[pot_up, np.maximum(gu, 0), np.ones(ngroup)]
    if sync:
        low = np.r_[low, np.zeros(ns)]
        high = np.r_[high, np.maximum(up_left + up_right, 0)]
    objective = np.zeros(nvar)
    masses = np.tile(mu, 2)
    constraints, rhs = [], []
    for i in range(ns):
        for j in range(ns):
            row = np.zeros(nvar)
            row[i] = row[ns + j] = 1
            constraints.append(row)
            rhs.append(cost[i + 1, j + 1])
    for k, (i, j) in enumerate(groups):
        z, binary = npot + k, npot + ngroup + k
        objective[i] = objective[j] = -a * masses[k]
        objective[z] = -(upper - a) * masses[k]
        row = np.zeros(nvar)
        row[i] = row[j] = 1
        row[z] = -1
        constraints.append(row)
        rhs.append(0)
        row = np.zeros(nvar)
        row[z], row[binary] = 1, -max(gu[k], 0)
        constraints.append(row)
        rhs.append(0)
        row = np.zeros(nvar)
        row[z], row[i], row[j], row[binary] = 1, -1, -1, -gl[k]
        constraints.append(row)
        rhs.append(-gl[k])
    if sync:
        caps = a * np.tile(mu, 2)
        for i in range(ns):
            h = base_nvar + i
            objective[h] = caps[i]
            row = np.zeros(nvar)
            row[i] = row[ns + i] = 1
            row[h] = -1
            constraints.append(row)
            rhs.append(0)
    integrality = np.r_[np.zeros(npot + ngroup), np.ones(ngroup),
                        np.zeros(ns if sync else 0)]
    result = milp(objective, integrality=integrality,
                  bounds=Bounds(low, high),
                  constraints=LinearConstraint(np.array(constraints), -np.inf, np.array(rhs)),
                  options={"mip_rel_gap": 1e-10, "time_limit": 60})
    if not result.success:
        raise RuntimeError(result.message)
    return {"value": float(-result.fun),
            "solver_upper": float(-result.mip_dual_bound),
            "nodes": int(result.mip_node_count),
            "group_potentials": [float(result.x[i] + result.x[j]) for i, j in groups]}


def adaptive_dual_milp(cost, mu, a, upper, *, time_limit=60, mip_rel_gap=1e-10,
                       c_transform_bounds=None):
    """Worst paired masses with c(m,n)=max(a*mu,m+n-upper*mu).

    Exact finite-matrix formulation from MCC2--3, evaluated in floating
    arithmetic. A maximizing incumbent alone is not an upper certificate.
    Existing ``dual_milp`` remains unchanged for callers using that API.
    At a solver limit, ``value`` (maximization incumbent/lower bound)
    and ``solver_upper`` (global maximization upper bound) are nullable.
    They must not be interchanged; neither is an outward-rounding proof.
    Optional c_transform_bounds="adjacent" or "all" adds exact
    optimum-preserving row/column difference bounds (CRT). Default off.
    """
    n = len(mu)
    ns, npot = 2 * n, 4 * n
    t_start = npot
    left_bit_start = t_start + n
    right_bit_start = left_bit_start + n
    h_start = right_bit_start + n
    nvar = h_start + ns
    up_left, up_right = cost[1:, 0], cost[0, 1:]
    low_left = np.minimum(up_left, np.min(cost[1:, 1:] - up_right[None, :], axis=1))
    low_right = np.minimum(up_right, np.min(cost[1:, 1:] - up_left[:, None], axis=0))
    pot_low, pot_up = np.r_[low_left, low_right], np.r_[up_left, up_right]
    left_groups = [(i, i + n) for i in range(n)]
    right_groups = [(ns + i, ns + i + n) for i in range(n)]
    left_low = np.array([sum(pot_low[list(pair)]) for pair in left_groups])
    right_low = np.array([sum(pot_low[list(pair)]) for pair in right_groups])
    left_up = np.array([sum(pot_up[list(pair)]) for pair in left_groups])
    right_up = np.array([sum(pot_up[list(pair)]) for pair in right_groups])
    t_up = np.maximum(np.maximum(left_up, right_up), 0)
    h_up = np.maximum(up_left + up_right, 0)
    low = np.r_[pot_low, np.zeros(n + 2 * n + ns)]
    high = np.r_[pot_up, t_up, np.ones(2 * n), h_up]
    objective = np.zeros(nvar)
    objective[:npot] = -a * np.tile(mu, 4)
    objective[t_start:t_start + n] = -(upper - a) * mu
    objective[h_start:] = a * np.tile(mu, 2)
    constraints, rhs = [], []

    def add(entries, bound):
        row = np.zeros(nvar)
        for index, value in entries:
            row[index] += value
        constraints.append(row)
        rhs.append(bound)

    for i in range(ns):
        for j in range(ns):
            add([(i, 1), (ns + j, 1)], cost[i + 1, j + 1])
        # Negative positive-part penalty: its epigraph is minimized by
        # the maximizing dual objective, so no binary is required.
        add([(i, 1), (ns + i, 1), (h_start + i, -1)], 0)
    if c_transform_bounds in (None, False):
        pairs = []
        tightening_mode = None
    elif c_transform_bounds == "adjacent":
        # Positive bins followed by reflected negatives is the existing
        # paired-sign layout. Reverse the negative half for physical order.
        order = list(range(ns - 1, n - 1, -1)) + list(range(n))
        pairs = [(i, k) for i, k in zip(order, order[1:])]
        pairs += [(k, i) for i, k in pairs.copy()]
        tightening_mode = "adjacent"
    elif c_transform_bounds == "all":
        pairs = [(i, k) for i in range(ns) for k in range(ns) if i != k]
        tightening_mode = "all"
    else:
        raise ValueError("c_transform_bounds must be None, 'adjacent', or 'all'")
    for i, k in pairs:
        # Compared nodes are NONNULL, but every maximum includes the null
        # opposite coordinate. nextafter rounds the fixed-matrix difference
        # bounds outward; it does not certify the physical input costs.
        row_upper = float(np.max(np.nextafter(cost[i + 1, :] - cost[k + 1, :], np.inf)))
        col_upper = float(np.max(np.nextafter(cost[:, i + 1] - cost[:, k + 1], np.inf)))
        add([(i, 1), (k, -1)], row_upper)
        add([(ns + i, 1), (ns + k, -1)], col_upper)
    for i, (left_pair, right_pair) in enumerate(zip(left_groups, right_groups)):
        t = t_start + i
        left_bit, right_bit = left_bit_start + i, right_bit_start + i
        left_big_m, right_big_m = t_up[i] - left_low[i], t_up[i] - right_low[i]
        add([(left_pair[0], 1), (left_pair[1], 1), (t, -1)], 0)
        add([(right_pair[0], 1), (right_pair[1], 1), (t, -1)], 0)
        add([(t, 1), (left_pair[0], -1), (left_pair[1], -1),
             (left_bit, left_big_m)], left_big_m)
        add([(t, 1), (right_pair[0], -1), (right_pair[1], -1),
             (right_bit, right_big_m)], right_big_m)
        add([(t, 1), (left_bit, -t_up[i]), (right_bit, -t_up[i])], 0)
        add([(left_bit, 1), (right_bit, 1)], 1)
    integrality = np.zeros(nvar)
    integrality[left_bit_start:h_start] = 1
    result = milp(objective, integrality=integrality,
                  bounds=Bounds(low, high),
                  constraints=LinearConstraint(np.array(constraints), -np.inf, np.array(rhs)),
                  options={"mip_rel_gap": mip_rel_gap, "time_limit": time_limit})
    if result.status not in (0, 1):
        raise RuntimeError(result.message)
    groups = left_groups + right_groups
    incumbent = getattr(result, "fun", None)
    minimum_lower = getattr(result, "mip_dual_bound", None)
    has_incumbent = (incumbent is not None and np.isfinite(incumbent)
                     and result.x is not None and np.all(np.isfinite(result.x)))
    has_bound = minimum_lower is not None and np.isfinite(minimum_lower)
    choices, potentials = None, None
    if has_incumbent:
        choices = []
        for i in range(n):
            if result.x[left_bit_start + i] > .5:
                choices.append([upper, a])
            elif result.x[right_bit_start + i] > .5:
                choices.append([a, upper])
            else:
                choices.append([a, a])
        potentials = [float(result.x[i] + result.x[j]) for i, j in groups]
    node_count = getattr(result, "mip_node_count", None)
    # SciPy minimizes minus the desired objective: a MINIMIZATION lower
    # bound becomes a MAXIMIZATION upper bound after negation.
    return {"value": float(-incumbent) if has_incumbent else None,
            "solver_upper": float(-minimum_lower) if has_bound else None,
            "nodes": int(node_count) if node_count is not None else None,
            "group_potentials": potentials,
            "selected_mass_coefficients": choices,
            "status": int(result.status), "success": bool(result.success),
            "message": str(result.message),
            "has_incumbent": bool(has_incumbent), "has_finite_upper": bool(has_bound),
            "c_transform_bounds": tightening_mode, "difference_constraint_count": 2 * len(pairs)}


def main():
    start = time.monotonic()
    sigma, a, upper = 1.5, 1.0, 2.0
    edges = np.array([.25, .5, 1., 2.])
    mu = (edges[:-1] ** (-sigma) - edges[1:] ** (-sigma)) / sigma
    positive = np.sqrt(edges[:-1] * edges[1:])
    marks = np.r_[0., positive, -positive]
    n = len(mu)
    total = 4 * upper * sum(mu) + 1
    results = []
    for w in [-4., -3., -2., 0., 2.]:
        def g(x):
            return np.log1p((x + 3) ** 2)
        derivative = 2 * (w + 3) / (1 + (w + 3) ** 2)
        difference = marks[:, None] - marks[None, :]
        point_cost = g(w + difference) - g(w) - derivative * difference
        low = np.r_[0., edges[:-1], -edges[1:]]
        high = np.r_[0., edges[1:], -edges[:-1]]
        if abs(derivative) < 1e-15:
            critical = [-w - 3]
        else:
            root = np.sqrt(max(0., 1 - derivative ** 2))
            critical = [(1 + root) / derivative - w - 3,
                        (1 - root) / derivative - w - 3]
        interval_cost = np.zeros_like(point_cost)
        for i in range(len(marks)):
            for j in range(len(marks)):
                lo, hi = low[i] - high[j], high[i] - low[j]
                choices = [lo, hi] + [x for x in critical if lo <= x <= hi]
                interval_cost[i, j] = max(float(g(w + x) - g(w) - derivative * x)
                                           for x in choices)
        for kind, cost in [("point", point_cost), ("analytic_interval_float", interval_cost)]:
            for sync in [False, True]:
                candidates = []
                for bits in itertools.product([a, upper], repeat=2 * n):
                    left = mu * np.array(bits[:n])
                    right = mu * np.array(bits[n:])
                    candidates.append(primal(cost, np.tile(left, 2), np.tile(right, 2), total,
                                             a * np.tile(mu, 2) if sync else None))
                exact_vertices = max(candidates)
                dual = dual_milp(cost, mu, a, upper, sync=sync)
                error = abs(exact_vertices - dual["value"])
                if error > 1e-7:
                    raise AssertionError((w, kind, sync, exact_vertices, dual, error))
                results.append({"angle": w, "cost_kind": kind, "sync_floor": sync,
                                "vertices": len(candidates),
                                "vertex_maximum": exact_vertices, "dual": dual,
                                "absolute_difference": error})
            adaptive_candidates, three_choice_candidates = [], []
            for bits in itertools.product([a, upper], repeat=2 * n):
                left = mu * np.array(bits[:n])
                right = mu * np.array(bits[n:])
                caps = np.maximum(a * mu, left + right - upper * mu)
                value = primal(cost, np.tile(left, 2), np.tile(right, 2), total,
                               np.tile(caps, 2))
                adaptive_candidates.append(value)
                if all(not (bits[i] == upper and bits[n + i] == upper) for i in range(n)):
                    three_choice_candidates.append(value)
            adaptive_vertices = max(adaptive_candidates)
            three_choice_maximum = max(three_choice_candidates)
            adaptive = adaptive_dual_milp(cost, mu, a, upper)
            error = abs(adaptive_vertices - adaptive["value"])
            reduced_error = abs(adaptive_vertices - three_choice_maximum)
            if max(error, reduced_error) > 1e-7:
                raise AssertionError((w, kind, "adaptive", adaptive_vertices,
                                      three_choice_maximum, adaptive, error))
            results.append({"angle": w, "cost_kind": kind,
                            "sync_floor": "mass_conditioned",
                            "vertices": len(adaptive_candidates),
                            "three_choice_vertices": len(three_choice_candidates),
                            "vertex_maximum": adaptive_vertices,
                            "three_choice_maximum": three_choice_maximum,
                            "three_choice_absolute_difference": reduced_error,
                            "dual": adaptive, "absolute_difference": error})
    report = {"status": "finite floating optimization check only; interval costs lack outward arithmetic; tails and global sign excluded",
              "sigma": sigma, "lower": a, "upper": upper,
              "positive_edges": edges.tolist(), "results": results,
              "case_count": len(results),
              "maximum_absolute_difference": max(r["absolute_difference"] for r in results),
              "elapsed_seconds": time.monotonic() - start}
    Path("signed_mass_box_duality_probe_20261026b.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
