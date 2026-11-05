# Exact large-angle closure for the symmetric reset inequality

Version CT1, 2026-10-23. This auxiliary lemma proves the angular tails of KP6.3 for every ellipticity ratio. It does not prove the compact-angle inequality, construct the coupled process, or establish the target estimate. The written proof was checked by its author `partial_audit` and independently reconstructed by `counterexample_probe`; the frozen scope is recorded below.

## CT1 — Uniform negative tail for a fixed repaired cost profile

Let \(\sigma\in(0,2)\), \(0<\lambda\le\Lambda\), and let \(f>0\) be smooth with
\(f(z)=|z|\) for \(|z|\ge2M\), as in KP1. Define
\[
F_* =\sup_{|u|\le2M}f(u),\qquad f_0=f(0)>0,
\qquad c_0=2^\sigma/\sigma.
\]
There exist \(L_0\ge1\), depending only on \(\sigma,\Lambda/\lambda\), and
\[
Z=\max\{4M,2F_*,f_0e^{L_0}\},\qquad
\beta_0=\min\{1/2,\sigma/2,1/L_0\}>0,
\]
such that the sufficient upper bound \(\mathcal G_\beta\) in KP6.3 satisfies
\[
\mathcal G_\beta(z)
\le-\frac{c_0\lambda L_0}{4}\,
\beta |z|^{\beta-\sigma}
\quad\text{for } |z|\ge Z,\quad0<\beta\le\beta_0.
\tag{CT1.1}
\]
Only the reset choice \(a=z\) is needed in the infimum. In particular the constant is independent of all derivatives of the profile on its core.

### Positive residual second differences

Write \(\psi=f^\beta\) and suppose \(|z|\ge\max(4M,2F_*)\). For \(|w|\le|z|/2\), both \(z+w\) and \(z-w\) lie on the same exact linear tail of \(f\). Concavity of \(r^\beta\), \(0<\beta\le1/2\), gives \(\delta_w\psi(z)\le0\).

For any \(u\), if \(\psi(u)>\psi(z)=|z|^\beta\), then \(u\) cannot be in the profile core, since there \(f(u)\le F_*\le|z|/2\). Thus \(|u|>|z|\) and \(f(u)=|u|\). Consequently
\[
\begin{aligned}
(\delta_w\psi(z))_+
&\le(\psi(z+w)-\psi(z))_+
 +(\psi(z-w)-\psi(z))_+\\
&\le2\beta |z|^\beta
 \log(1+|w|/|z|)(1+|w|/|z|)^\beta.
\end{aligned}
\]
Here \(a^\beta-1\le\beta(\log a)a^\beta\) for \(a\ge1\). Using the vanishing positive part for \(|w|\le|z|/2\), and \(\beta\le\sigma/2\), yields
\[
\int_{\mathbb R}(\delta_w\psi(z))_+|w|^{-1-\sigma}dw
\le B_\sigma\beta |z|^{\beta-\sigma},
\tag{CT1.2}
\]
where the explicit finite choice
\[
B_\sigma=4\int_{1/2}^\infty
\log(1+t)(1+t)^{\sigma/2}t^{-1-\sigma}dt
\]
is independent of the core profile.

### Reset and choice of constants

Transport in KP6.3 vanishes exactly on the linear tail. Choosing \(a=z\) gives
\[
|z|^{-\sigma}\delta_z\psi(z)
=|z|^{\beta-\sigma}
\left[(f_0/|z|)^\beta+2^\beta-2\right].
\]
Although KP6.3 also permits synchronization, its minimum is always at most this particular reset value. Therefore
\[
\mathcal G_\beta(z)
\le |z|^{\beta-\sigma}
\left\{c_0\lambda\left[-(1-e^{-\beta L})+(2^\beta-1)\right]
+\frac{\Lambda-\lambda}{2}B_\sigma\beta\right\},
\quad L=\log(|z|/f_0).
\tag{CT1.3}
\]
Set \(A=\sqrt2\log2\), so \(2^\beta-1\le A\beta\) for \(0<\beta\le1/2\). Choose, for example,
\[
L_0=\max\left\{1,\,4\left[A+
\frac{(\Lambda-\lambda)B_\sigma}{2c_0\lambda}+1\right]\right\}.
\]
For \(L\ge L_0\) and \(0<\beta\le1/L_0\),
\[
1-e^{-\beta L}\ge1-e^{-\beta L_0}
\ge\tfrac12\beta L_0.
\]
Substitution in CT1.3 gives CT1.1, with room in the displayed choice of \(L_0\).

## Exact scope

After restoring kinetic homogeneity, this controls the cone
\(|V|\ge Z|X|^{1/(1+\sigma)}\) for the fixed cost of KP1. The remaining compact angular set \(|z|<Z\) can still be large, and the lemma provides no favorable sign there. In particular, the large tail cutoff may grow exponentially with \(\Lambda/\lambda\). Numerical checks on a smaller angular interval do not automatically cover the missing intermediate region.

The lemma is entirely at the algebraic generator-inequality level already specified in KP6. It does not resolve measurable selection, process construction, finite-time coupling, or boundary/forcing effects for the target PDE.

## CT2 — A tail criterion also covering the KP11 perturbation

**Status: CHECKED written extension, independently reviewed within the scope recorded below.** Exact linear tails are not necessary for this argument. Let a positive smooth profile satisfy, for fixed \(0<a_0\le A_0<\infty\),
\[
a_0(1+|z|)\le f(z)\le A_0(1+|z|).
\tag{CT2.1}
\]
Suppose there is \(R_0\ge1\) such that on \(|z|\ge R_0\),
\[
f(z)f''(z)\le\tfrac12(f'(z))^2,
\qquad z-z^2(\log f)'(z)\le0.
\tag{CT2.2}
\]
Then there exist \(Z<\infty\), \(\beta_0>0\), and \(c>0\), depending on \(\sigma,\lambda,\Lambda,a_0,A_0,R_0,f(0)\), such that
\[
\mathcal G_\beta(z)\le-c\beta f(z)^\beta|z|^{-\sigma}
\quad (|z|\ge Z,\ 0<\beta\le\beta_0).
\tag{CT2.3}
\]

Here \(\mathcal G_\beta\) is the same formal sufficient generator expression as KP6.3, evaluated with this profile. Its transport part is nonpositive by the second condition in CT2.2. The first condition implies
\[
(f^\beta)''=\beta f^{\beta-2}
\left[ff''+(\beta-1)(f')^2\right]\le0
\]
on each tail for \(0<\beta\le1/2\). Thus, when \(|z|\ge2R_0\), the positive second difference vanishes for \(|w|\le|z|/2\), just as before.

Put \(B=A_0/a_0\ge1\). On the complementary increment range, CT2.1 gives
\[
\frac{f(z\pm w)}{f(z)}
\le B\frac{1+|z\pm w|}{1+|z|}
\le B(1+|w|/|z|).
\]
Consequently, for \(0<\beta\le\min(1/2,\sigma/2)\),
\[
\int(\delta_w f^\beta(z))_+|w|^{-1-\sigma}dw
\le B_{\sigma,B}\beta f(z)^\beta|z|^{-\sigma},
\tag{CT2.4}
\]
where a finite permissible constant is
\[
B_{\sigma,B}=4B^{\min(1/2,\sigma/2)}
\int_{1/2}^\infty\log(B(1+t))(1+t)^{\sigma/2}t^{-1-\sigma}dt.
\]
The same reset \(a=z\) contributes at most
\[
c_0\lambda f(z)^\beta|z|^{-\sigma}
\left[-(1-e^{-\beta L})+((2B)^\beta-1)\right],
\quad L=\log(f(z)/f(0)),
\]
since \(f(2z)/f(z)\le2B\). For \(\beta\le1/2\),
\((2B)^\beta-1\le\beta\sqrt{2B}\log(2B)\). Choose
\[
L_0\ge\max\left\{1,
4\left[\sqrt{2B}\log(2B)
+\frac{(\Lambda-\lambda)B_{\sigma,B}}{2c_0\lambda}+1\right]\right\},
\]
then choose \(Z\ge\max(2R_0,f(0)e^{L_0}/a_0)\) and
\(\beta_0=\min(1/2,\sigma/2,1/L_0)\). The final estimate is the same as CT1, with \(c=c_0\lambda L_0/4\), proving CT2.3.

For the KP11 profile \(f(z)=f_{\rm base}(z)e^{C H_A(z)}\), with exact linear base tails and \(C\ge0\), CT2.1 holds for some positive comparability constants. On its tails,
\[
z-z^2(\log f)'=-Cz^2H_A'(z)\le0
\quad\text{once }(\sigma+1)z^2\ge A^2.
\]
Also \(f'(z)=\operatorname{sgn}(z)+O(|z|^{-1-\sigma})\) and \(f''(z)=O(|z|^{-2-\sigma})\), with constants depending on the fixed perturbation. Hence \(ff''/(f')^2\to0\) along both tails, and the first condition in CT2.2 holds beyond some finite radius. CT2 therefore supplies analytic far-tail closure for those perturbed profiles as well. As with CT1, no compact-angle sign follows.

## Independent review record

CANDIDATE_VERSION: Git blob `5426bc6150a279e320a46e0c9030cce2df4fd3bb` of this file, containing CT1 and CT2 before this review record was appended.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The separate `counterexample_probe` worker read and reconstructed the written proof with inherited target context, reporting its findings to the author on 2026-10-23. This is an independent written model review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: CT1–CT2's algebraic generator tail inequalities, residual bounds, uniform exponent ranges, reset constants, and KP11 hypothesis verification. No numerical compact-angle sign, process construction, coupling theorem, or target estimate was checked.

VERDICT: NO_GAP_FOUND.

MOST_FRAGILE_STEP_RECONSTRUCTED: Same-sign tail concavity removes the singular small-increment positive part. CT2's comparability bound controls the remaining positive second differences uniformly in the allowed exponents. The reset loss \(1-e^{-\beta L_0}\ge\beta L_0/2\) then dominates both growth terms with the displayed constants.

ISSUES: None identified in this exact scope. The compact-angle and target obligations remain unresolved.

SOURCE_AND_HYPOTHESIS_CHECKS: No external theorem is used; the review checked the explicit tail hypotheses and the admissible symmetric reset generator previously audited in KP6.

## CT3 — Exact-tail cone closure in every dimension

**Status: CHECKED written extension by the author, not covered by the CT1–CT2 review above.** Fix \(d\ge1\). Suppose \(F(X,V)\) is continuous, positive away from \((0,0)\), homogeneous under \((X,V)\mapsto(\ell^{1+\sigma}X,\ell V)\), and equals \(|V|\) whenever
\[
|V|\ge2M|X|^{1/(1+\sigma)}.
\]
Assume the differentiability needed to evaluate transport and velocity second differences away from the origin. Put \(r=|X|^{1/(1+\sigma)}\), and let
\[
F_* =\sup_{|X|=1,\ |V|\le2M}F(X,V)<\infty.
\]
Then there are \(Z<\infty\), \(\beta_0>0\), and \(c>0\), depending on the displayed profile constants and on \(d,\sigma,\lambda,\Lambda\), such that the symmetric-reset coupling generator applied to \(F^\beta\) is bounded above by
\[
-c\beta |V|^{\beta-\sigma}
\quad\text{whenever } |V|\ge Zr,
\quad0<\beta\le\beta_0,
\quad (X,V)\ne(0,0).
\tag{CT3.1}
\]
The claim concerns only this cone and the algebraic coupled generator.

Indeed the multidimensional overlap
\(q_a(w)=\lambda\min(|w|^{-d-\sigma},|w+a|^{-d-\sigma})\)
has mass
\[
R_a=\frac{2^{1+\sigma}c_{d,\sigma}\lambda}{\sigma}|a|^{-\sigma},
\quad c_{d,\sigma}=\int_{\mathbb R^{d-1}}(1+|y|^2)^{-(d+\sigma)/2}dy.
\tag{CT3.2}
\]
To verify this, scale and rotate \(a\) to the first unit vector. Split the overlap at \(w_1=-1/2\), reflect one half onto the other, translate \(z=w+e_1\), and integrate the transverse variables on \(z_1\ge1/2\). The result is
\(2c_{d,\sigma}\int_{1/2}^\infty z_1^{-1-\sigma}dz_1\), proving CT3.2.

The two branches \((w,w+a)\) with density \(q_a/2\) and \((w,w-a)\) with density \(q_{-a}/2\) remove the same even marginal \((q_a+q_{-a})/2\le\lambda|w|^{-d-\sigma}\), exactly as in KP6. Synchronize the remaining common intensity. The only unmatched intensity is \(|K_1-K_2|\le(\Lambda-\lambda)|w|^{-d-\sigma}\), and it is even. Thus the upper bound is the vector version of KP6.3, with controlled term \((R_a/2)\delta_a[F(X,\cdot)^\beta](V)\).

Suppose \(|V|\ge\max(4M,2F_*)r\). Transport vanishes because the cost equals \(|V|^\beta\) on a neighborhood of this base point. If \(|w|\le|V|/2\), both shifted velocities remain in the exact tail. Although radial powers in \(d>1\) need not be concave in transverse directions, their Hessians satisfy
\[
\|D^2(|U|^\beta)\|\le C_d\beta|V|^{\beta-2}
\quad\text{when } |U-V|\le|V|/2,
\quad 0<\beta\le1/2.
\]
Integration of the resulting \(C_d\beta|V|^{\beta-2}|w|^2\) bound over the small-increment ball gives \(C_{d,\sigma}\beta|V|^{\beta-\sigma}\). On \(|w|>|V|/2\), any value exceeding the base cost must lie outside the profile core, since homogeneity bounds the core by \(F_*r\le|V|/2\). The same logarithmic power estimate as CT1, followed by polar integration, therefore gives
\[
\int_{\mathbb R^d}
\big(\delta_w[F(X,\cdot)^\beta](V)\big)_+
|w|^{-d-\sigma}dw
\le B_{d,\sigma}\beta|V|^{\beta-\sigma}
\tag{CT3.3}
\]
uniformly for \(0<\beta\le\min(1/2,\sigma/2)\).

Choose the vector reset \(a=V\). Since \(F(X,0)\le F_*r\), its contribution is at most
\[
\frac{2^\sigma c_{d,\sigma}\lambda}{\sigma}|V|^{\beta-\sigma}
\left[(F_*r/|V|)^\beta+2^\beta-2\right].
\]
For \(r>0\), choose \(L_0\) and \(\beta_0\) exactly as in CT1, replacing \(c_0\) by \(2^\sigma c_{d,\sigma}/\sigma\) and \(B_\sigma\) by \(B_{d,\sigma}\), and take \(Z\ge\max(4M,2F_*,F_*e^{L_0})\). This proves CT3.1. If \(X=0\), then \(F(0,0)=0\) by continuity and homogeneity; the reset bracket is simply \(2^\beta-2\). The same small exponent choice, or a further decrease depending only on the displayed constants, gives CT3.1 there as well.

No higher-dimensional compact-angle coupling inequality is obtained. The one-dimensional asymmetric constructions are not used in this extension.
