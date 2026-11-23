# Independent audit of LGR37

Date: 23 November 2026 UTC. Auditor: `/root`.
Source: `notes/challenge_localized_gray_hinge_reserve_and_complete_current.md`,
Git blob **68b66e5173ba296d528dba77fa4dbf2a2f27c958**.

## Verdict

**PASS within its stated scope.** The finite joint reserve, the complete
physical/capped-copy inequality, and the identification of the remaining
gray debit are correct. They do not prove propagation of the signed gauge
through the pre-activation interval or a new target regime.

## Independently checked calculations

The Bregman split L5 is exact: insert the intermediate point `(a,theta')`
and retain the gradient change at that intermediate decision. The quadratic
height term contributes `R|Delta a|^2`; the cross term is at least
`-4 sqrt(D_theta)|Delta a|`. Minimizing this scalar quadratic subtracts
exactly `4D_theta/R`, not `16D_theta/R`. The scalar squared-hinge remainder
dominates the square of the change in its positive part at every threshold,
so the argument is global, including both hinge crossings.

The composition correction from a to h in L8 has the displayed positive
sign. Each a is convex in its own h, and the old outer derivative is
`4P_i+2Ra_i>=0`. At the clipping point both terms vanish. Thus the finite
reserve transfers to the original actual height variables without assigning
an invalid classical second derivative to the clipped feature.

The old height derivative is exactly `-(2P_i+Ra_i)/L`. Consequently the
source constraint is used only for the original feasible row q. The
decision-independent regularizer does not change the old minimizer, its
Euler cancellation, or any finite covariance-copy adaptation.

In L13 the loss in the joint reserve is at most `(4b/R)P_theta`. Holding
out the constant row a/4 before the rough-kernel comparison leaves
`a/4-4b/R>=a/8` when `R>=32b/a`. The auxiliary row q-a/4 still has lower
bound 3a/4. This allocation uses disjoint pieces of the constant floor.
KCS must, as stated, use observer parameters admissible for that lower
bound. The source constraint is not asserted for the auxiliary row.

The literal copy formula subtracts its old-loss kernel contribution and
adds the nonnegative reoptimization gain. Multiplication of the KCS kernel
bound by the nonnegative old hinge loss gives L15. It is legitimate to
remove the compact-score indicator only after this bound, at the cost of
the larger positive loss clock. ACD is an alternative expression for this
same copy and must not be added to it.

The finite physical-annulus calculations and positive Gaussian-age
restriction are essential. Nonnegative Bregman terms have monotone
annular limits; the complete kernel/copy expressions have the Gaussian
integrable full-mark bounds recorded in HCC/KCS. No isolated uncompensated
linear small-mark integral is used when sigma>=1.

For each fixed actual prior and height field, Gaussian covariance addition
increases the Bayes risk while decreasing the directional inverse
covariance. Their Poisson countermonotonicity gives L16 with the finite
inverse-block moment. It does not apply to a physical prior selected after
observing that covariance; the actual law here is independent of the
separate revealed observer, as required.

## Exact limitation retained

The clock in L17 is `Fbar=Fbar_R+R Gbar`. Therefore replacing that clock
by Fbar_R would delete `(CR/tau)Gbar`. LGR explicitly retains it. Coarse
gray control is only `(R/L)E(D+u)` and does not remain small relative to
an arbitrarily decaying positive risk. The native fine face and the
finite reserve do not alone rule out a zero before the native source
estimate activates. This is the remaining mathematical obligation.
