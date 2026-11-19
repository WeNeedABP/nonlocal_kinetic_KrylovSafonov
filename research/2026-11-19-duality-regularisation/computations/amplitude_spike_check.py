"""Numerically reconstruct the exact scalar Gaussian-amplitude counterexample.

The proof is in notes/mollification_gaussian_amplitude_band_spike_counterexamples.md.
The Gaussian heat kernel has variance 2t. This script avoids tiny epsilon
by dividing both exact quantities by epsilon before numerical integration.
"""

import math

from scipy.integrate import quad
from scipy.special import expit


def reconstruct(order):
    integrand = lambda s: (
        expit(s) * expit(-s) ** 2 * math.exp(-s * s / (4 * order))
    )
    fisher = math.sqrt(order) / (2 * math.sqrt(math.pi)) * quad(
        integrand, -100, 100, epsabs=1e-12
    )[0]
    norm = 1 / math.sqrt(2 * math.pi)
    small = quad(
        lambda z: expit(order + 2 * math.sqrt(order) * z)
        * math.exp(-z * z / 2)
        * norm,
        -12,
        12,
        epsabs=1e-12,
    )[0]
    large = quad(
        lambda z: expit(-order / 2 + math.sqrt(order) * z)
        * math.exp(-z * z / 2)
        * norm,
        -12,
        12,
        epsabs=1e-12,
    )[0]
    drop = small - large
    return fisher, drop, fisher / (drop * math.sqrt(order))


if __name__ == "__main__":
    for order in (4.0, 16.0, 64.0, 256.0):
        fisher, drop, ratio = reconstruct(order)
        print(
            f"L={order:g}  tF/epsilon={fisher:.9g}  "
            f"band_drop/epsilon={drop:.9g}  ratio/sqrt(L)={ratio:.9g}"
        )
    print("Proved limiting coefficient:", 1 / (4 * math.sqrt(math.pi)))
