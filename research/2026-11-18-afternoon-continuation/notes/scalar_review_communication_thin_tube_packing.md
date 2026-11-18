# Independent audit of quantitative jump-escape tubes

**SC-TGE30-A2, 18 November 2026.**
Verdict: **NO_GAP_FOUND** for the scalar and all-dimensional tube theorems,
the predictable live-source extension, and the stated conditional
covariance/PWI consequence, with the observation-region convention
made explicit below.

Audited exact source:
[communication_quantitative_jump_escape_tubes_and_covariance.md](communication_quantitative_jump_escape_tubes_and_covariance.md),
TGE30 v1, blob
\(\mathtt{7c89f9a193acda45b5f6fcdb7a6a1d0f3f5fd4ea}\), and the revised
TGE30 v2, blob
\(\mathtt{8df689d6506d6a3af9e0d34f9d4d87c1bf14427e}\).
The complete frozen v1 note was read. An exact-text comparison verified
that v2 changes only its version label, adds a version-lineage paragraph,
and makes the restriction \(E\subset K\) explicit before (22).
Its mathematical proof and numerical estimates are unchanged. The reviewer independently
reconstructed the packing and compensated-source estimates from the
actual law, rather than relying on the source's displayed conclusion.

## 1. Scalar margin arithmetic

A sender has \(|V_{T-}-b_0|\le\varepsilon\), and its real mark has size
\(r\ge8\varepsilon\). On the genuine future event
\(\sup_{u\le h(r)}|V_{T+u}-V_T|\le r/8\),
\[
 |V_{T+u}-b_0|\ge r-\varepsilon-r/8\ge3r/4.
\]
The displacement from the characteristic of \(b_0\) is at most
\((\varepsilon+r+r/8)h(r)\le2rh(r)\).
The declared material modulus changes \(b\) by at most \(r/2\);
therefore every future velocity and left limit at a base point in \(K\)
has distance at least \(r/4\ge2\varepsilon\) from the graph.

This excludes every later actual eligible sender, not merely those
with positive live weight or the same jump scale. Successful intervals
are consequently disjoint across radii. It also excludes the full-law
ordinary good-tube occupation on their union. No monokinetic
disintegration or exceptional-mark trace is assumed in this version.

## 2. The global subtraction and live-weight upper bound

Let \(U\) be the union of all successful intervals counted in the
unweighted good-sender experiment. Pathwise,
\[
 U\subset\{t:(t,X_t)\in K^\eta\},\qquad
 U\cap G=\varnothing,
\]
up to endpoints, where
\[
 G=\{t:(t,X_t)\in K,\ |V_t-b(t,X_t)|\le\varepsilon\}.
\]
The velocity bound on each successful interval is at most \(M+2\), so
\(\eta=(M+3)h_*(R)\) is sufficient. Since \(G\) is itself contained in
the neighborhood time set,
\[
 |U|\le \int1_{K^\eta}(t,X_t)\,dt-|G|.
\]
For predictable \(0\le J\le1\), the weighted sum of successful interval
lengths is bounded by the unweighted \(|U|\). Hence the source's
subtraction of the **full-law** good-tube mass is correct and stronger
than subtracting only the live mass.

After conditioning at each real mark, the original quiet probability
is at least \(3/4\). The future event is removed before compensation.
The remaining predictable source has lower radial rate
\(2\lambda r^{-1-\sigma}dr\), proving
\[
 \tfrac32\lambda\,g_\varepsilon^J(K)
    D_h(8\varepsilon,R)
 \le \rho(K^\eta)-g_\varepsilon(K).
\]
Because \(g_\varepsilon(K)\ge g_\varepsilon^J(K)\), the denominator
\(1+\tfrac32\lambda D_h\) follows with the claimed sign and normalization.

The source counts only finitely many marks for fixed
\(\varepsilon>0\), so the conditioning step has no infinite-sum
obligation at that stage. The original conservative future remains
available even if \(J\) is a genuine pre-exit gate.

## 3. Affine-plane arithmetic

At an off-plane sender, orthogonal projection
\(\bar v=v_--e\,n(z)\) has
\(|\bar v-v_-|\le\varepsilon\) and
\(\bar v\in{\cal H}_z\cap B_{M+1}\).
This is the required source velocity in the enlarged material modulus.

For the true cone mark
\(|n(z)\cdot w|\ge r/2\), \(r\ge32\varepsilon\), the quiet future has
normal distance from the old plane at least
\[
 r/2-\varepsilon-r/8\ge11r/32.
\]
The declared plane-field change costs at most \(r/4\), leaving
\(3r/32\ge3\varepsilon\). Thus the full ordinary plane-tube occupation,
without a velocity cutoff, is excluded on each successful interval.
The interval velocity is bounded by \(M+2\), so the larger weight
\(M+3\) in the normal-field modulus is sufficient.

The angular cone measure is exactly the constant \(\kappa_d>0\)
declared in the source, and the lower weighted intensity is
\(\lambda\kappa_d D_h\). The resulting coefficient \(3/4\) is therefore
correct. The source mass retains the cutoff \(M\), whereas the upper
subtracted plane-tube mass may be the full law. This asymmetry is valid.

## 4. Covariance-tail and compensated-integrability consequence

On the smallest-eigenvalue set
\(\{\lambda_{\min}(\Sigma)\le\zeta\}\), conditional Chebyshev at
\(\varepsilon=\sqrt{2\zeta}\) puts at least half the live conditional
mass into its actual covariance plane tube.

Restricting only the predictable sending gate to this Borel set is
legitimate. The plane modulus remains the assumed one on all of \(K\);
there is no new geometric hypothesis on an irregular eigenvalue level
set. The tube theorem gives the source's bound (21).

For positive semidefinite \(\Sigma\),
\(\det\Sigma\ge\lambda_{\min}(\Sigma)^d\), so
\(\det\Sigma\le\kappa\) implies
\(\lambda_{\min}(\Sigma)\le\kappa^{1/d}\). The claimed determinant-tail
modulus follows. PWI then applies when the additional finite,
uniform moment-current divergence bound is present, as explicitly
required in the source. It is not available for an arbitrary
predictable gate merely because that gate lies between zero and one.

**Observation-region convention:** the Borel set \(E\) in source
equations (22)--(23) must be a subset of the observation region \(K\)
(or another region on which the same uniform geometric and determinant
hypotheses hold). The preceding assumptions do not establish a
whole-spacetime tail outside \(K\). TGE30 v2 now states \(E\subset K\) explicitly before (22), resolving
this wording point without altering the intended local conclusion.

For the critical logarithmic tail, choosing
\(\kappa=|E|^{1/2}\) gives the displayed reciprocal-logarithmic uniform
integrability modulus: the remaining term
\(|E|^{1/[2(d+1)]}\) is smaller than a constant times
\(1/\log(e/|E|)\) for sufficiently small \(|E|\).

## 5. Scope of the audited result

TGE30 gives a quantitative original-law estimate around every
prescribed field satisfying its declared material modulus. Its
conditional covariance application assumes that the *actual*
conditional covariance plane fields have this modulus uniformly.
Neither PSH/PWI nor NGB proves that premise for arbitrary measurable
stable-comparable rows. The audit finds no replacement of the original
law and no hidden future-conditioned compensator, but does not remove
this unresolved geometric premise.
