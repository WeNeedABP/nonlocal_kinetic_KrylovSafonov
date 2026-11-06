"""Fixed fractional common-floor capacities: research copy of root dual.
Only zero-cost capacity is multiplied by theta; original paired mass
bounds remain[a,A]. Used with widened residual-shape quantile envelopes.
"""
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
def fractional_sync_dual_milp(cost, mu, a, upper, sync_fraction=0.):
    if not 0<=sync_fraction<=1:raise ValueError("Sync fraction outside[0,1]")
    sync=sync_fraction>0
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
        caps = sync_fraction * a * np.tile(mu, 2)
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
