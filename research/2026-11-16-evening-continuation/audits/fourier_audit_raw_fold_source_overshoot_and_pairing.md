# Independent audit of raw-fold source overshoot and pairing

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: RFO26 v2,
`../notes/native_raw_fold_source_overshoot_and_unclipped_pairing.md`.
Frozen candidate blob: `9cb41c9b9d249cdee8f303a237954563ebefd410`.
Verdict: **NO_GAP_FOUND for the stated refinement.**

The complete v1 (`42fc995572c4683d88ce7577a4586ce5838aa9b3`) was
reviewed first. Two wording clarifications were sent to the author: state the lower
bound on \(p\) explicitly, and make the inherited complete signed
regularization convention for nonsmooth raw folds explicit in
RFO10--11. The v2 diff was checked: it makes exactly those clarifications
and records the preserved version, with no estimate changed. The actual
Hölder application has \(p>1\). The audit does not assert fresh source curvature,
an unsigned commutator bound, or a target resolution.

## 1. Sources inspected

The candidate was read completely. The reviewer also read the complete
AHB (`1f03dfed40ed048469ae409ca9921d6bc36be82c`), CPB
(`9c264371414cff9e6206dfe9c9abb6c36147c00d`), NLA v2
(`a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`), and FPT26 v2
(`52a197b9a4504b19e272aa8375aeb26b85d99c35`), together with GSM v2
Sections 1--3, including its exact gray stop and the scope of the
remaining good-sender coercivity. WMC26 v1 was independently audited
in `fourier_audit_weighted_mixed_jump_curvature_interpolation.md`.
The inherited classical-realization and selection theorems inside
those sources were not reproved from first principles in this audit.

## 2. Full source overshoot under both receiver weights

On a fixed strip, AHB3 gives the actual two-anchor bound
\[
 \operatorname{dist}(U_\alpha,[0,1])
 \le C\alpha(1+\log R)R^\alpha,
 \quad R\le C(1+|x|^{1/(1+\sigma)}+|v|).
\]
The original even-row maximal estimate applies to the full product
receiver because it has every fixed moment below \(\sigma\).
NLA7 transfers the spatial moment to the same natural parents by its
bounded prefix density. Both \(\eta\) and normalized \(g\) have a
finite \(\beta\)-moment for the chosen \(\beta<\sigma\).
Consequently \(ER^\beta\le C\) under either displayed literal source.

For fixed finite \(p\ge1\), making \(p\alpha<\beta/4\) leaves ample
margin to bound \((1+\log R)^pR^{p\alpha}\) by \(C_{p,\beta}R^\beta\).
The overshoot moment is therefore \(O(\alpha^p)\). Inside the growing
box, CPB's uniform approximation transfers it to \(W_j\). Outside,
its actual global bound contributes
\(C R_j^{p\alpha}\) times a probability at most \(CR_j^{-\beta}\).
This is precisely the vanishing term in RFO3. The order is correctly
fixed \(\alpha\), then \(j\to\infty\), then smaller \(\alpha\).
The same argument with the path maximum and the TRUE box overshoot
pays the stopped raw-parent moment; it does not replace an overshooting
state by a boundary value.

The raw error decomposition is exact, and
\(|\operatorname{clip}W-i|^p\le|\operatorname{clip}W-i|\) for
\(p\ge1\). Thus RFO6 uses the available linear clipped source error
without falsely improving its exponent. For the heavier receiver,
WMC12 is applied only to this bounded clipped error. The unbounded raw
overshoot is paid separately by its just-proved \(g\)-weighted moment.
This gives RFO7 with exponent \(\sigma/(d+2\sigma)\); it does not
assume \(g\) and \(\eta\) are pointwise comparable.

The source mass remains finite and structurally bounded. Jensen over
that measure supplies its ordinary mass factor, absorbed in the
displayed structural constants. No individual small fiber is
renormalized and no later survival event is imposed.

## 3. Raw stopped drift, fold, and weighted parent test

CPB/GSM's raw stopped drift and bracket estimates are adequate before
clipping. For a raw semimartingale \(F=F_0+M+B\), concave Tanaka for
\(H=\min(F,1-F)\) gives
\[
 H=H_0+\int s(F_-)\,dM+\int s(F_-)\,dB-K,
 \qquad K\ge0,
\]
with slopes of absolute value at most one. Hence
\[
 EK_T\le EH_0+E\operatorname{dist}(F_T,[0,1])+E\operatorname{TV}(B),
\]
and its martingale bracket is bounded by the raw bracket. This is the
needed replacement for the clipped argument's lower bound \(H\ge0\).
The raw negative overshoot, already paid above, is retained.

The exact natural prefix density bounds the old variation terms. Its
new martingale drift is the full cross bracket with \(g\); the endpoint
\(g\) cancels its denominator, as in FPT3. Cauchy--Schwarz against
the original raw bracket and the bounded full jump square of \(g\)
gives \(O(\sqrt\delta)\). No lower bound on \(g\) or cutoff of a
receiving tail is used. The same proof applies to the raw fold.

For the old velocity choose \(1<q_*<d+\sigma\). NLA7 gives
\(E^g|p_t|^{q_*}\le C\sup_v|v|^{q_*}g(v)<\infty\).
The independent \(\eta\) receiver has moments below \(d+2\sigma\).
With conjugate exponent \(p=q_*/(q_*-1)>1\), the full source
\(L^p\) bound on \(W_j(t,X_t,v)-F_{\rm raw}(t)\) is
\(C\delta+C\alpha^p+o_j(1)\). Hölder then gives exactly
\(C\delta^{1/p}+C\alpha+o_j(1)\) in RFO8. Because the test bound is
linear in \(1+|p|+|v|\), no unproved mixed parent/receiver moment
is introduced.

At each fixed receiver parameter \(v\), the test evaluated on the
old spatial path has finite variation. Consequently the FPT7 product
identity has no physical jump bracket with the stopped raw field.
The exact endpoints and the \(O(\sqrt\delta)\) old drift are retained.
Its replacement by a compact-time or justified averaged bound is
therefore legal. The source near-bit estimate is only integrated in
time; it does not pay every selected endpoint separately.

## 4. Affine loss and residual signs

At a bit, \(B_Z+A_ZI\) is exactly the source matrix Brier loss.
The raw correction is
\(A_Z(W-I)-C\min(W,1-W)\), and RFO6 bounds its absolute integrated
source expectation by \(C\delta\). Nonnegativity away from the bits
is neither true in general nor claimed.

The product rule for \(B_Z+A_ZW-CH_{\rm raw}\) has the mixed term
\(+\Gamma_Q(A_Z,W)\), the field terms
\(+A_ZA_QW-CA_QH_{\rm raw}\), and no \(\Gamma_Q(W,W)\) term. Its
outer clipping Bregmans have indeed disappeared. For the nonsmooth
raw fold, these formulas use the inherited smooth-fold/finite-annulus
complete signed identity and its Tanaka limit, rather than separate
fresh integrals presumed finite uniformly in \(j\).

The exact literal product commutator is
\[
 \mathcal C_B[\phi]
 =E_{\mu\otimes\eta}[(p-v)\cdot\nabla_x\phi-L_Q\phi]
 =\frac d{dt}E_B\phi-E_BD_Q\phi.
\]
Both the sign and the full natural receiver generator are correct.
Thus a favorable field reserve in \(D_Q\phi\) reappears with the
opposite sign in the commutator. The raw old-parent pairing does not
independently pay that receiver term. WMC's mixed-term estimate uses
full product curvature; it cannot be silently restricted to GSM's
good senders. The explicit bad gray/outside-box curvature in RFO is
a real remaining obligation.

The refinement removes an unnecessary clipping comparison at the raw
source, while preserving the source chronology, all true exits, the
good-sender restriction, and the still-unpaid commutator. Within those
scopes the calculations are accepted.
