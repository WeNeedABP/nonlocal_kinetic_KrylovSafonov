# Conditional-quantile implementation reconstruction

Date: 2026-10-27. Reviewer: `/root/entropy_flux/tube_adjoint`.
Outcome: **NO_GAP_FOUND in the new finite geometry and fractional-capacity
encoding**, under the inherited global profile second-derivative bound.
This reviewer authored CBQ's formal reconstruction and improved its partial
extraction ratio; this is an independent check of `/root/entropy_flux`'s
implementation, not an independent audit of the reviewer's own CBQ proof.

Frozen code read:

- `conditional_quantile_cell_probe_20261026b.py`,
  `d0c8469eb3b1f50b4715d2fb09e33500ef5c8b11`;
- `fractional_sync_mass_duality_20261026b.py`,
  `7865b34efcfe88ad7730a08d2fe6e94cd69f4874`;
- inherited `spline_profile_tools_20261026b.py`,
  `46d27784b1b9600abd5399dc34e4fe41f4b2f8d3`.

The analytic interface is CBQ1--7 in
`conditional_bin_quantile_transport_20261026b.md`. It depends on actual
conditional laws, rather than assigning a fabricated uniform density
within a physical bin. The computed matrices still require outward
arithmetic and a certified optimization upper bound before being a
numerical certificate.

The positive-bin formulas `ql,qu` are precisely the stable inverse
coordinate applied to CBQ1.3. A uniform rank cell `[s,t]` is covered
by `[ql(s),qu(t)]`. The negative-bin code uses the decreasing radial
parametrization `-Q_positive(u)`, giving `[-qu(t),-ql(s)]`. This differs
from CBQ2's increasing physical-quantile convention by `u -> 1-u` on
negative labels. Because the code includes BOTH same-rank and reversed-rank
couplings and the uniform partition is invariant under this reversal,
the two candidate integrated bounds simply exchange when exactly one
of the two labels is negative. Their minimum is unchanged. When both
labels are negative, reversing both parameters is an ordinary change
of integration variable. Thus signed index handling is correct.

For each rank cell, the subtraction arrays give the complete union
difference interval: lower equals first lower minus second upper, and
upper equals first upper minus second lower. Reversing the second cell
index implements `1-u`. The arithmetic mean is the exact equal-cell
weighted sum in CBQ5.2; it is not a pointwise quadrature approximation.
The one-null label is identically zero, and the null-null entry is set
to its exact value zero after the enclosing calculation.

For an interval `[l,r]`, the range-maximum query includes every grid
node from `floor((l-left)/h)` through `ceil((r-left)/h)`. These outer
nodes cover the interval by whole grid segments. If `|H''|<=H2`, linear
interpolation gives `H(d)<=max(H(left node),H(right node))+H2*h^2/8`
on each segment, so the returned bound is analytically valid even when
`l,r` are not grid nodes. Here `H''(d)=g''(z+d)`; the affine subtraction
does not change the second derivative. The range tree uses `-infinity`
for inactive leaves, takes pairwise maxima at each parent, and preserves
the inclusive active-interval condition after endpoint removal. The
previous inactive-interval defect described by the implementer is absent
from this frozen version. The script's 32 independent direct inclusive
range scans per angle compare the same discrete maxima.

This reconstruction checks use of the inherited `P.H2`; it does not
newly prove the older spline/base derivative bound. The favorable-tail
addition to it was independently verified in FTC1. Floating evaluation
of the grid, endpoints, `H2`, interval extrema, mass weights, and solver
remains un-enclosed, as the output status explicitly records.

The scale factor is correct: multiplying physical bins by `scale`
multiplies their stable masses by `scale^(-sigma)`. The code forms the
cost matrix at scaled physical differences, optimizes with unit-scale
reference masses, then multiplies its annulus value by that common
mass factor. These reported values contain neither transport nor the
exterior channels, so an annulus sign is not a whole-generator sign.

For a forced fixed floor, `a,A` are both reduced by its coefficient:
these are the actual residual intensity/mass bounds. For optional
partial synchronization, the separate parameters

    shape_a=(1-theta)*a,   shape_A=A-theta*a

are used ONLY in the conditional quantile envelopes. The helper receives
the unchanged mass bounds `a,A` and sets each signed capacity to
`theta*a*mu_i`. This is exactly CBQ7, including its distinction between
normalized shape parameters and actual intensity bounds. The continuous
epigraph variable for each capacity term has the correct minimizing
sign in the negated MILP objective. The original grouped positive parts
still use paired mass potentials. No adaptive MCC three-choice reduction
is introduced.

Independent reproducible diagnostics are saved in
`conditional_quantile_reconstruction_checks_20261026b.py` and its JSON.
They test 250 piecewise constant densities on 1001 ranks each, both fixed
and unknown total masses, and random partial stable-floor extractions.
The maximum envelope violation is `2.23e-16`, and the sharp bang-bang
equations have residual below `1.12e-16`. For four arbitrary 5-by-5
matrices and five capacity fractions, including zero and one, the new
MILP agrees with exhaustive 16-vertex primal enumeration within
`4.0e-15`. The endpoint fraction one tests only the finite capacity
algebra; CBQ7's positive lower-density envelope requires `theta<1`.

These experiments support index/sign reconstruction. Their role is
diagnostic; CBQ's analytic proof supplies the exact conditional-law
statement. No all-angle sign, tail completion, positive-exponent estimate,
or target resolution is certified here.
