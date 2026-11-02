"""Research diagnostic: does a convex latent age-like addition preserve Fisher?

This is a static Gaussian experiment, not an actual kinetic law.  The
candidate extra structure is b_i = kappa (n_i/m_i)^2 m_i.  A counterexample
here rules out a purely convex-label proof of Fisher monotonicity.
"""

import json
import numpy as np

rng = np.random.default_rng(20261102)
grid = np.linspace(-20.0, 20.0, 1601)
target_b = 0.001
best = None

for batch in range(160):
    batch_size, atoms = 24, 4
    locations = rng.uniform(-8.0, 8.0, (batch_size, atoms))
    old = np.exp(rng.uniform(-15.0, 0.0, (batch_size, atoms)))
    old /= old.sum(axis=1, keepdims=True)
    recent = np.exp(rng.uniform(-15.0, 0.0, (batch_size, atoms)))
    recent /= recent.sum(axis=1, keepdims=True)
    ratio = recent / old
    addition = old * ratio**2
    addition *= target_b / addition.sum(axis=1, keepdims=True)
    delta = grid[None, None, :] - locations[:, :, None]
    density = np.exp(-0.5 * delta**2) / np.sqrt(2.0 * np.pi)
    derivative = -delta * density
    m = np.einsum('bi,bij->bj', old, density)
    mp = np.einsum('bi,bij->bj', old, derivative)
    n = np.einsum('bi,bij->bj', recent, density)
    np_ = np.einsum('bi,bij->bj', recent, derivative)
    b = np.einsum('bi,bij->bj', addition, density)
    bp = np.einsum('bi,bij->bj', addition, derivative)
    j = (m + n) * ((mp + np_) / (m + n) - mp / m)**2
    j_added = (m + n + b) * (
        (mp + np_ + bp) / (m + n + b) - mp / m
    )**2
    increment = np.trapezoid(j_added - j, grid, axis=1)
    winner = int(np.argmin(increment))
    value = float(increment[winner])
    if best is None or value < best['increment']:
        best = {
            'increment': value,
            'increment_per_added_mass': value / target_b,
            'locations': locations[winner].tolist(),
            'old_masses': old[winner].tolist(),
            'recent_masses': recent[winner].tolist(),
            'addition_masses': addition[winner].tolist(),
            'added_mass': target_b,
            'seed': 20261102,
            'samples': (batch + 1) * batch_size,
        }

print(json.dumps(best, indent=2))
