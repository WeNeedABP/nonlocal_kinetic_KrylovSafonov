# Independent audit of the global net forecast source construction

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: GND32,
`../notes/alternative_global_net_forecast_source_dual.md`,
frozen Git blob `46e823cf5b30ee796925c1283e86fd4170c44aac`.

ACTUAL REVIEW: read the complete candidate and reconstructed every
new step. The reviewer wrote/read the complete FCF32 and ZDH32
sources at the cited versions, and previously reconstructed the
full fixed-stage PFC renewal argument. This review checks the exact
time weights, whole-history dual, causal fixed-vector construction,
TV continuity, Brouwer self-consistency, regularization constants,
and actual source/receiver/exit closure. It does not prove the
remaining native gate.

VERDICT: **NO_GAP_FOUND** in the stated fixed-stage existence,
net-source reduction and conditional contradiction. The source
defect is evaluated on the constructed law's OWN history throughout.

## 1. Exactly the temporal source information used by the decoder

Stopped Dynkin for each own hinge gives its deficit at observation
time t as its initial deficit minus its actual alive source integrated
to t. Fubini over I produces exactly
w_I(s)=Leb(I intersect [s,H]), whose integral is int_I t dt. Thus
GND5 follows from the two weighted NET inequalities, retaining the
literal exit values. Terminal unweighted fidelity alone would not
prove GND5, and the source correctly does not use that shortcut.

For J=1-H0^2-H1^2, direct full-jump expansion gives
b_qJ=-2 sum H_i b_qH_i-sum Gamma_q(H_i). Integrating it, inserting
the last two NET constraints and using H0+H1<=1 gives GND6 with
the displayed factors two. No individual intermediate-time source
bound or source budget from another law is required.

## 2. Frozen-history dual and the retained original reserve

With the finite annulus and its literal full complement, the four
curvature moment maps are L1 on the finite time/forecast/mark
measure. The attainable vector set is weak-star compact and convex.
Writing positive parts as a maximum over one four-dimensional cube
and exchanging compact convex min/max yields GND9. The maximizing
support row is even because the moment vector is even in its mark.
The dual vector is constant across both time and forecast; replacing
it by a pointwise vector would give a different, stronger constraint.

Expanding R_i=b_*H_i+s_j reproduces every sign in GND10, including
the positive original reserve subtraction and full exterior term.
GND11 follows by taking the positive part after integration and by
allowing more policies. It is correctly stated only for the SAME
frozen history; it does not compare different feedback laws.

## 3. Actual law first, finite-dimensional fixed point second

For a fixed deterministic xi, the row depends only on current
conditional moments of bounded live observables. The annular minimum
of r0 is positive. The scalar smoothed-sign map is therefore
Lipschitz in those conditional moments and in xi. Weighted conditional
RN control, including variation of the forecast marginal, gives the
accepted-proposal-measure bound GND14 in total variation.

The full constant-ell baseline plus one finite proposal clock admits
the positive PFC Volterra/Picard construction. Its augmented baseline
records the actual exit flag. Identical coupled paths before a proposal
have identical exit histories; hence deterministic source hitting
records do not introduce an additional discontinuous comparison term.
Markov kernels are TV contractions, so the same renewal estimate and
Gronwall give the stated continuous dependence on xi. The actual
marginal flow exists before any whole-history optimization is invoked.

For Xi(M), differentiating the smoothed dual objective uses only
bounded moments and the conditional expressions displayed in the
source. Their TV variation is bounded after time integration. Strong
concavity gives continuity of the unique cube maximizer, including
at its boundary. Consequently xi -> Xi(M^xi) is a genuine continuous
cube self-map and Brouwer gives a fixed point. This is a finite
deterministic choice among already constructed actual laws; no
pathwise anticipation or frozen-prior substitution occurs.

After the choice, the row is one deterministic function of (t,Y,w)
for both tags and after all source exits. It meets exactly the common
forecast premise used by NDF.

## 4. Regularization and the native limiting scope

The primal negative-square-root cost has oscillation at most
eps r H int_C r0 nu, while the cube penalty oscillation is at most
4eta. Dividing the primal positive-part objective by two therefore
gives exactly the GND16 error 2eta+(eps r H/2)int_C r0. The full
int r0 nu is finite for every sigma in (0,2), so no hidden annulus
jump-count factor remains. Fixed-stage Lipschitz constants may grow;
the source does not interchange this existence step with a native
uniform convergence claim.

If the asserted OWN-history D_net tends to zero in the given order,
the net source inequalities give both the time-averaged fidelity and
the complete bracket. The full lower stable row on a fixed receiving
ball then yields the original-position decoder. All comparisons use
the same observation time and actual original receivers. The NDF
common spatial mass is taken under the conservative row; source-box
exits and bounded-velocity tail losses are explicitly subtracted.
The contradiction therefore follows exactly conditionally on GND17.

The newly reduced gate permits cancellations across time and forecast
values. This audit supplies no estimate of those cancellations on a
native sharp counterfamily and makes no unrestricted theorem claim.
