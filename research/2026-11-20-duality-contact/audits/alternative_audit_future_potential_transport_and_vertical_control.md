# Independent audit of FCP35 — future-potential propagation and singular-control classification

20 November 2026. Auditor: /root/duality_alternative.

Candidate `envelope_future_potential_characteristic_height_propagation.md`,
blob `10430b75567df7054dad85b0e8fc24c3404326e2`.

**NO_GAP_FOUND in C1--C20 at the declared phase-independent, globally
nonnegative, globally source-bounded scope.** This audit does not extend the
conclusion to an adapted or phase-dependent original row.

## A1. Primary derivative input and the exact convolution

I independently read Hou--Zhang arXiv:2410.18614v2, Theorem 1.1 and
Remark 1.3, while auditing FHD35. The same lower profile and fixed-order
derivative upper profile imply C4 for the isotropic constant-row kernel.

For deterministic \(k_n(t,w)\), the additive velocity process splits into
independent infinitely divisible branches of intensities
\((\lambda/2)\nu\) and \((k_n-\lambda/2)\nu\). Their integrated velocity
noises add in phase. Thus their phase laws convolve exactly, as in C5.
The kinetic shear of the initial phase is unchanged.

Differentiating only the first convolution factor preserves its relative
derivative bounds. An initial velocity derivative applies the operator
\(hD_x+D_v\); each term of its fixed-order expansion has scale
\(h^{-l/\sigma}\). This proves C6 uniformly over the arbitrary deterministic
time and mark dependence. Conditioning an adapted coefficient process
would not give this independent decomposition; the candidate expressly
does not do so.

## A2. Fixed future and material derivative sign

The terminal calendar time \(S\) is fixed throughout C7--C14. The full
variation-of-constants formula gives
\[
F_n=U_n-J_n,\qquad |J_n|\le A(S-t),\qquad P_nU_n=0.
\]
The per-stage boundedness or subcritical growth assumptions justify all
full receiving integrals. Relative phase derivatives of the transition
kernel give C9 for \(U_n\), and hence its global exponential comparison
C10.

For \(|w|<1\), the actual velocity Hessian bound along the segment,
together with C10, gives
\(\delta_w^2U_n\ge-C_b|w|^2U_n\). For large marks nonnegativity gives
\(\delta_w^2U_n\ge-2U_n\). Both negative bounds are integrable for
\(0<\sigma<2\), so the ORIGINAL full row satisfies
\[
L_nU_n\ge-C_bU_n.
\]
Because \(P_nU_n=0\), the resulting sign is
\(DU_n=-L_nU_n\le C_bU_n\). Integration along a free characteristic
therefore gives the upper propagation C13, not a lower propagation.
Combining it with the same-time logarithmic comparison and the two
bounded-source correction terms gives C14 exactly.

At each fixed stage, the kernel and growth assumptions provide the local
absolute continuity along the characteristic needed for this integration,
even though the coefficient is only measurable in time.

## A3. Height and regularity consequences

C14 yields compact phase bounds from a finite entrance value; for a
tight entrance distribution one integrates over a compact set with its
explicit positive mass. No terminal first-moment uniform integrability
is used.

The bounded source potential is treated by C15. Its velocity translation
integral splits at \(r=|w|^\sigma\), giving respectively
\(|w|^\sigma\), \(|w|\log(1/|w|)\), and \(|w|\).
The spatial derivative scale is \(r^{-1-1/\sigma}\). Splitting at
\(r=|h_x|^{\sigma/(1+\sigma)}\) gives C17 with the stated exponent.
The positive future potential is smoother on the buffered strip.
These estimates do not assert temporal equicontinuity.

The conditional finite-height-color conclusion is also correctly scoped:
a uniform bound at an entrance sequence gives bounds on each compact
future set, and a joint lower trace is then finite there. Applying this
to both complementary families would contradict disjoint finite domains
only if BOTH families satisfy the declared phase-independent global
hypotheses. No such premise is asserted for the target.

## A4. Normalized control closure

The map \(F\mapsto F/(1+F)\) is globally Lipschitz on nonnegative heights.
Thus C16 gives C18 uniformly on each compact source set, with a slightly
larger compact for the small receivers.

Let \(J_n\) be the normalized joint mark measure of \((w,\zeta)\).
For any fixed \(\delta>0\),
\[
J_n\{|w|<\epsilon,\ |\zeta|>\delta\}
 \le \delta^{-2}\int_{|w|<\epsilon}\zeta^2J_n
 \le C_K\delta^{-2}v_\sigma(\epsilon).
\]
This excludes any limiting vertical Lévy mass at \(w=0,\zeta\ne0\).
The same uniform square bound, together with
\(\int_{|w|<\epsilon}|w|^2k\nu\le C\epsilon^{2-\sigma}\),
excludes a continuous vertical diffusion defect and any cross diffusion
there.

At \(q=0\), every fixed physical annulus has limiting mass zero because
its marginal is \(qk\nu\). The far physical-mark tail is uniformly
\(O(R^{-\sigma})\); the bounded height truncation makes that tail harmless
also for the triplet convention. Exhausting the annuli and then using the
small-mark estimate leaves no joint jump measure at all.

Finally,
\[
b_r=qP_nr=(A+1)q-1
\]
is an exact closed drift identity. Hence the only singular operator is
\(-\partial_r\), with no vertical diffusion or jump term. This is drift
in the compactified height coordinate \(r\). It is a statement about
admissible normalized controls and their forward equation, not a claim
that the singular random measure is carried by the particle path.

The FHD far-height example is consistent with this classification:
its receiving probability and bounded-resolvent square work vanish,
while its first receiving-height cost survives in the normalized drift.
Thus the conclusion cannot be strengthened to a zero singular operator.

The unresolved target interface remains a source-preserving replacement
for the positive future-potential regularization and C11 in a genuinely
phase-dependent row.

