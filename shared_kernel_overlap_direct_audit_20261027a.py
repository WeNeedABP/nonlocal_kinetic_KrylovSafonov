"""Independent dense-matrix audit of the shared-kernel finite diagnostic.

This checks the implemented finite chain, not continuum convergence or
optimality. The explicit matrix contains one absorbing cemetery and uses
uncentered decoder values, independently checking the production code's
cemetery centering and reverse coordinate sweep.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from shared_kernel_overlap_probe_20261027a import PairChain, PairConfig


def transition(pair, policy, n):
    b, cfg = pair.base, pair.cfg
    states = b.nx * b.nv
    matrix = np.zeros((states + 1, states + 1))
    matrix[-1, -1] = 1.0
    controls = [np.where(pair.unpack(policy, n, j), cfg.upper, cfg.lower)
                for j in range(b.nm + 1)]
    for ix in range(b.nx):
        for jv in range(b.nv):
            source = ix * b.nv + jv
            stay = 1.0
            tail = 2 * b.dt * b.tail_rate * controls[-1][ix, jv]
            matrix[source, -1] += tail
            stay -= tail
            destinations = []
            for mi, rate in enumerate(b.rates):
                probability = b.dt * rate * controls[mi][ix, jv]
                stay -= 2 * probability
                destinations.extend(((jv - mi - 1, probability),
                                     (jv + mi + 1, probability)))
            destinations.append((jv, stay))
            for target_v, probability in destinations:
                if 0 <= target_v < b.nv:
                    target_x = ix + int(b.vel_index[target_v])
                    if 0 <= target_x < b.nx:
                        matrix[source, target_x * b.nv + target_v] += probability
                        continue
                matrix[source, -1] += probability
    return matrix


def dense_evaluate(pair, policy, reward, dead_reward):
    b, cfg = pair.base, pair.cfg
    states = b.nx * b.nv
    masses = np.zeros((2, states + 1))
    masses[:, :-1] = pair.initial.reshape(2, states)
    projected = []
    dead = []
    objective = 0.0
    row_error = 0.0
    minimum = 1.0
    for n in range(b.nt):
        phase = masses[:, :-1].reshape(2, b.nx, b.nv)
        projected.append(phase.sum(axis=2))
        dead.append(masses[:, -1].copy())
        current = np.r_[np.repeat(reward[n], b.nv), dead_reward[n]]
        objective += b.dt * np.dot(masses[1] - masses[0], current)
        objective += (cfg.survival_bonus * b.dt * pair.window[n]
                      * masses[:, :-1].sum())
        matrix = transition(pair, policy, n)
        row_error = max(row_error, float(np.max(np.abs(matrix.sum(axis=1) - 1))))
        minimum = min(minimum, float(matrix.min()))
        masses = masses @ matrix
    return (float(objective), np.stack(projected, axis=1),
            np.stack(dead, axis=1), row_error, minimum)


def main():
    cfg = PairConfig(sigma=0.7, lower=0.25, upper=2.0,
                     dv=1.0, vmax=2.0, horizon=0.3, tmin=0.1,
                     separation=1.0, initial_inner=0.5,
                     initial_outer=1.5, initial_policy="random",
                     seed=271027, cfl=0.9, small_jumps="second_moment")
    pair = PairChain(cfg)
    b = pair.base
    old = pair.initial_policy()
    projection, cemetery, signed, total, checks = pair.forward(old)
    rng = np.random.default_rng(271028)
    reward = rng.uniform(-1, 1, (b.nt, b.nx))
    dead_reward = rng.uniform(-1, 1, b.nt)
    reward[~pair.window] = 0
    dead_reward[~pair.window] = 0
    old_value, dense_p, dense_d, row_error, minimum = dense_evaluate(
        pair, old, reward, dead_reward)
    forward_error = max(float(np.max(np.abs(projection - dense_p))),
                        float(np.max(np.abs(cemetery - dense_d))))
    new, backward_value, changed = pair.backward_sweep(
        old, signed, total, reward, dead_reward)
    new_value, new_p, new_d, _, _ = dense_evaluate(pair, new, reward, dead_reward)
    # Reconstruct each hybrid policy in the exact reverse update order.
    hybrid = old.copy()
    previous = old_value
    gains = []
    for n in range(b.nt - 1, -1, -1):
        hybrid[n] = new[n]
        value = dense_evaluate(pair, hybrid, reward, dead_reward)[0]
        gains.append(value - previous)
        previous = value
    optimized_decoder = pair.statistics(new_p, new_d)["full_objective"]
    result = {
        "scope": "Independent explicit finite transition-matrix and hybrid-policy audit only",
        "grid": {"nt": b.nt, "nx": b.nx, "nv": b.nv, "nm": b.nm},
        "row_sum_error": row_error,
        "minimum_transition_probability": minimum,
        "production_vs_dense_forward_error": forward_error,
        "centered_backward_vs_uncentered_dense_error": abs(backward_value - new_value),
        "reverse_slice_gains": gains,
        "whole_policy_gain": new_value - old_value,
        "decoder_gain_from_bounded_test": optimized_decoder - new_value,
        "changed_policy_bits": changed,
        "production_forward_checks": checks,
    }
    assert row_error < 1e-12
    assert minimum >= -1e-14
    assert forward_error < 1e-12
    assert abs(backward_value - new_value) < 1e-12
    assert min(gains) >= -1e-12
    assert optimized_decoder >= new_value - 1e-12
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
