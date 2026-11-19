# Root audit of two finite-mode calibrations

Date: 19 November 2026 UTC. Reviewer: `/root`.

The following complete sources were read:

- BDC32, `../notes/alternative_bump_diagonal_cost_necessity.md`, blob
  **`1ca5f0c434c3155b2012d5a41a9bdad7f0bf6bd1`**.
- ICG32, `../notes/native_independent_cone_grid_occupation_calibration.md`,
  blob **`f71aa99d17c1cbe31f6bb63e836d624c4f0ba024`**.

**Verdict: NO_GAP_FOUND in their stated, separate auxiliary scopes.**
Neither source constructs a target counterexample or an admissible native
complementary pair.

## BDC32: the local bump diagonal is real

For a constant isotropic row the full generator of `cos(v_1/r)` is
`-kappa r^(-sigma) cos(v_1/r)`, with kappa finite and strictly positive.
The stated increasing exponential therefore solves the displayed
backward-generator equation exactly. On its deliberately short interval
the field remains between one half and three halves.

Writing y=v/r and a for the oscillatory amplitude, the elementary
inequalities `cos(y_1)>=1-|y|^2/2` and
`(1-|y|^2)^4<=1-|y|^2` give precisely BDC4. The ratio minimum is uniquely
at zero, with bounded value and time derivative at least
`(kappa/4)r^(-sigma)`. Every retained original curvature or gap is
nonnegative, so none can improve an upper inequality by being moved
to its left. The guaranteed rates to a fixed number of separated
fixed-center balls are O(r^d); their conservative generator contribution
is bounded below by -C r^d because all ratio values remain uniformly
bounded. This proves the claimed impossibility for that projected
source estimate. It does not exclude a specifically native integrated
improvement or a law retaining the full velocity state.

## ICG32: independent cone drifts do not guarantee overlap

The nearest-grid formula is an exact forward semiflow for the stated
Borel drift, including the midpoint convention. In a mode-k interval,
the moving coordinate x-a_k t reaches its prescribed grid in at most
delta/(2r). This holds from every initial point and after every actual
mode switch. Summing these settling intervals and using the finite
rate bound gives the displayed expected transient occupation.

Outside those intervals the two occupation measures lie on disjoint
offset grids in the same physical mode. Any common submeasure therefore
has mass at most the sum of the two transient masses. After forgetting
the mode, intersections of different moving-grid lines occur at only
countably many physical times; the dt marginal assigns them zero mass.
The same upper bound survives that projection and tends to zero at
fixed cones, rates, horizon and entrance geometry.

The two drifts are explicitly different functions, indexed by the
population. The source does not claim a single common kernel, and no
original native source, curvature or color-gap ledger is supplied by
this example. Those restrictions are essential to its proper scope.
