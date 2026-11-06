# Independent audit of fixed-data temporal kernel policies

Date: 2026-10-26. Reviewer: `/root/clock_variance`.

**NO_GAP_FOUND in the scoped finite-grid comparison and saved-array
checks below.** This is a floating-point local policy comparison, not
a proof of global optimality, convergence, or a continuum counterexample.

## Source and frozen outputs

The reviewer read the complete new driver
`kinetic_spacetime_temporal_policy_20261026.py`, SHA1
`42b16236f30136dd987b839bbe85e02f7be101a7`.
It imports the previously audited base model, unchanged at SHA1
`6addbaaf5a844b4d2b5e635627fcdf59df250ecd`.
The underlying finite-Pucci/adjoint audit remains
`kinetic_spacetime_numerical_audit_20261026.md`.

The checked arrays are:

- `kinetic_temporal_fixed_m6_c16_20261026_static.npz`, SHA1
  `c9882ca2909f19cecef62d6b76f6a498b91c8f53`;
- `kinetic_temporal_fixed_m6_c16_20261026_dynamic.npz`, SHA1
  `d23da4959e59621f2ff6d2337a860222f9a0834c`.

The corresponding JSON reports were read. An independent saved-array
checker and its numerical output are
`kinetic_temporal_array_audit_20261026.py` and `.json`. This checker
imports only the previous independent residual reader, not either
optimization source.

## Fixed physical controls and the optimization constraint

All initial values, all positive-time velocity-exterior and far values,
and all positive-time spatial boundary values are fixed. The driver's
override correctly decodes their spatial index and sets them to

    g(x)=(1+tanh((x-center)/width))/2.

For the checked runs center=0 and width=1/4, so g is the same physical
function on every grid. This corrects the preliminary driver convention
whose center moved with dx/2. No boundary control remains to optimize
in these checked cases. The earlier spatial-inflow caveat does not
apply to this new fixed-data comparison.

For a time-independent coefficient array, the objective derivative with
respect to one shared spatial/velocity/radius coefficient is the SUM
of its adjoint derivatives over all time levels. The driver computes
exactly that sum, tiles it over time, and updates all copies by the same
line-search step. Thus stationarity in time is preserved. Its seed is
also time independent. The dynamic run starts from the saved static
coefficient, drops only this temporal equality constraint, and accepts
only improving steps. Both algorithms remain local policy searches;
exhausting their finite step list proves no global or stationary-point
certificate.

## Direct checks of the m6, contrast16 comparison

This grid has nx=73, vm=6, nt=18, lambda=.25, Lambda=4, sigma=1 and
observation time .75. Every declared fixed initial and boundary value
matches g EXACTLY in the saved arrays.

| Quantity | Static policy | Dynamic policy |
| --- | ---: | ---: |
| Initial adjacent increment | .055328055262368836 | .055328055262368836 |
| Increment at .75 | .2561135895632736 | .2573687595255843 |
| Amplification | 4.629000393177894 | 4.651686351619025 |
| Selected-kernel residual | 3.821e-13 | 3.336e-13 |
| Fraction of entries varying in time | 0 | .2086393961857268 |

The static selected kernel has exactly zero time variation, not merely
a small variation below a tolerance. Both selected kernels lie in
[.25,4]. Both solutions stay between .000335350130466483 and
.9996646498695335. The reported full time series matches the arrays
exactly. The dynamic initial policy objective equals the static final
objective, as the implementation requires. The dynamic improvement is
.001255169962310676, relative to this computed static candidate.

Both files additionally contain six actual implicit steps from .75 to1
with the constant lambda kernel. Their initial continuation slices match
the attained .75 solutions exactly. Their spatial, velocity-exterior,
and far boundary profiles remain g exactly. Independent continuation
residuals are below 5.00e-14 and 7.51e-14, respectively, and both end at1.

## Limits

These checks establish finite-grid admissibility to the displayed
floating-point accuracy. They do not certify a rigorous error interval
or an exact continuum solution. In particular initial adjacent
increments scale with dx for this smooth fixed profile, and an observed
amplification does not by itself refute any structural Holder exponent.
Velocity, spatial, and temporal consistency estimates are still absent.

The other refinement outputs and the separate coarse MILP run are not
covered by this frozen-array audit. The optional MILP branch's objective
and dual-bound sign conventions were inspected, but no independent
MILP optimality certificate is asserted here.
