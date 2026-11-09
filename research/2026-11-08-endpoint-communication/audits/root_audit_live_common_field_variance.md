# Independent audit of the live common-field variance reduction

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `../notes/live_common_field_variance_and_temporal_covariance_reduction.md`,
Git blob `f066d819b4eb1a71c447b6ac84d110b2e2c0553c` (LCV).
Verdict: **NO_GAP_FOUND in the stated auxiliary temporal reduction.**
The remaining covariance term is not estimated by this audit.

## Provenance and exact inputs

The complete LCV and RIC candidates were read and reconstructed. The
reviewer had independently reviewed AHB/LHP/CAP, and read the exact
SFC and CBR sources used for the copied current. The author separately
recovered the older MC/FMC ancestry in
`../notes/raw_covariance_recovered_provenance.md`, blob
`74dda30b71e39738a9e888394d31a7f7dbc4bb3a`.
The generic live-color cross algebra and common-field covariance
obstruction are inherited interfaces, not newly discovered by LCV.
Its present role is the conditional TSC/CAP long-history budget and
source-compatible regularized variance reduction.

The reviewer supplied the elementary incoming/outgoing squared-error
observation for immutable tags before this note was written. The live
field second-moment product, conditional clipped budgets, and full
variance balance were independently reconstructed here. This is
written mathematical scrutiny, not formal verification.

## Conditional clipping and the same weighted history

For Y=Y0+N-A, conditional Tanaka gives the displayed convexity
compensator bounds: in the negative-part formula the increasing A
term has the favorable sign; in the upper-part formula its cost is
at most the conditional A increment. Initial convex terms are
nonnegative and are only dropped in the indicated upper bounds.
The resulting variation bound is controlled by
H_s=Y_s+2 Xi_T(Z_s), which is nonnegative since the conditional
range envelope includes the current overshoot.

For the clipped deficit D, its squared semimartingale identity gives
the full martingale bracket. Its terminal square is at most its
terminal deficit, and the finite-variation product is bounded by
twice the paid variation. No absence of a continuous martingale
part of the LIVE field follows merely from the pure-jump physical
velocity, and LCV correctly retains that part.

At a source, these conditional estimates are applied to the actual
POSTstate before predictable compensation. In the weighted bracket
integral the source weight is predictable: the future increment after
a source excludes its birth jump. Positive Fubini therefore produces
exactly the conditional future bracket in LCV2. A postweight would
have an additional birth square; it is not used. The field's finite
variation is continuous, so its weight has no analogous jump ambiguity.
This verifies the O(D_alpha(T)) long-history estimate with
1+(T+C_Gamma)||f||_infinity, retaining the original TSC law.

## Exact variance balance and signs

The frozen-label part of the copied square-information derivative is
C_F-J_F. The actual field/phase product adds twice the jump cross
X_F and the field-source pairing with the smoothed posterior. The
second-moment derivative adds the full physical bracket and the
pairing with F. Subtracting information from the second moment, then
reversing direction to t=t0-tau, gives precisely LCV6:
C_F-J_F+2X_F, minus both bracket contributions, minus the signed
field-source pairing, plus the backward population-source term.
The possible continuous field martingale has zero cross variation
with a smooth physical phase test, whose continuous martingale part
is zero. Its own bracket is still present in the second moment.

The source difference has true incoming F_pre and true outgoing
F_post. Combining its second-moment and perspective products gives
Err_in(F_pre,m)-Err_out(F_post,m). No source conservation of the
field mean or square is assumed. The outgoing error is nonnegative;
the incoming domination and ordinary population floor bound the
remaining term by f r_F/theta. This is valid for the original
weighted row with its source term written separately. Adding the
row from a diagonal likelihood again would double count that term.

Conditional Jensen bounds the squared smoothed posterior increment
by its actual copied increment. The original k upper bound and
residual lower bound lambda_*-A then give the stated comparison to
J_F. Cauchy--Schwarz and Young absorb twice the jump cross into
one half of J_F at a structural multiple of the paid physical jump
energy. The negative continuous bracket can be dropped in this
upper bound. The resulting inequality LCV10 has the correct sign.

## Chain rule and actual endpoint strips

On a fixed positive-copy interval the frozen-label current has the
usual integrable score majorant; the field variation and bracket
have the paid finite variation. The resulting variance is continuous
and of bounded variation on a fixed diagonal. The continuous BV
chain rule for log(r_F+eta) therefore applies, retaining any singular
continuous field variation as a measure. Integrating over terminal
times uses positive Fubini for its absolute bound; it does not assume
that the field variation has a physical-time density.

The common bounded field differs from the immutable tag by the
actual weighted O(epsilon_alpha) error. The elementary square-risk
comparison gives the coarse lower bound on the earlier physical
strip [1,2]. At zero copy the field is a deterministic function of
the physical phase, so its conditional variance is zero, regardless
of whether it is exactly binary. For each fixed native field and
history, the continuous bounded field is an admissible predictor
under the positive approximate-identity copy. Dominated convergence
against the actual finite count weight justifies the arbitrarily
small fine variance on the shifted later strip.

After division by r_F+eta, all explicit field variation and bracket
costs are at most C epsilon_alpha/eta. The source cost is bounded
by its actual finite clock. Jensen at the fine face and the true
coarse lower bound therefore give LCV12 with leading coefficient
theta_0 log(1/epsilon_alpha). The covariance current, with half of
its negative Dirichlet term retained, must carry that pressure.

This does not prove an upper bound for that current. The separate
static common-state diagnostic shows that physical velocity
curvature cannot control it pointwise, but does not refute a signed
space-time estimate using the full actual field equation. The
unrestricted target remains unresolved.
