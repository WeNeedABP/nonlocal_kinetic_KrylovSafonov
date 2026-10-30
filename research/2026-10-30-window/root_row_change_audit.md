# Independent reconstruction of the two sharp-rate row-change lemmas

Date: 2026-10-30. Reviewer: `/root`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent mathematical reconstruction
of the two separate workers' written proofs, not formal verification.
VERDICT: NO_GAP_FOUND in the finite-cutoff and stated full-mark limit scopes.

## Exact sources and scope

MPR: `scalar_margin_preserving_row_changes.md`, blob
acdb76f3e77a92916ba011b54cd466ebc5c56ca6. DLS:
`cutoff_downward_scalarization_linear_rate.md`, blob
4720d89cb3be3ae937a8e9641c4c021af403046c. Both import TSC's actual-law
construction and deterministic sharp-field envelope. TSC's complete proof
and the displayed MRP/OLU inputs were read at their stated scopes.

## MPR: the finite-variation margin, including the endpoint

Under the finite-annulus likelihood, the field's extra drift is
J'=(e_I/2) integral D_w U r_t(w) nu(dw). The factor one half is the
even-pairing factor. The possible continuous part of the field martingale
has zero covariance with the pure-jump likelihood. Therefore
|dJ|<=theta dA and B=A-J is continuous increasing, with
(1-theta)dA<=dB. Original pathwise domination survives equivalent measures.

Crucially, the deterministic range envelope is evaluated under the NEW
law. Its stable upper bound and spare initial moment give the same
O(alpha) L2 overshoot. Stopped expectations of Y=Y0+N-B then give
E B<=C alpha without any likelihood constant. Integration by parts in
B Y gives the stated E B²<=C alpha. This also supplies the true corrected
square-integrable martingale and pays its bracket. Clipping preserves
O(alpha) source/deficit by the exact same Tanaka argument used in TSC.

At theta=1, B is still increasing and the field estimates survive, but
the estimate for A through B does not. MPR explicitly keeps this distinction.
For theta<1, fixed-annulus curvature functionals and uniform moments pass
to the full-mark control limit. Arbitrary pointwise coefficient formulas
are not asserted to pass; the affine scalar mixing formula does pass
when both old and new controls are carried. The new half-width and
guaranteed margin decrease by the same eta*b. Thus their difference is
invariant. Alternating this mixing with TSC does not improve the original
contrast using the displayed inequalities alone.

## DLS: downward likelihood and an independent discounted proof

For c=lambda_*, the finite-cutoff likelihood ratio gamma=c/k lies in
(0,1]. Its jump product is at most one and its compensator exponential
is at most exp(T integral_(|w|>delta)(Lambda_*-c)nu). This is a PATHWISE
upper bound on the true likelihood. Hence E_P A and E_P A² are each
bounded by that factor times their Q expectations: both preserve the
linear alpha rate at each fixed cutoff. No L2 Holder inequality is needed.
The cutoff dependence remains exponential and is not uniform.

The alternative discounted proof also checks. Its receiving estimate
j<=q_delta Y+e includes the needed correction q_delta*Y^- when replacing
the actual removed rate by its deterministic bound. The deterministic
range envelope and beta moment pay both the current and receiving
overshoots under the new law. Discounting yields S=martingale-C with
C increasing and A_T<=exp(qT)C_T. The two integration-by-parts estimates
pay E C and E C².

An initial stopped-time sentence incorrectly moved the random factor
exp(q tau) outside an expectation of signed S_tau. The reviewed revision
repairs this by using S_tau>=-O and first replacing it by S_tau+O.
The additional E O is O_delta(alpha); the stated conclusion is unchanged.
The full original field drift -A+J remains in every subsequent source
and energy estimate. OLU's fixed-scale classifier can be rerun for each
fixed delta. FAS4 had already retained that tag by a different argument;
DLS improves the finite-alpha source and martingale rate, not the
cutoff-uniform information passage.

## What is not established

Neither lemma proves SPO's tagged scalar forward defect, communication
for the scalar-large-mark class, a cutoff-uniform classifier estimate,
or the unrestricted classical Holder target. The failed width/margin
iteration is an obstruction to this particular certificate, not a
nonexistence theorem for a better signed argument.
