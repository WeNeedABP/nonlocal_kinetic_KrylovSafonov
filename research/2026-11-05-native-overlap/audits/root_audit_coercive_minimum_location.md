# Audit of the coercive minimum-location and common-receiver budget

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/receiving_geometry_coercive_minimum_location.md`,
Git blob `d02ecf1d6b88db9cd3fc1df2d4379a92aeaac25d`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction of
the separate receiving-pressure worker's complete argument. The exact
SPC, GMT and GBR source versions named in the candidate were inspected;
SPC and GMT already have root reconstructions. This is not formal verification.

VERDICT: **NO_GAP_FOUND in the stated auxiliary result.** The common
receiving-ball premise previously unpaid in GBR is now established on
its selected good blocks. Spatial overlap remains open.

## Barrier calculation and uniformity

At `gamma<=beta/2`, the exact transport bracket in SPC is bounded by

    (gamma-beta) R^beta + beta R^(beta-2)
       <= -(beta/2) R^beta + beta.

The other phase transport term is nonpositive. Adding the scalar time
derivative and the full absolute stable-curvature bound gives CML7,
including the coefficient `beta/(2 sigma)` of the favorable term.
Multiplication by the fixed positivity coefficient K and the inequality
`r_t^gamma>=1` preserve that favorable term with no phase-dependent error.
Only the positive scalar factor `r_t^gamma-1` is absorbed on each fixed
strip. This error tends to zero uniformly in phase. Neither a far-mark
truncation nor a growing-horizon diagonal has been inserted.

The source constant A and the pressure coefficient kappa can be fixed
before the horizon. The statement permits a horizon-dependent vanishing
native error, as required by the preceding classical realization order.

## Joint charge at every global minimum

Dropping pressure first gives the GMT confinement bootstrap. Thus the
minimum calculation does not assume the sharper location bound it seeks
to prove. At each differentiability time of the locally Lipschitz finite
native minimum, every minimizing point has time derivative m' and zero
spatial gradient. Its entire receiving excess is nonnegative.

At nearby equation points the adverse exterior contribution is bounded
below by minus the global minimum gap times the finite tail mass. That
gap tends to zero. The finite-radius lower Pucci expression and the
new pressure term are continuous in the source on the classical compact.
This reconstructs CML5 without evaluating a Borel row on an exceptional
contact set. The receiver excess and location term are retained on the
same left side; the argument does not spend the source twice.

The limiting statement CML10 follows from the already reviewed GMT
natural lower-test construction and nonnegative receiving Fatou passage.
Its right side is the absolutely continuous part of the full defect
measure at differentiability times. The note correctly retains singular
downward minimum losses in the measure and in all selected-path ledgers.

## Good-time scaling and common initialization

For s in [T,2T], T>=1, the inequalities

    g_0(s)+g_1(s)<=2 R_0/T,
    kappa R(s,x_i,v_i)^beta/(2+s)<=g_i(s)

give `R^beta<=8 R_0/kappa` for every minimizer. Since
`r_s<=4^(1/sigma) T^(1/sigma)`, both velocities and the sheared position
variables have the stated natural-scale bounds. Reconstructing
`x=(1+s)y+s v` gives the spatial bound with `X_*=5V_*`.
This removes the logarithmic factor at common good times only.

All receivers in `Q_T B_S` are within increment distance
`(S+V_*+1)Q_T` of either minimum. The stable lower weight converts CML5
to a Lebesgue receiver integral. After changing variables the power is
`Q_T^sigma=T`, which exactly cancels the good-time factor `T^-1`.
Both colors therefore use the same absolute ball with a constant
independent of T. The subsequent small-ball averaging retains CFE's
constant term and its `B^(d/(d+2))` contribution. It proves initialization
for the common bounded center-parameter ball, without identifying the
two spatial fibers.

## Retained pressure along actual selected paths

Subtracting the actual global minimum changes neither velocity second
differences nor the quadratic active set. The negative curvature remains
bounded by `C b^(sigma/2) D^(1-sigma/2)`. The strengthened source inequality
then yields CML19 with both nonnegative curvature and pressure charges.
In the finite-mesh proof, exact increments of m telescope; their rough
derivatives are never sampled by an unsupported quadrature argument.
Pressure is continuous on the fixed compact and passes through the same
selected occupation limit as the fixed-radius curvature.

The Bihari upper bound may discard both favorable terms before recovering
their integrated budgets. This proves the claimed uniform estimates for
the selected paths. It assigns no budget to additional convexified paths.

## Precise scope after the audit

CML supplies a uniformly confined, simultaneously initialized pair of
selected families with bounded relative height and receiving averages on
one common velocity ball. It does not prove endpoint coverage, positive
common spatial occupation, a singular crossing trace, or the unrestricted
Hölder estimate. Absolute minimum heights and the exact two-color barrier
credits must still be retained in a subsequent separation comparison.
