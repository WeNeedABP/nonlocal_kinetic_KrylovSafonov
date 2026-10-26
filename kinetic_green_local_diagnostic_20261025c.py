"""Exploratory local-limit diagnostic for the KGP Green potential.

This uses sigma=2, outside the target's open range, and generator
T + (1/2) Delta_V. It is not evidence for a target theorem. The mixed
signs near a future focus motivated the rigorous sigma-in-(0,2) proof in
kinetic_green_focusing_obstruction_20261025c.md, which does not depend
on numerical quadrature. SciPy is needed only to reproduce this probe.
"""

from math import inf

from scipy.integrate import quad


def generator_at_unit_position(m, kappa, parallel_v, transverse_v):
    """Return a quadrature approximation to G U_0 at p=m and |X|=1."""
    velocity_norm_sq = parallel_v**2 + transverse_v**2

    def integrand(h):
        y_sq = 1 + 2 * h * parallel_v + h * h * velocity_norm_sq
        determinant = y_sq + kappa * h**3
        return (
            (m / 2)
            * h**2
            * determinant ** (-m / 2 - 2)
            * ((3 * kappa - m) * determinant + (m + 2) * y_sq)
        )

    # Splitting around the free closest-approach time improves this
    # exploratory quadrature, but supplies no rigorous error certificate.
    focus = max(0.0, -parallel_v / velocity_norm_sq) if velocity_norm_sq else 0
    if focus:
        cuts = [0, focus / 2, focus, 2 * focus, inf]
    else:
        cuts = [0, inf]
    value = 0.0
    error = 0.0
    for left, right in zip(cuts, cuts[1:]):
        part, estimate = quad(integrand, left, right, epsabs=1e-8, limit=500)
        value += part
        error += estimate
    return value - 1, error


if __name__ == "__main__":
    for dimension in (3, 6, 10):
        for kappa in (0.01, 0.1, 1.0):
            for parallel, transverse in ((-4, 0.05), (-1, 0.2), (0, 0), (0, 1), (1, 0)):
                value, error = generator_at_unit_position(
                    dimension, kappa, parallel, transverse
                )
                print(dimension, kappa, parallel, transverse, value, error)
