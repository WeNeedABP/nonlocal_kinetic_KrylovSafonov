# Audit of tagged raw curvature and the even-jump corrector

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `geometry_tagged_raw_curvature_and_scalar_corrector.md`,
Git blob `afc999334f3c6f3c8ddb0922259e0e5ea9697632`.
Verdict: **NO GAP FOUND in the tagged raw-curvature construction,
new-law corrector accounting, or explicitly nonkinetic count diagnostic.**
The input is MRP's CONTINUOUS ancient sharp profile with its supplied
actual original-law martingale and own-law maximal overshoot estimate.
MRP blob `24bf43568433987c8b6f000bae1ca60d227d8b25` was read in full.
The corrected source does not assume profile differentiability or an
arbitrary-law pointwise generator equation.

## 1. The tagged selector and actual raw-curvature budgets

For x=e_i D_w U, the elementary bound
`|x|(1-min(|x|/d,1))<=d/4` gives exactly TRC3, because
`b-a=-lambda/2`. There is no cap-slope condition. The paired generator
contributes one half, yielding the lambda/4 raw-curvature margin and
the displayed O(alpha²) deterministic source.

The finite-annulus likelihood construction retains the initial tag and
has the required structural interval. Its exact ORIGINAL-LAW field
martingale is supplied by MRP. Its new drift is the predictable jump
covariation with the finite-annulus likelihood; a possible continuous
field-martingale part has zero covariation with that purely discontinuous
likelihood. No Ito formula differentiating U is used. The full deterministic source
bounds the annular clipping error. The tagged deficit Y has negative
part bounded by the original-field range overshoot under the NEW law,
and its initial expectation is O(alpha). The endpoint compensator
identity therefore yields E A_T=O(alpha), uniformly in the annulus.
The state row is continuous on each tag component at each nonzero mark;
its smooth-test generator passes through the established actual-law
compactness. Fixed-annulus nonnegative raw-curvature integrands pass by
localization and continuity, and increasing annuli yields the complete
curvature bound. A full time-density formula for the limiting source
is NOT inferred. Its continuity follows instead from the actual dt jump
compensator: physical jumps are absent at predictable stopping times,
so the continuous field U(t,Z_t) has no predictable jumps. Its predictable
Doob--Meyer compensator therefore has no jumps and is continuous.
The maximal L2 field envelope supplies the class-D condition for this
decomposition. Fixed-annulus supermartingale inequalities show that the
limiting compensator dominates each fixed-annulus curvature measure;
monotone enlargement yields domination of the full raw K.

The second-moment calculation is exact. Set Z=Y-s. Since A is continuous
finite variation,

    E A_T²/2 = E integral Z_- dA - E[A_T Z_T].

The bounds `-O_T-s(T)<=Z<=1+O_T` give precisely
`E A_T²/2<=E A_T+E[A_T(2O_T+s(T))]`. The maximal overshoot has squared
expectation O(alpha²); Cauchy--Schwarz and Young absorb a fixed part of
E A_T². Bounded localizations followed by Fatou prove its O(alpha)
bound. Domination by A then gives E(K+K²)=O(alpha), and the signed
source has both asserted moment bounds. The bounded-range envelope
plus these source moments also promotes the field martingale to a true
square-integrable finite-horizon martingale.

## 2. Optional deficits and receiving values

For either initial tag, `|clip U-I|=clip Y`. The scalar inequality
`clip Y<=Y+Y^-`, optional sampling and the same overshoot bound give
TRC8 at every bounded stopping time. Apply it separately to each
selected finite-channel arrival stopped at T. Discarding the
nonnegative no-arrival contribution and summing the first L arrivals
costs at most C_T L alpha. Compensation gives the actual receiving-field
bound directly. Thus OLU's original sharp-field classifier and actual
path/control passage apply without a corrected central plateau.

The prelimit row is allowed to depend on the initial tag. Only AFTER
spatial readability is obtained does the occupation-measure state
averaging give a common uncolored coefficient for the two tagged
one-time equations. No shared transition semigroup or prelimit
uncolored row is inserted. The corrected proof keeps the original actual row outside its modified
annuli. It does not truncate the small-mark equation of the merely
continuous profile. Only smooth phase-test generators are used to
identify the full physical row.

## 3. Exact corrector cancellation and its unpaid new-law variation

On a finite-annulus reference approximation, the integrand
`xi(w)=1_E(w)D_w U/(2alpha)` is even. Its two hypothetical increments
cancel the paired difference on E. For a row change supported on E,
the correction's compensator adds `integral_E xi(q-q_ref)nu`, exactly
canceling the field's annular Girsanov drift change. Thus the actual
source of H under the new law equals that of U under the reference,
as in TRC12. This is a semimartingale identity, not a classical
profile-generator equation.

Under q=m ON E before the stopping time, compensation gives

    alpha E_new[e_I g_tau]
       =(a/2)E_new integral |D_w U|min(|D_w U|/d_alpha,1)nu dt.

All displayed integrals here are on E. This is exactly the negative
a-weighted term in the reference approximation's actual field drift.
Returning
from H to U restores it with the opposite sign. The endpoint lower
bound therefore gives no new raw-curvature absorption. Even in the
b=0 case the competing coefficients are equal, not strictly absorbable.
For the full limiting law an additional continuous BV defect may remain;
its actual source is retained rather than identified by this finite-annulus
formula. The reference total-variation estimate follows by compensating the
absolute jump sum and adding the absolute compensator; its factor is
alpha^(-1), as stated. It is an estimate under the reference law only.
Neither finite-annulus equivalence nor this estimate controls a stopping
event under the new scalar law uniformly.

## 4. The count diagnostic has the claimed scope

The Poisson tail u_R solves `partial_t u_R+R Delta u_R=0` and is increasing
in the counter. Its affine normalization makes the low initial value
zero, the high initial branch identically one, and its range
[-alpha_R,1]. The original-rate law is a bounded martingale. The
reference expectation identity gives
`(k-q_ref)R E_ref integral Delta U<=alpha_R`, hence the stated reference
O(alpha_R) curvature/source budget and E_ref TV(g)<=2.

For the LOW branch with initial counter zero, the pathwise backward
equation gives exactly

    alpha_R g_t=U_R(t,N_t)+(k-q_ref)R integral_0^t Delta U dr.

The added integral is nonnegative. Under rate 2R, the terminal threshold
ceil(3R/2) is exceeded with probability tending to one, while alpha_R
tends to zero by the Poisson tail bound. Thus every fixed corrector
level is crossed with probability tending to one on that branch.
Changing to the reference rate only after the first crossing preserves
the crossing-event probability. The mixed tagged law has asymptotic
exit probability at least one half. This disproves the proposed
uniform new-law C/M inference from the displayed reference budgets.

The diagnostic's two mark signs both increment the same counter. It
has neither the kinetic opposite-increment geometry nor the original
sharp spatial modulus, and is correctly not presented as a target
counterexample or an obstruction using those additional hypotheses.
