# Independent audit of the proximal wall calibration

Date: 2026-11-05. Reviewer: `/root/receiving_pressure`.

CANDIDATE_VERSION: `../notes/native_overlap_proximal_wall_source_obstruction.md`,
Git blob `227e05d68e8452526d7ac1992d64e3ef6136c3ad`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: complete independent reconstruction
of the displayed profile, proximal ODE, stable integrals and source
failure. No numerical or formal verification is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: an explicit obstruction for the listed
profile/graph/moment/separation assumptions. The profiles are extended
valued, have an unbounded true source near the wall, and are not a
complementary sharp native classical failure family.

VERDICT: **NO_GAP_FOUND in this stated auxiliary scope.**

## 1. Profile and exact proximal winner

For `1<beta<sigma<2`, the function `Phi(u)=(1+u^2)^(beta/2)` is smooth
and strictly convex. Differentiation gives exactly the displayed
positive second derivative. On the positive side, the objective
derivative is

    x^(-1)Phi'(v-1)+2b(v-c),

which is strictly increasing from negative to positive infinity.
Its zero is the unique global winner. Outside the interval between
`c` and `1`, both terms have the same strict sign, proving the stated
winner and displacement bounds. The implicit function derivative
in the center is positive and finite on every interior compact.

The profile is lower semicontinuous across `x=0`: its `x^(-1)` term
diverges uniformly in velocity there. A bounded sublevel confines
`x` above by the quadratic term and below by `Phi>=1`, then confines
velocity. Its sublevels are therefore compact, and every admitted
spatial fiber is finite at every receiving velocity.

## 2. Full stable curvature, including the tails

`Phi''` is bounded, giving `delta_q^2 Phi<=Cq^2`. Its derivative is
globally `(beta-1)`-Hölder: for nearby large arguments integrate the
bound `C(1+|u|)^(beta-2)`; for more separated arguments use the
growth `C(1+|u|)^(beta-1)`. Integrating the first-difference remainder
then gives `delta_q^2 Phi<=C|q|^beta`. Convexity gives the nonnegative
sign, so the minimum of the two upper bounds is legitimate.

The stable integrals converge at zero because `sigma<2`, and at
infinity because `beta<sigma`. This proves the uniform full absolute
curvature estimate and its `1/x` factor for `h_+`; no receiving tail
was removed. Every admissible positive increment-even row has
nonnegative collision on this convex velocity profile. The corrected
quadratic receiving gap has only the claimed fixed-radius estimate;
the candidate correctly does not integrate its `q^2` correction to
infinity.

## 3. Pathwise wall exclusion and moment estimates

For a fixed continuous center path with `M=sup|C|`, at `v=1/2` and
`0<x<=delta_M` the objective derivative is at most

    -4b(M+1)+2b(M+1/2)<0.

The unique winner is therefore greater than `1/2` throughout this
small positive strip. A solution cannot cross its lower boundary
from above; if it starts in the strip, its velocity initially points
strictly upward. This gives the lower bound
`X>=min(x_0,delta_M)`. Local uniqueness follows from smoothness in
`x`, and the winner bound prevents escape to infinity on a finite
horizon. Thus the pathwise global existence argument is complete.

The resulting bounds give `X^(-1)<=C(1+M)` and
`X<=x_0+T(1+M)`. The velocity factor in `Phi(g-1)` is at most a
constant times `(1+M)^beta`; therefore the product with `X^(-1)`
has order `(1+M)^(beta+1)`. The `X^2` term is also dominated, since
`beta+1>2`. The full curvature grows at most linearly in `1+M`,
and the quadratic center displacement is bounded by `T(1+M)^2`.
Finite-horizon Brownian maxima have every finite polynomial moment,
so each claimed height, curvature, receiving-fiber and displacement
moment follows. These are actual moments of the literal proximal
paths; they are not identified with an NSE source ledger.

The reflected paths stay strictly on the negative side, whether
the two Brownian centers are independent or the same. Their
time-position occupation measures are accordingly supported on
disjoint measurable half-spaces and are mutually singular.

## 4. Finite-level separation and the missing source

From `h_+>=1+1/x` and its reflection, the two spatial distances
from the wall are at least `1/(H_+-1)` and `1/(H_--1)`.
The reciprocal-sum inequality gives `4/(S-2)`, with `S=H_++H_->2`.
The exact repository gauge is at least the corresponding spatial
distance to power `1/(1+sigma)`. The claimed lower bound by `exp(-S)`
has the correct direction; it follows already from `S-2<=e^S`.
Thus this listed FLR-type separation condition is indeed present.

At incoming velocity `v=-1`, the transport contribution is
`x^(-2)Phi(-2)-2x`, while the original collision is nonnegative.
It diverges positively near the wall. The violation occurs on open
source sets by smoothness in the finite spatial domain. One can
also use the interior velocity `v=-1/2`, obtaining

    (T+L)h_+(x,-1/2)
       >=(1/2)x^(-2)Phi(-3/2)-x ->+infinity.

Hence the source failure does not depend on evaluating the boundary
velocity of the original unit ball. A favorable measurable row
cannot cancel it: every admissible even positive row retains the
nonnegative collision term of the convex receiver profile.

## 5. Consequence retained

The calculation invalidates a general Brownian overlap assertion
based only on full finite fibers, strict proximal-center monotonicity,
finite receiving/path moments, and exponential finite-level separation.
It leaves the source-sensitive native assertion open. The autonomous
BMS theorem is unaffected, since this example uses spatial feedback.

ISSUES: no material gap found. The next source-sensitive test is to
use the actual CFE/NET continuation or off-contact native equation to
exclude open spatial walls. A conclusion about dense finite projections
would still be weaker than a common finite-height occupation component.
