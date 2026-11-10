# Independent audit of additive filtered tolerance and its closing budget

Date: 2026-11-10 UTC. Reviewer: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the auxiliary and explicitly conditional scope.**

## Exact source

Audited complete immutable source:
`../notes/additive_filtered_tolerance_and_native_closing_budget.md`,
Git blob `4ef430bf95004ef500f2e3b4cb7b4a0292e02d12` (AFT).

I independently reconstructed the raw receiving identity, normalized count
extension, accepted-volume formula, changed-law package, full new Brier sender,
and generalized-amplification arithmetic. The inputs checked here include CAV v2
`6afb434009ce944069301ece1ae8c2814f8b583d`, NPC
`6f887c1742cb9e966841b643d2a6ce4421b01519`, and their audits
`2c674764eddf509df6aa80abc248d6e363274304` and
`a5f0d3eb59d4ee9ec4388e8aa4ef32710279e503`.
The later interfaces use FCG v2
`c2c49d6b02fec27d1d2b795482503c77d2a5cb29`,
NPE `abd44ddffd12953e2994b79df4f5e38fb96f9e83`,
LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`,
and GAC v2 `369338011ea2f0a62edd4920776cbb9245f73264`.

## 1. Actual native budget and source geometry

For the same closed raw branch,
\(\Delta H+|\Delta W|=2(\Delta H)_+\). Thus the tolerance
\(\delta=(c{\cal A}_W+\varepsilon_\alpha)/M\) gives exactly
\[
 JH+J|\Delta W|\le2c{\cal A}_W+2\varepsilon_\alpha .
\]
The original folded margin absorbs the first term. The remaining forcing
integrates to \(2T\varepsilon_\alpha\), giving the stated budget
\(D_\alpha=\alpha+T\varepsilon_\alpha\), up to structural constants.

The normalized count product still receives the TRUE postproposal value,
including null proposals. Its new term is \(2\varepsilon_\alpha/M\),
whereas the weighted forcing is paid by the bounded moments of N/M.
Clipping and bounded-square proposal terms keep their favorable signs.
The full raw/clipped drift, actual bracket and phase fidelity therefore
have the same D_alpha budget. The overshoot and driver arguments depend
on the fixed receiving ball, not this tolerance or M. NPE's entropy
argument applies with the new budget on this same law.

The accepted threshold is \(\min(\delta,\mathrm{gap})\). Substituting it
in the exact rearrangement gives the maximum of
\(M{\cal A}_W/(c{\cal A}_W+\varepsilon_\alpha)\) and
\({\cal A}_W/\mathrm{gap}\), as in AFT5. The zero-curvature and exact-cusp
cases are separate and correct. Density normalization preserves the
interior and branch restrictions. An O(epsilon_alpha) curvature integral
does NOT imply a typically vanishing curvature/tolerance ratio; AFT
expressly retains this obstruction.

In the cosine calibration, dividing the accepted-height inequality by
the exact amplitude gives AFT8. If epsilon_alpha=alpha L_alpha,
the ratio \(L_\alpha/(\alpha M)\) distinguishes complete acceptance from
the small interval. In the latter regime its squared radius and variance
are comparable to that ratio. This is an instantaneous source calculation.

## 2. Flat-core transform and the complete new current

Every nonnull filtered receiver still has g_R(y)=1. Hence Jg_R>=0,
and the bounded product-start likelihood and its endpoint factor are
independent of M and epsilon_alpha. FCG's SAME optional absolute-jump
sum and bracket transfer, while NPE pays the new full clipped drift.
This yields AFT10 with D_alpha and its stated stable-order factor.

I reconstructed AFT11--13 on the changed generator. The transformed even
base has a structural tempered lower bound, a comparable small-mark upper
bound, and bounded full large-mark rate at fixed R. A sufficiently small
copy coefficient leaves a positive common component. The base live-field
cross spends HALF of that common defect and costs O(D_alpha) on small marks;
its complete large-mark part costs O(sqrt(D_alpha)).

The added filtered kernel is included ONCE in the sender measure G_i^J.
It is not assigned evenness or a pointwise comparison with the common base
component. Its whole homogeneous Brier sender remains in H_new.
Only its live-field cross is paid: the color-gradient difference is bounded
by two, so the SAME actual weighted filtered absolute-jump sum gives AFT12.
This retains every receiving tail and true exit.

For fixed h_0, the reverse source is bounded by B/h_0 because the actual
postproposal birth vector is nonnegative and the mixture color vector
dominates h_0 times the recent vector. The full P^g receiver, including
its live field and null/history record, is essential. There is no source-age
derivative. The actual BV pairing is O(D_alpha Phi_sigma(D_alpha)).
These estimates imply the claimed O(sqrt(D_alpha)) total native remainder,
without estimating or discarding the filtered homogeneous sender.

## 3. Original spatial exponent and deterministic amplification

The spatial exponent is still alpha/(1+sigma). The layer-cake denominator
is therefore alpha, even though the law's spatial and phase fidelity now
cost D_alpha. Both terms yield D_alpha/alpha in the integrated fine budget.
The displacement contribution remains a structural constant. This verifies
AFT14 and the numerator in AFT16; replacing it by a uniform constant would
be an error.

Conditionally on the COMPLETE new-current premise AFT15, GAC averaging gives
\[
 {C(1+D_\alpha/\alpha)\over H(Z_\alpha)}
 +C G(Z_\alpha)\sqrt{D_\alpha}
 +C\int\mathcal G\,de .
\]
The same one good-horizon set handles uniformly tight remainder clocks.
The new current premise has not been inferred from an estimate for the old law.

For AFT18, continuity and monotonicity ensure
\(G(Z_\alpha)\le\alpha^{-1/4}\), \(Z_\alpha\to\infty\), and
\(H(Z_\alpha)\to\infty\). Also
\[
 L_\alpha\le\sqrt{H(Z_\alpha)}
       \le\sqrt{Z_\alpha}\le\alpha^{-1/4}.
\]
Thus \(L_\alpha/H\le H^{-1/2}\to0\),
\(\alpha L_\alpha\to0\), and
\(G(Z_\alpha)\sqrt{\alpha L_\alpha}\le\alpha^{1/8}\).
The chosen floors lie inside the original native range for small alpha.
All finite parameters are fixed before the classical and true-exit limits.

## Verdict

The source's auxiliary estimates and conditional comparison pass.
They enlarge the admissible error budget and remove one specified
small-amplitude receiver collapse below its exact rate threshold.
They do not establish typical receiver broadness, common minorization,
control of the added filtered sender, actual mixing, or target closure.

Written through the functioning GitHub connector during the executor outage.
No numerical verification is claimed.
