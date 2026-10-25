# Whole-note audit: near-extremal solution occupation overlap

CANDIDATE_VERSION: `extremal_solution_occupation_overlap_20261025b.md`, Git blob `c3d92dee15210f3f721dec7048e7e074bab3b765`, SHA-256 `60a3e950d8193780b5c0f087ef5edebe4cbd1ea776624c1a86afb87f8eda0d80`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate whole-note reconstruction by `/root/extremal_profiles/audit_profile_numerics`, requested by `/root`. The complete frozen ESO candidate, the exact target in `checkpoint.md`, and the complete LTB candidate/audit were read. The drift, stopping, energy, variance and measure-overlap calculations below were independently reconstructed. Only this audit was written. This is additional mathematical scrutiny, not formal verification.

EXISTING-SOURCE PROVENANCE: the author reports antecedents in RV3 of `relative_variance.md`, the energy/receiving-hazard arguments of `causal_dynamic_gap_energy_20261025.md`, and FCU1–FCU2's bounded-transport contact/fiber upgrade. Those three files were not materialized for this review, so their contents and hashes are not independently certified here. ESO is audited as a precise solution-specific overlap synthesis, without claiming a new underlying energy mechanism.

SCOPE_CHECKED_AND_NOT_CHECKED: ESO1–ESO4, conditional on the explicitly assumed actual comparison law, bounded-test stopped Dynkin formulas and bounded receiving representative. The algebra and stable-kernel comparison work in every dimension. LTB supplies a concrete scalar approximating-law interface with changed structural ellipticity constants; this audit does not construct a raw measurable infinite-activity law in every dimension. No lower overlap bound, uniform fiber oscillation, or full-target regularity conclusion is established.

VERDICT: **NO_GAP_FOUND** within this stated conditional scope. Two interface clarifications below should accompany any broader use; neither changes the quantitative proof.

## 1. Backward drift, square identity and stopping

The target equation is \(f_t+v\cdot\nabla_xf=Lf+h\). A comparison path with physical time (t_0-r\) and \(X'_r=-V_r\) has generator \(-\partial_t-v\cdot\nabla_x+L_a\), hence

\[
G_af=-h+(L_a-L)f=b_f.
\]

The sign is correct. Reversing LTB's physical transport leaves its finite-event construction intact; the additive kinetic density proof replaces \(\eta+r\xi\) by \(\eta-r\xi\), with the same norm-equivalence bound. Its compact classical-test consistency and fixed-approximation source occupation absolute continuity remain available in the scalar setting.

For every compensated/truncated jump operator, expanding the square cancels the first-order compensation and yields

\[
G_a(f^2)-2fG_af
=\int|f(t,x,v+w)-f(t,x,v)|^2K_a(t,x,v,w)\,dw.
\]

Increment evenness is unnecessary for this identity. Local (C^1\) velocity regularity controls the squared difference by (C|w|^2\). Integrability then uses the usual Lévy second-moment/tail integrability, in particular the upper stable bound available for LTB. It does not follow from a lower stable bound alone. The later quantitative estimates require only the finite Dynkin/energy identities and the stated lower bound.

The candidate expressly assumes stopped Dynkin formulas for (f,f^2\), with actual bounded receiving values at an exit jump. This is important: qualitative occupation absolute continuity alone is not a theorem about the distribution at an arbitrary stopping time. For application with merely essential exterior bounds, one must retain the actual-law representative argument. On compact classical source neighborhoods, continuous source values obey their essential bounds; exceptional exterior landing values can be excluded by the jump compensator/receiving-density argument. Alternatively the stated interface already assumes a bounded receiving representative. The audit does not replace this with an unsupported stopping-terminal absolute-continuity assertion.

## 2. Near-extremum energy bounds

At (r\wedge\tau\), Dynkin and \(|b_f|\le\eta\) give

\[
\mathbb E(1-f_+(Z_{r\wedge\tau}))\le\epsilon+\eta r,
\qquad
\mathbb Ef_-(Z_{r\wedge\tau})\le\epsilon+\eta r.
\]

Here the subscripts distinguish the two paths, not two different solution functions. Applying the square identity at their bounded terminal times gives

\[
\mathbb E\int_0^{\tau_+}\Gamma_af\,dr
\le1-f_+^2+2\eta T\le2\epsilon+2\eta T,
\]

and

\[
\mathbb E\int_0^{\tau_-}\Gamma_af\,dr
\le\mathbb Ef(Z_{\tau_-})+2\eta T
\le\epsilon+3\eta T.
\]

The low-path step uses (f^2\le f\), drops the nonpositive initial-square term, and then uses stopped Dynkin for (f\). All constants and signs in ESO2 are correct. Different stops and different approximating kernels are permissible if their residual drift and lower-bound constants have common bounds. This does not make an uncontrolled modified kernel a comparison law for the PDE.

## 3. From energy to occupied-fiber averages

Let \(K_*=\lambda_a(R+r)^{-d-\sigma}|B_r|>0\). For \(|v|\le R\) and (u\in B_r\), \(|u-v|\le R+r\). Lower ellipticity followed by the exact variance decomposition therefore gives

\[
\Gamma_af(t,x,v)\ge K_*[W(t,x)+|a(t,x)-f(t,x,v)|^2].
\]

The diagonal (u=v\) has no effect on the Lebesgue integral. This calculation uses neither a source-velocity density nor a comparison of kernels at different base points.

Put (H_*=\epsilon+\eta T\). Summing the two energy bounds gives at most (5H_*\), so

\[
\int W\,d(\nu_++\nu_-)
+\int|a-f|^2\,d(\mu_++\mu_-)
\le5H_*/K_*.
\]

The occupation deficit estimate also follows for different stopping rules. Indeed,
\(1_{\{r<\tau\}}(1-f(Z_r))^2\le1_{\{r<\tau\}}(1-f(Z_r))\), and its expectation is bounded by the expectation of the nonnegative stopped deficit at (r\wedge\tau\). Integration from zero to (T\) gives the stated bound (TH_*\); the low path is identical with (f^2\le f\).

Consequently the left side of ESO3.3 is at most

\[
\bigl(10/K_*+4T\bigr)H_*.
\]

This verifies that its constant can depend only on (d,\sigma,\lambda_a,R,r\), apart from the displayed (1+T\). It is a weighted Lebesgue-fiber conclusion, not uniform fiber oscillation or information at a selected crossing time.

## 4. Common measure and conditional oscillation interface

With \(\rho=\nu_++\nu_-\), the Radon–Nikodym derivatives (p,q\) exist even for singular occupation measures. Completing the square gives

\[
p(1-a)^2+qa^2
=(p+q)\left(a-\frac{p}{p+q}\right)^2+\frac{pq}{p+q}
\ge\tfrac12\min(p,q).
\]

The zero-denominator convention is harmless. Thus an explicit valid common-mass bound is

\[
\|\nu_+\wedge\nu_-\|
\le(20/K_*+8T)(\epsilon+\eta T),
\]

which has ESO4.2's claimed form. Neither density replacement nor coupling of the two paths is used. If \(\epsilon=\eta=0\), their common part vanishes, equivalently the finite projected measures are mutually singular.

A lower bound (c_*>0\) would contradict this estimate when each of \(\epsilon\) and \(\eta T\) is smaller than \(c_*/[2C(1+T)]\). That is the correct conditional oscillation-reduction implication. The lower bound is not proved by this calculation. Small total stopping mass, singular supports or weakly close but disjoint measures remain possible unless separately excluded.

ISSUES_AND_LIMITS: no material gap found. Preserve the Lévy-integrability qualification, the bounded receiving/stopped-Dynkin interface, the changed approximating ellipticity constants, and the distinction between all-dimensional conditional algebra and the available scalar actual-law construction. Weak convergence, path continuity and occupation-weighted flatness alone do not supply the missing positive common mass or the uniform-fiber hypothesis of the cited rigidity lemma.

## Final-version freshness revalidation

Final candidate: Git blob `703ee5648a5b10bf8878f76bc713ce770a99260a`, SHA-256 `3a6a7d81e65218d6cdbe0b2ddb8bdadd7d011490c0776232ab430cfe52b1c2ff`.

The author appended one provenance/interface section. The reviewer read it completely and verified an exact append-only change: removing the appendix and restoring the original terminal newline recovers Git blob `c3d92dee15210f3f721dec7048e7e074bab3b765`. All ESO1–ESO4 statements and proof bytes are therefore unchanged.

The appendix accurately distinguishes the prior energy/fiber mechanisms from ESO's synthesis, specifies the Lévy-integrability input to the square energy, and explicitly avoids inferring arbitrary-stopping terminal absolute continuity from occupation absolute continuity. These are the qualifications already retained in this audit. **NO_GAP_FOUND** covers the final candidate at the stated conditional scope; the positive projected-overlap premise remains unproved.
