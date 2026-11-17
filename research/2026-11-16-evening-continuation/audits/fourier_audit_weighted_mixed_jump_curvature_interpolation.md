# Independent audit of weighted mixed jump interpolation

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Candidate: WMC26 v1,
`../notes/native_weighted_mixed_jump_current_below_fold_curvature.md`.
Frozen candidate blob: `0f49016f992df19e9c2fb30a751ba2455959d3b1`.
Verdict: **NO_GAP_FOUND at the stated literal-product weighted-estimate
scope.** This does not certify availability or smallness of the receiver
curvature, a sign for the source, or closure of the target.

The complete candidate was read and its dyadic, full-tail, and
interpolation calculations were reconstructed. The estimate is
standalone for the displayed product source; it does not need an
unproved fresh quadratic energy bound.

## 1. Exact dyadic identity and integration order

For \(\Delta_wF(v)=F(v+w)-F(v)\),
\[
 2\Delta_wF(v)=\Delta_{2w}F(v)-\delta_w^2F(v+w).
\]
Iteration at the SAME starting velocity gives WMC2 with coefficient
\(2^{-j-1}\) and center \(v+2^jw\). Both the terminal displacement
and every center shift have size below one. Consequently the Student
weight at each translated center is uniformly comparable with the
original weight, and the terminal term is bounded by
\(C2^{-K}e_\eta\le C|w|e_\eta\).

Multiplication by \(|w|\nu(dw)\), followed by \(u=2^jw\), gives
precisely the factor \(2^{j(\sigma-2)}|u|\). The condition
\(|w|<r\) imposes \(j\ge\max(0,\lceil\log_2(|u|/r)\rceil)\), up
to measure-zero boundaries. The original condition \(j<K(w)\)
only reduces the integration set; enlarging it to \(|u|<1\) is legal
because all terms are nonnegative. Thus the geometric series is at most
\[
 C_\sigma |u|\min\{1,(r/|u|)^{2-\sigma}\}.
\]
For \(|u|\le r\), this is at most \(Cr\). For \(|u|>r\), it is
\(Cr^{2-\sigma}|u|^{\sigma-1}\), bounded by \(Cr\) when
\(\sigma\le1\), and by \(Cr^{2-\sigma}\) when \(\sigma\ge1\).
This proves WMC4 with \(\zeta=\min(1,2-\sigma)\), including
\(\sigma=1\) without a missing logarithm. The terminal term integrates
as \(C e_\eta\int_0^r s^{1-\sigma}ds\), giving WMC5 exactly.

This use of translation under \(\eta(v)dv\) is essential. It cannot
be replaced by a pointwise estimate at one sender or by an arbitrary
singular velocity prior. It also does not preserve an arbitrary
good-sender subset without additional boundary terms.

## 2. Complete receiving-tail calculation

For \(R=\langle v'\rangle\), on \(|v-v'|\le R/2\) the two Student
weights are comparable; integrating the stable kernel outside radius
\(r\le1\) contributes \(Cr^{-\sigma}\). On the complementary set,
the stable kernel is at most \(CR^{-d-\sigma}\), and \(\int g<\infty\).
This proves WMC6 with the stated full, unbounded receiving domain.

The identity \(\eta(v)Q(v,w)=c_\eta q(v,w)g(v)g(v+w)\) is exact.
Applying WMC6 first at the outgoing endpoint and then, after changing
variables \(v'=v+w\), at the incoming endpoint proves WMC7. No sender
or increment symmetry of \(q\) is needed here; its upper bound suffices.
For the small marks, the ground ratio is uniformly bounded and
\(|\Delta_w A|\le M|w|\). For the remaining marks,
\(|\Delta_w A|\le2\). These give WMC8 without a missing drift term,
because the bilinear jump form consists only of increments.

Choosing a sufficiently small structural multiple of
\((\epsilon/M)^{1/\zeta}\), capped at \(1/4\), gives the
\(\epsilon D_\eta\) coefficient. The two remaining terms are bounded
by the deliberately nonsharp polynomial in WMC9. Constants are allowed
to depend on the fixed order \(\sigma\); no uniform limit as
\(\sigma\uparrow2\) is asserted.

## 3. Natural correction and the distinct weaker weight

For the canonical ground generator, subtracting the original paired
generator yields exactly WMC10. On small marks the relative ground
increment is \(O(|w|)\), so the preceding dyadic estimate applies.
The medium annulus between the chosen small radius and one is paid
by a finite \(r^{-\sigma}e_\eta\) term.

For \(|w|\ge1\),
\[
 \eta(v)|g(v+w)-g(v)|/g(v)
 \le C\{g(v)g(v+w)+g(v)^2\}.
\]
The first summand is paid by WMC6. For the second, its outgoing part
is paid by \(e_\eta\), whereas its incoming part involves
\(\eta*\nu_{\{|w|\ge1\}}\le Cg\), and hence \(e_g\).
The candidate correctly retains this different norm in WMC11.

For \(|F|\le L\), the split at radius \(R\ge1\) gives
\(e_g\le C R^{d+\sigma}e_\eta+CL R^{-\sigma}\).
Optimization gives the exponent
\(a=\sigma/(d+2\sigma)\) in WMC12, with the correct power
\(L^{1-a}\). After integration over a source of total mass \(M_B\),
the corresponding estimate contains
\(M_B^{1-a}(\int e_\eta)^a\); this is the finite-source
Hölder/Jensen statement made in the candidate, and is uniform when
that source mass is uniformly bounded. Unbounded sharp fields require
the separate growth/moment argument explicitly reserved in the note.

## 4. Scope of the folded application

The source remains exactly \(m_i(dt,dx)\eta(v)dv\), with the same
retained label and parent measure. No density in \(x\) and no future
conditioning are inserted. The estimate controls a mixed term by a
small multiple of the FULL displayed product curvature plus weighted
error. It does not prove that this curvature is available in the
complete ledger. In particular, a curvature bound valid only on a
good box does not pay the omitted gray or outside-box contribution,
and a term canceled by the exact product commutator cannot be spent
again. The candidate states all these restrictions.

The reviewer did not re-audit all inherited CPB/GSM/FPT statements in
this note. Their application is conditional on their exact scopes;
the standalone WMC1--12 calculations above do not enlarge them.

No material correction is requested. The independent estimate is
accepted as a lower-order, full-tail product-source interpolation,
not as a native source-curvature or communication theorem.
