# Audit of the corrected folded-height relative exponential clock

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.

CANDIDATE_VERSION: `notes/native_relative_folded_height_exponential_clock.md`, Git blob `7ba22c6e64b07a5dc6cb1b6db5f0f2ba3de0e714`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker read and reconstructed the complete candidate, the complete FPR source at blob `7c1ff7b4ed5a69584c75f81e158f04698308def3`, and the complete AHB source at blob `1f03dfed40ed048469ae409ca9921d6bc36be82c`. The AHB bytes were retrieved at the fixed repository commit and their Git blob hash verified. This reviewer did not propose the integrating-factor construction. The review is independent written scrutiny, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: the pointwise positive-height correction, actual-law Lyapunov formula, stochastic integrating factor, conditional stopping inequality, and stated relative Gronwall consequence are checked. The common-family existence theorem and ancient sharp-profile construction are used at the frozen input versions, not re-proved. No likelihood comparison, copied-current estimate, new spatial communication estimate, or target regularity theorem is checked.

VERDICT: NO_GAP_FOUND in NRH's written auxiliary scope.

## 1. The deterministic range correction is available at the claimed scale

AHB3 identifies the two-anchor range estimate
\(C\alpha(1+\log R)R^\alpha\) from the exact ancient profile. Its gauge on
a fixed time strip is bounded pointwise by
\(C_T(1+|v|+|x|^{1/(1+\sigma)})\); the path supremum is taken only in the
subsequent application of that deterministic bound. Consequently
\(R\le C_T(1+|z|)\) is enough here.

For \(\alpha\le\beta/8\), choose any exponent strictly between
\(\beta/8\) and \(\beta/2\) to dominate the logarithm uniformly in
\(\alpha\). This gives
\[
(1+\log R)R^\alpha\le C_{T,\beta}(1+|z|)^{\beta/2}
\le C'_{T,\beta}(1+|z|^2)^{\beta/4}.
\]
Thus NRH3 follows from the actual AHB3 input; it is not inferred from an
expected overshoot estimate. Since
\(\min(u,1-u)\ge-\operatorname{dist}(u,[0,1])\), the choice of \(B\)
does give
\[
G=H+B\alpha Q\ge\alpha Q\ge\alpha
\]
pointwise throughout the strip. The same inequality holds at left
limits because the phase path is càdlàg and the field is continuous.

At the prescribed initial tagged law,
\(H_0\le|U_0-I|\), and \(EQ(Z_0)\) is bounded by its stated
\(\beta\)-moment. Hence \(EG_0\le C\alpha\), including the possibility
that \(H_0\) is negative before adding the correction.

## 2. The Lyapunov martingale formula does not require an unproved first moment

Write \(\gamma=\beta/2<\sigma\). The transport derivative is bounded by
\(C Q\), because
\[
\frac{|x||v|}{1+|x|^2+|v|^2}\le\frac12.
\]
For \(|w|\le1\), Taylor's formula and comparability of \(Q\) along a
unit segment give \(|\delta_w^2Q|\le C Q|w|^2\). For \(|w|>1\),
\[
|\delta_w^2Q(z)|\le C Q(z)+C|w|^\gamma.
\]
Both stable integrals converge for every \(0<\sigma<2\).
Increment evenness is precisely what permits the second-difference
generator formula; source-receiver symmetry is not invoked.

The resulting generator bound is valid on the same FPR law. One can
derive the local martingale formula from compact smooth cutoffs and
phase exits, retaining the true overshooting value of \(Q\).
AHB2's maximal \(\beta\)-moment bounds \(\sup_{t\le T}Q(Z_t)^2\) in
expectation, so both the value and generator passages have the
required localized integrability. In particular this reasoning
does not assume \(E|V_t|<\infty\) when \(\sigma\le1\).

The upper drift bound
\[
a_t=\eta(t)+B\alpha a_Q(t,Z_t)\le bG_t
\]
then follows directly from \(Q\ge1\), \(G\ge\alpha Q\), and
\(\eta\le C_\eta\alpha\). The constant \(b\) is independent of
\(\alpha\) on the fixed strip, as claimed.

## 3. FPR17 supplies the exact continuous clock needed by the product formula

The source FPR17 states, on the selected limiting law,
\[
H-e=H_0-e(0)+M^H-K,\qquad
dK\ge(\lambda/4)A_\alpha(t,Z_t)\,dt,
\]
with continuous increasing \(K\). This is the limiting canonical
clock, not a deleted finite-annulus concavity compensator. The full
raw absolute curvature and all tails occur in its lower bound.

Since \(G_{-}\ge\alpha\), the clock
\(\mathcal A_t=\int_0^tG_{s-}^{-1}dK_s\) is finite on finite
horizons whenever \(K_t\) is finite. Its continuity is essential:
the integrating factor has no jump covariation with \(G\), and
\[
G_{s-}\,d\mathcal A_s=dK_s
\]
cancels the entire negative \(dK\) term exactly. Values \(G_s\) and
\(G_{s-}\) may be interchanged only in Lebesgue-time integrals,
where their difference is null. The candidate uses precisely this
convention.

Thus
\[
Y_t=e^{\mathcal A_t-bt}G_t
\]
is a nonnegative local supermartingale. Localizing both the
martingale and exponential factor and then applying conditional
Fatou proves that it is a true supermartingale. No exponential
uniform integrability has been assumed. Its initial expectation is
finite, so
\[
\alpha E e^{\mathcal A_T-bT}\le E Y_T\le EG_0
\]
gives NRH10. Multiplying the measure inequality for \(K\) by
\(G_{-}^{-1}>0\), and using the countable set of phase jumps only
inside a \(dt\) integral, yields NRH11 with the correct orientation.

Optional sampling for \(Y\) at \(S\le T\), followed by division by
the positive \(\mathcal F_S\)-measurable factor, gives NRH12.
The random height \(G_S\) remains on its right side. There is no
uniform conditional exponential estimate from every arbitrary
birth state.

## 4. The relative Gronwall statement retains the necessary error strength

For a pathwise inequality against the nonnegative continuous
Stieltjes clock \(\mathcal A\), the deterministic upper bound
\(R_0+N_T\le\delta\) gives
\(R_T\le\delta e^{\theta\mathcal A_T}\).
Concavity of \(x^\theta\), \(0<\theta<1\), and NRH10 imply the stated
expectation bound. With an \(L^p\) error bound, Hölder requires
\(\theta p/(p-1)\le1\), exactly as written.

A small correlated \(L^1\) error cannot in general be multiplied
by an exponential clock and still remain small. The candidate
explicitly preserves that limitation.

MOST_FRAGILE_STEP_RECONSTRUCTED: the exponential factor is justified
by the pointwise positive height and the continuity of the actual
canonical curvature clock. An expected range bound or a clock with
unaccounted predictable jumps would not give the displayed exact
cancellation. The inherited AHB3 and FPR17 inputs provide those two
features in the stated setting.

ISSUES: no material gap found. This is exponential integrability of
\(dK/G\) on one native common law, not of \(K/\alpha\), a coefficient
likelihood, or a density-ratio error. Applying it to a copied current
still requires an independently proved inequality with that exact
relative clock and a sufficiently strong error estimate.
