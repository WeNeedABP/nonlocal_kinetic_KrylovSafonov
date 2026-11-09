# Audit: folded common-field control and branch budget

Date: 2026-11-09 UTC. Reviewer: /root.

Candidate: `../notes/folded_concave_field_control_and_branch_budget.md`,
frozen Git blob `b3f34dfd7a48b0688607428c506c076c3ae43a50`.

Verdict: **NO_GAP_FOUND in the stated actual-law, raw-BV and branch-budget
scope.** The reviewer suggested passing two concave supermartingales
rather than the discontinuous cusp sign. The author implemented and
checked that closed limiting formulation. No common Markov selection
or spatial communication estimate is proved.

For the original raw martingale U, the finite-annulus even correction
-c s(U)sign(delta^2 U) gives drift -s(U)dA. The chosen s is a
supergradient of the concave tent d at every point, including its cusp,
and s^2=1. Concave Tanaka therefore gives a decreasing clock A+C for
d(U), with the entire jump and local-time concavity remainder C retained.
The two functions d(U)+U and d(U)-U have nonnegative decreasing clocks
(1+s)dA+dC and (1-s)dA+dC, respectively.

The upper stable moment estimate pays the same raw range overshoot
under every finite-annulus law. Since d(U_0)<=|U_0-I| and d(U)>=-O_*,
optional sampling bounds E K. Integration by parts in the product KH,
H=d(U), gives E K_T^2/2=E int H dK-E K_T H_T. The upper bound H<=1/2
and the L2 overshoot bound close the displayed quadratic estimate.
No estimate depends on the annulus likelihood norm.

Passing the two continuous concave supermartingales through MRP
compactness avoids any asserted convergence of s(U), the individual
drift densities, or the controls pointwise. Their canonical increasing
clocks K_+,K_- give B=(K_--K_+)/2 and K=(K_++K_-)/2, hence the
pathwise signed-measure domination |dB|<=dK. The additional fixed-annulus
supermartingales H+C_m imply full absolute curvature domination by K.
No predictable phase jumps and continuity of the common field give
continuous predictable clocks. The retained moment envelope justifies
class-D passage and the subsequent square-integrable decompositions.

Fidelity of BOTH immutable tags uses raw BV in addition to a small
folded height: conditional on the initial tag, the affine deficit has
expected change bounded by TV(B), and clipping costs only the overshoot.
This correctly excludes the invalid inference that proximity to the
union of two branches alone preserves either branch. Clipping at 0 and
1 pays its full finite-variation remainder and martingale bracket.

On the limiting law, concave Tanaka and uniqueness give
dC^d=dK+s(U_-)dB, so 0<=dC^d<=2dK. A buffered jump across the cusp
costs at least 1-2eta in its actual remainder. The stronger completed
passage estimate also covers continuous motion: on each disjoint stopped
passage either drift variation is large or the martingale increment has
a large square. Summing stopped bracket increments and variation gives
the claimed C D/(1-2eta)^2 bound. Partial final intervals may be included
in the energy sum and do not invalidate the bound.

Conditional POST estimates restart the same folded supermartingale.
The inequality d(U_s)<=I+(1-2I)U_s relates it to the true own POST
height with the range correction. No fixed-age receiving curvature
bound is manufactured from the age-integrated source calculation.

The final censor deletes only the finite even channel on which
delta^2 d(U)>0. It therefore increases the folded clock. Its induced
raw drift has variation bounded by the full absolute raw curvature,
already dominated by K. Direct range and semimartingale estimates give
uniform native budgets; the lost outer stable lower bound is stated.
The surviving folded-pair inequality and the separate branch budget
are both retained. Neither controls spatial displacement of a jump
on which the field stays constant.

The correction itself uses only the current common field, but the
underlying relaxed row may still depend on history and the initial tag.
The candidate explicitly preserves this limitation. It cannot supply
a common Markov semigroup or replace the still-unpaid spatial trace.

