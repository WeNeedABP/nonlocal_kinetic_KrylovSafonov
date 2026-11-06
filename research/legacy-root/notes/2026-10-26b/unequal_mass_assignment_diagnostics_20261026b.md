# Unequal-mass product controls: diagnostics and one actual interval certificate

Date: 26 October 2026. Author: `/root/assignment_coupling`.
The exact target remains unresolved. These are controlled finite tests of
the new UBA interface, not a full-class Holder result.

## Computation and interpretation

`unequal_mass_assignment_policy_20261026b.py` extends the fixed FAC
probe by allowing unequal cell masses and optimizing the profile together
with the cell transport plan. The initial profile comes from the saved
corrected KP6 run, or from an explicitly selected new warm start.
At sigma=lambda=1 the reserved annulus is initially `.05<|w|<64`,
with 24 geometric bins on each sign. Each row and column of the finite
transport plan has the exact analytic stable cell mass (evaluated in
floating point during search). Diagonal cells are synchronized exactly.
The plan changes at each sampled angular point.

The cost profile is `g(z)=log(1+z^2)+sum c_j exp(-(z-j)^2/8)`,
initially j=-10,...,10, with `|c_j|<=80`. The linearized transport is
`z-z^2 g'(z)/2`. This uses KP's forward convention Y'=W; the backward
kinetic convention is obtained by replacing W by -W in the cost and
reflecting the difference jumps. The unmatched-kernel majorant remains the existing
`(Lambda-lambda) integral_0^infinity [delta_w^2 g(z)]_+ w^-2 dw`.
It is not replaced by a constant-coefficient signed generator.
Exact KP6 controls and exact KP13 cycles are alternative controls to the
cell plan; they are not simultaneously charged to the same floor.
The added cycle list has k=2,3,4,6,8,12,20,32,64,128,256,512 and both
signs of 16 logarithmically spaced steps between .05 and 16.
KP6 and KP13 remain previously established controls, not new discoveries.

The optimized margin is minus the maximum sampled generator divided by
`(1+z^2)^(-1/2)`. Positive margins are only diagnostic until every relevant
error is enclosed.

| Run | Margin from optimized costs | Independent recheck |
| --- | ---: | --- |
| Representative transport alone, contrast 1 | 0 | No positive sign |
| Representative transport plus cycles, contrast 1 | 0.469454 | Product q16: **-7.465233** |
| Product q6 policy plus cycles, contrast 1 | 1.597420 | Product q32: 1.594993 |
| Product q8 policy plus cycles, contrast 1.2 | 0.830644 | Product q32: 0.829997; adaptive full residual: 0.802453 |
| Product q8 policy plus cycles, contrast 2 | -1.865018 | No contracting sampled profile found in this run |
| Wider product q8 policy, contrast 2 | -2.341452 | 41 Gaussian columns, larger annulus/grid; no contracting sampled profile |

The first positive representative sign is explicitly withdrawn as evidence
for an actual product-cell action. It is reversed by evaluating the proposed
product coupling. This is a mesh/cost failure, not a target counterexample.
The positive product signs survive independent quadrature refinements, but
those comparisons alone are not rigorous error bounds. Search coefficients
have substantial cancellation, so a global sum-of-coefficient derivative
bound is very wasteful.

Each JSON saves the cell endpoints/masses, coefficient history, angular grid,
selected exact controls or sparse transport plans, elapsed time, and scope.
`assignment_product_recheck_20261026b.py` evaluates independent product
quadrature. `assignment_residual_recheck_20261026b.py` uses adaptive
quadrature on the full half-line via w=t/(1-t), with stable small-increment
evaluation. Its reported quadrature errors are estimates, not certificates.

## One rigorously enclosed actual cell action

The sigma=1, contrast=1 product-policy profile was frozen at
`unequal_mass_product_policy_20261026b.json`. At z=5.75 its selected
cell plan was converted into an EXACTLY feasible rational plan:

1. Treat the serialized decimal cell endpoints and coefficients as exact.
   Stable cell masses `1/l-1/r` are then rational.
2. Round each proposed positive flow downward to a multiple of 10^-12,
   cap it by the exact residual row and column demands, and complete all
   remaining demands by a northwest fill.
3. Check row and column sums as exact Python Fractions. Synchronize all
   diagonal mass, and implement off-diagonal mass by product restrictions.

`assignment_cell_certificate_20261026b.py` applies UBA2 to an adaptive
partition of these product rectangles. It uses 48-digit Decimal intervals,
expanding every arithmetic result by adjacent representable neighbors.
The runtime docstrings for Decimal.exp, Decimal.ln and Decimal.sqrt state
correct rounding in ROUND_HALF_EVEN; the script expands those results as
well. Curvature extrema for the log term and every Gaussian are included
analytically, at the endpoints and the standardized points 0,+-sqrt(3).
The proof-level enclosure is UBA2; the implementation and arithmetic library
remain trusted numerical components, not formally verified ones.
The separate `assignment_interval_arithmetic_checks_20261026b.py` passed
2,000 exact-rational random checks of the interval arithmetic operations and
900 comparisons of transcendental intervals with 100-digit Decimal values.
These are implementation regression checks, not a proof of the library.

Command:

    python assignment_cell_certificate_20261026b.py unequal_mass_product_policy_20261026b.json --z 5.75 --tolerance .01 --max-boxes 6000

The actual run used 6,000 final rectangles and 54.143 seconds. It stopped
at the specified rectangle cap, so the requested .01 interval width was
NOT achieved. Nevertheless the entire resulting interval is negative:

    finite product-channel action: [-1.868864424510, -1.811040568435]
    transport:                     [ 1.566663126013,  1.566663126014]
    sum:                           [-0.302201298497, -0.244377442421]

The JSON `unequal_mass_product_policy_20261026b_certificate_z5p75.json`
retains the longer outward endpoints and every repaired rational flow.
The short intervals above are outward decimal enlargements.

This certifies a strictly negative **actual** finite-channel-plus-transport
action for this one linearized profile at this one angular point. It does
not certify other angles, arbitrary contrasts, an infinite-rate process,
stopping/exits, or a PDE comparison. The elementary positive-exponent
conversion at this same point is given next.
The contrast-one target itself is already covered by the repository's
proper-subclass results; the value here is validation of the new finite
control and cell-certificate mechanism.

## A positive exponent at the same one point

Keep the frozen profile and exact repaired plan. In the forward convention,
for Y>0 put

    F_alpha(Y,W)=Y^alpha exp(alpha g(W/sqrt(Y))).

At Y=1, W=z=5.75, divide its actual generator by the positive factor
`alpha exp(alpha g(z))`. The transport becomes exactly
`T=z-z^2 g'(z)/2`; the finite channel becomes

    integral [exp(alpha Delta g)-1]/alpha dPi,
    Delta g=g(z+w-w')-g(z).

All unused common noise is synchronized, so this is the full relative
jump action for the contrast-one marginals. The repaired plan has mass
M=39.96875<40, and all increments satisfy |w|,|w'|<=64.
The exact serialized coefficients obey `sum|c_j|<1127`, directly checked
by decimal arithmetic. Consequently, on every receiving point,

    |Delta g| <= log(1+(5.75+128)^2)+2 sum|c_j| <2264.

For any real u,
`exp(u)-1-u <= u^2 exp(|u|)/2`, by Taylor's integral remainder.
Taking `alpha=10^-10`, one has exp(alpha*2264)<2 and hence

    normalized full generator
      <= -0.244377442421 + alpha*40*2264^2
      < -0.2238.

Thus the actual strictly negative action also holds for this explicit
positive exponent at the same angular point. In the original backward
convention use `F_alpha(Y,-W)` at (Y,W)=(1,-5.75).
Homogeneity gives degree 2 alpha under `(Y,W)->(r^2 Y,rW)`.
Strictness and continuity also imply an unspecified open angular
neighborhood for this fixed finite-channel rule. No global sign,
uniform neighborhood over contrasts, or PDE conclusion is inferred.

## Remaining executable obligation

Use UBA envelopes to verify a compact-angle policy, including its flow
repair and interpolation errors, and join it to a proved angular tail.
For the unrestricted target, the central unresolved issue remains a
uniformly contracting construction at arbitrary ellipticity ratio and
all sigma, followed by the actual positive-exponent/PDE comparison.
The widened contrast-two run is a separate diagnostic, not a reason to
infer impossibility if it fails.
