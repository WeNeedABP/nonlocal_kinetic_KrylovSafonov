# Independent audit of the velocity-dominant original capture barrier

Reviewer: `/root/reset_translation`. Date: 2026-10-26.
Complete source reviewed: `velocity_dominant_capture_barrier_20261026.md`,
frozen `696f29855ce355822144db395fcabe466c2f6e41`.

Verdict: **NO_GAP_FOUND in the stated local auxiliary scope.** The
reviewer did not originate or write VCB. VCB1--5 was read completely
and each estimate, replacement compensator, and stopping step rebuilt.
For the subsequent scope check, KP1, KP6, KP7 and KP15 were read from
`coupling_probe.md` frozen `db4951cee5f2ffa7472a29b1d9e44834702d4ba1`,
and CT1--3 from `coupling_tail.md` frozen
`07a958a9a0716191b46dc0605526fd3804ea91a1`.

## Local calculation

Scaling W by rho gives the exact power rho^beta. The second derivative
of h_z is uniformly O(alpha) near its base point 1, for |z|<=1. On
large increments only its positive part is estimated; values dropping
near W=0 can differ by order one and are correctly not included in
an absolute O(alpha) assertion. The positive tail logarithm is integrable
uniformly for beta<=min(1,sigma)/2. Full increment evenness gives the
claimed independent-generator upper bound.

The common channel's interval has length rho and increments in
[2rho,3rho] and [3rho,4rho] in absolute value. Its two removed marginal
densities are bounded by one eighth of their respective original kernels.
The post-jump relative velocity is exactly zero. Subtracting the two
single-coordinate generators from the common generator cancels every
coordinate truncation compensation term and leaves exactly
F(Y,0)+F(Y,W)-F(Y,W+w)-F(Y,-w). No symmetry of a removed finite channel
is required.

The two removed post-jump values are at least 3^beta and 2^beta after
scaling, while the common value is precisely |z|^alpha. Thus the
coefficient one in front of epsilon^alpha is correct. The inequality
epsilon^alpha-1<=-alpha L/2 for epsilon=exp(-L), alpha L<=1, is in the
right direction. The extra -beta log6 term dominates alpha epsilon^2/2.
This provides a gain proportional to L, with a fixed positive finite
channel mass, against the independent O(alpha) loss. The backward
transport has the displayed absolute bound alpha epsilon rho^(beta-sigma).
The choices of L and alpha therefore prove the strict local inequality.

## Implementation and retained stops

On a stopped W-annulus the removed densities have a fixed compact
increment support bounded away from zero. A finite symmetric reserve
from each additive SCI baseline dominates them. Remaining reserve
mass plus the new common channel restores each full original marginal
pointwise, so their aggregate finite compensation remains the original
one. Finite interlacing applies on this annulus; no singular limiting
common rate at W=0 is asserted.

The regularization F_a is C2 in W because 2m>2, and C1 in Y. Before
the annular stop its local derivatives converge uniformly. Jump values
near the origin are bounded and their outer tails have the integrable
growth exponent beta<sigma. Thus the generator limit and retained
capture jump to W=0 are justified. Stable upper bounds give the needed
overshoot beta moment at the actual stopping jump. The optional
inequality is valid with that endpoint retained.

## Exact limitation of the untilted profile

This paragraph is a scope check, not a new global impossibility theorem.
At Y!=0 and W=0 the displayed profile is minimized in W, its W derivative
is zero, and its transport is zero. For admissible unequal constant
marginals lambda|w|^(-1-sigma)dw and Lambda|w|^(-1-sigma)dw, KP15.1
forces every coupling's nonzero difference-jump measure N to satisfy
N(|u|>r)>=c_(lambda,Lambda,sigma) r^(-sigma). Put r=|Y|^(1/m).
Then the full jump generator of this particular profile is at least

    c_(lambda,Lambda,sigma) [2^(alpha/2)-1] r^(beta-sigma)>0.

All smaller-jump contributions are nonnegative at this minimum. Thus
the UNTILTED VCB profile cannot have the same decreasing sign globally.
A different homogeneous profile with an inward angular minimum remains
possible but must meet KP15's existing transport-versus-jump constraint.
No process construction beyond the finite annulus, global angular sign,
successful full coupling, or target Holder conclusion is obtained here.
No repair requested.
