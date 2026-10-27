"""Research copy of adaptive helper with exact c-transform chord constraints.
Source/formal suggestion: assignment_coupling, 2026-10-27. Finite floating
formulation only; positive 1e-12 padding is not full outward arithmetic.
Shared original helper intentionally unchanged. See its tests/provenance.
"""
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
def adaptive_dual_milp(cost, mu, a, upper, *, time_limit=60, mip_rel_gap=1e-10,
                       c_transform_bounds=None, chord_marks=None, chord_mode=None):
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
    chord_count=0
    if chord_mode is not None:
        if chord_mode not in ('adjacent','multiscale'):raise ValueError('Unknown chord mode')
        if cost[0,0]!=0:raise ValueError('Chord null saturation requires C00=0')
        marks=np.asarray(chord_marks,dtype=float)
        if len(marks)!=ns+1 or len(np.unique(marks))!=len(marks):raise ValueError('Distinct mark coordinate including null required')
        order=np.argsort(marks)
        spans=[1] if chord_mode=='adjacent' else [1,2,4,8,16,32]
        for span in spans:
          for center in range(span,len(order)-span):
            i,k,l=map(int,[order[center-span],order[center],order[center+span]])
            theta=(marks[l]-marks[k])/(marks[l]-marks[i])
            cr=theta*cost[i,:]+(1-theta)*cost[l,:]-cost[k,:]
            cc=theta*cost[:,i]+(1-theta)*cost[:,l]-cost[:,k]
            row=[(idx-1,coef) for idx,coef in [(i,theta),(l,1-theta),(k,-1)] if idx]
            col=[(ns+idx-1,coef) for idx,coef in [(i,theta),(l,1-theta),(k,-1)] if idx]
            add(row,float(np.max(cr))+1e-12*max(1.,float(np.max(abs(cr)))))
            add(col,float(np.max(cc))+1e-12*max(1.,float(np.max(abs(cc)))))
            chord_count+=2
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
            "c_transform_bounds": tightening_mode, "difference_constraint_count": 2 * len(pairs), "chord_count":chord_count,"chord_mode":chord_mode}
