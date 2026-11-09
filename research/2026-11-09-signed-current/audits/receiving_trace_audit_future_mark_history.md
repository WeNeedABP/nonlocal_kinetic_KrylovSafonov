# Audit of future-history risk chronology and the activity diagnostic

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.

CANDIDATE_VERSION: `notes/future_mark_history_risk_chronology.md`, blob `3bfbcf49dcd1dbed4cb03c30656ff523669e5cc3`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate worker reconstructed the sigma-field and first-order mixture identities, read the activity proof, and executed the exact rational certificate. No contribution to the candidate's derivation or finite model was made by this reviewer.

SCOPE_CHECKED_AND_NOT_CHECKED: MHC1--8, the reproduced finite-channel certificate, and the conditional-to-the-stated-law small-mark activity argument are checked. The brief existence paragraph is mathematically consistent with the finite-variation Lipschitz thinning construction, but is not a full independent construction theorem here. No actual native coarse/fine estimate or target counterexample is checked.

VERDICT: NO_GAP_FOUND in the stated algebraic and activity-observation scope.

## 1. Incoming revelation and receiving hiding are distinct

Given the mark, \((O,E,H)\) and \((O+E,E,H)\) generate the same sigma-field.
Thus their revealed risk agrees. Projection monotonicity gives the two
nonnegative deficits \(G=R_{\rm in}-R_{\rm rev}\) and
\(J=R_{\rm out}-R_{\rm rev}\), while the backward event change is \(G-J\).
Opening the window changes the augmented risk from \(R_{\rm out}\) to
\(R_{\rm rev}\), hence by \(-J\). Adding this augmented risk to the ordinary
risk consequently leaves \(G-2J\). This is an event calculation, as the source
states; it does not suppress other copy or physical terms.

For the finite continuous-time example, let \(m^e\) be the incoming
mark-weighted observed pair and \(\widehat m^e(o)=m^e(o-e)\) its received
pair. Constant total rate one implies \(\sum_em^e=m\). The observed derivative
is \(\dot m=\sum_e\widehat m^e-m\). Since the differential of binary risk is
\(u^2dm_0+(1-u)^2dm_1\), its backward derivative is exactly MHC5.

Revealing the no-event/event outcome and the mark changes risk at rate
\(-G\), with \(G=r(m)-\sum_er(m^e)\). The instantaneous receiving hiding is

\[
J=\sum_e\int \widehat m^e(do)
 [b_{\widehat m^e}(o)-u(o)]^2\ge0.
\]

Expanding this expression gives \(J=G-T\), independently confirming the
sign and interpretation used by the certificate. The constant residual rate
\(17/20\) after subtracting the fixed floor gives the same formula with that
rate multiplying \(r(m)\).

## 2. Exact computation reproduced

Executed `experiments/future_history_one_step_exact.py` using Python's
`fractions.Fraction`, without floating point. All assertions passed. The
reviewed script blob is `5408a77fdd6b9dd7a3ec4fb5f5b4604ad3191ed8`; its actual
output blob is `afef05daf281b620ea923b4cd6dd3ac830d7854e`.

The exact positive remainders were
\(T-J=2972/368125\) and, with the hidden additive floor and locally matched
copy, \(T_{\rm res}-J_{\rm res}=1043/59375\). The rows are positive, common
pointwise, increment-even on the cyclic group, and have ratio at most four.
The observation noise has full support. The candidate correctly does not
identify that finite noise law with the precise OSW kinetic copy, and labels
the example as an algebraic method diagnostic.

## 3. Infinite residual activity really can reveal the incoming state

For each residual annular channel, the truncated count minus its compensator
is an \(L^2\) martingale. Its bracket expectation is at most
\(m_{j,n}T\sup a_j\). Doob therefore gives MHC10. Both annulus families have
geometrically increasing mass along the specified truncations, so
\(\sum_n1/m_{j,n}<\infty\). Chebyshev, Borel--Cantelli and a countable sequence
of error thresholds yield uniform-in-time convergence of normalized count
errors on one fixed finite horizon.

Taking count differences recovers the integrals over every subinterval on
that same null-set complement. The observed residual history on
\((t,t+\tau]\) contains its own shorter prefix intervals. Right difference
quotients therefore recover \(a_1(X_t)\) and \(a_2(V_t)\), including the post
state at a jump, by càdlàg right continuity. Strict injectivity of each bounded
Lipschitz coefficient then recovers the full phase. The hidden additive floor
does not affect this argument because only correctly flagged residual marks
are counted.

Given the full incoming phase, the common Markov future is independent of the
initial tag. An independent copy adds no further tag information conditional
on that phase. Thus the augmented posterior is the ordinary physical
posterior and the augmented risk is \(r_{\rm phys}\). A deterministic live
field is revealed exactly. This explains a real zero-history-face issue for
finite-cutoff limiting arguments; it is not a PDE counterexample.

MOST_FRAGILE_STEP_RECONSTRUCTED: receiving hiding in the continuous-time
example is the nonnegative refit displayed above, and equals \(G-T\), rather
than being silently identified with incoming revelation. The history-recovery
argument uses uniform count convergence, so no separate exceptional version
is selected at every starting time.

SOURCE_AND_HYPOTHESIS_CHECKS: the finite certificate uses only its fully
specified model. The activity claim retains the stated actual càdlàg
compensator/common-family hypothesis. At \(\sigma<1\), the proposed thinning
construction has finite small-jump first absolute moment and Lipschitz state
coefficients; large common-floor jumps are finite in number and may be
interlaced. This audit does not turn that diagnostic into a sharp native law.

ISSUES: no material error found in the reviewed scope. The alternate signed
correction \(R_{\rm history}-R\), mentioned in subsequent discussion, is not
part of this frozen source and is not covered by this audit.
