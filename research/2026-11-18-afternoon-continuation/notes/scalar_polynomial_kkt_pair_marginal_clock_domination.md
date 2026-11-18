# KPM30 — Exact posterior-pair marginal domination for the polynomial KKT geometry

Date: 2026-11-18 UTC. Author: /root/repository_identity.
Status: exact positive-measure identities and native-clock domination; no mixed-current or Hölder conclusion.

Inputs: EXF30 `6fe0555e0dee5c89d2d8d5bba56a63417317ba65`, TPG30 `8c71fd220d143c1c69d4d6821e0a279fa8c14284`, and BGS30 v2 `3731817f0b410dea1d7c3945bef981f0535c2523`. This extends the raw-risk pair-marginal interface in FDI30 `977b5938228944b1e44f5541c70f5695bb578180`; it does not extend FDI's opposite-color deficit inequality to arbitrary slot pairs.

## 1. The actual KKT posteriors

Fix a physical time and an output \(y\). Let the slot weights be
\[
\alpha_*=1-2p,\qquad \alpha_0=\alpha_1=p,\qquad
0<p\le1/3.
\]
Use the actual positive input measures, with \(\mu_*=\mu_0+\mu_1\), and a positive common observation \(G\). Let the decision profiles be positive polynomials of degrees \(1,\ldots,m\), with
\[
D_b(h)=m^{-1}\partial_{\log b}L_b(h).
\]
At the actual constrained minimizer \(b_*^{\alpha_*}b_0^pb_1^p=1\), put
\[
\sigma_s(dz,dh)=G(y-z)D_{b_s}(h)\,\mu_s(dz,dh),
\qquad \sigma_s(1)=K>0,
\qquad \pi_s=\sigma_s/K .
\]
Thus every \(\pi_s\) is a probability measure. The index \(s\) runs through the three slots.

As in EXF,
\[
\eta_s=\partial_{\log b}\log\!\int GD_b\,d\mu_s
\in[1,m],\qquad
Z=\sum_s\alpha_s/\eta_s,\qquad
\beta_s=\frac{\alpha_s/\eta_s}{Z}.
\]
The \(\alpha_s\) are the actual envelope weights; the \(\beta_s\) are different normalized KKT weights.

Define the positive ordered-pair measures
\[
\Pi_{st}=mKZ\,\beta_s\beta_t\,\pi_s\otimes\pi_t.
\tag{1}
\]
They use the actual observed profile posteriors, not an independent replacement of a native law.

## 2. Exact marginal identity and work bound

Summing the first marginal of (1) over \(t\) gives
\[
\sum_t(\operatorname{pr}_1)_\#\Pi_{st}
=mKZ\beta_s\pi_s
=\frac{m\alpha_s}{\eta_s}\sigma_s.
\tag{2}
\]
Consequently, for arbitrary nonnegative measurable slot functions \(C_s\),
\[
\begin{aligned}
\sum_{s,t}\int[C_s(z,h)+C_t(z',h')]\,d\Pi_{st}
&=2m\sum_s\frac{\alpha_s}{\eta_s}
       \int GD_{b_s}(h)C_s(z,h)\,d\mu_s\\
&\le2m\sum_s\alpha_s
       \int GD_{b_s}(h)C_s(z,h)\,d\mu_s .
\end{aligned}
\tag{3}
\]
This remains valid for nonnegative extended integrals, by monotone convergence. It is an identity before the last inequality and introduces no conditional-density or foreign-occupation assumption.

For example, if \(g_s\) is the posterior mean of a latent observation score \(S_s\), then the exact Fisher form is
\[
mKZ\operatorname{Var}_\beta(g_s)
=\frac12mKZ\sum_{s,t}\beta_s\beta_t|g_s-g_t|^2
\le\frac12\sum_{s,t}\int|S_s-S_t'|^2\,d\Pi_{st}.
\tag{4}
\]
The final inequality is Jensen on each actual product posterior. It is an upper representation of the frozen Fisher form, not a native coercive estimate.

## 3. The TPG height clock dominates the profile marginal

For the scaled TPG loss at a live height \(H<g\), write \(h=H/g\), \(u=h_-\), and
\[
L_b(h)=(1-h)_+^\ell[(b+u)^m-u^m].
\]
Its exact logarithmic decision profile is particularly simple:
\[
D_b(h)=b(1-h)_+^\ell(b+u)^{m-1}.
\tag{5}
\]
Because the coefficients of \(L_b=\sum_{k=1}^m c_k(h)b^k\) are nonnegative and nonincreasing in height,
\[
D_b=\sum_{k=1}^m\frac{k}{m}c_kb^k\le L_b,
\qquad
-\partial_H D_b\le-\partial_H L_b
\tag{6}
\]
with consistent one-sided derivatives at zero. The taper also gives
\[
-\partial_H D_b
\ge\frac{\ell}{g-H}D_b,
\qquad
-\partial_H L_b
\ge\frac{\ell}{g-H}D_b.
\tag{7}
\]
For \(H<0\), differentiating the remaining factor in (5) only adds a positive term to the negative derivative. For \(0\le H<g\), (7) is an equality for \(D_b\).

Thus if \(Q_s\ge0\) is any proposed native work density, use
\(C_s=\ell Q_s/(g-H)\) in (3). One obtains
\[
\sum_{s,t}\int\left[
\frac{\ell Q_s}{g-H}+\frac{\ell Q_t'}{g-H'}
\right]d\Pi_{st}
\le
2m\sum_s\alpha_s\int
G[-\partial_H L_{b_s}]Q_s\,d\mu_s.
\tag{8}
\]
When \(Q_s\) is the actual curvature/fold clock density, the right side is exactly controlled by its positive envelope first variation in BGS, up to the explicit factor \(2m\). An arbitrary output-dependent score may not be substituted for \(Q_s\) unless it is genuinely bounded by that same native clock.

## 4. What star dominance does and does not provide

The positive profile \(D_b\) is increasing in \(b\). Since the star profile is the sum of the two colored profiles at a COMMON root,
\[
b_*\le b_0,\qquad b_*\le b_1.
\tag{9}
\]
Indeed, \(b_*>b_i\) would make the color-\(i\) contribution to the star profile larger than \(K\), contradicting the star KKT identity.

Retain the original color on the star latent space. Then
\[
\sigma_*|_{\{I=i\}}\le\sigma_i
\quad\text{as positive measures},
\qquad
\pi_*\le\pi_0+\pi_1.
\tag{10}
\]
There is generally NO equality in (10): the roots differ and so do the posterior height biases.

Expanding a star-color pair using (10) creates both opposite-color and same-color pairs. Only the opposite-color pairs directly carry FDI's deficit
\[
\text{modulus cost}-[W(z_1)-W(z_0)]\ge0
\]
with the corresponding sum of raw own-height increments. Same-color pairs and changes of height bias between \(b_*\) and \(b_i\) require separate treatment. They cannot be silently assigned that deficit.

For a genuine opposite-color part of a star-color pair, its scalar mass coefficient is at most
\[
mKZ\beta_i\beta_*
\le \frac{mp}{\eta_i}K,
\]
so the expected minority factor is retained. This observation does not remove the other pair components or establish a complete finite-mark inequality.

## 5. Precise use-point

Equations (2)--(8) supply a legal way to charge a proposed conditional-pair work term to the SAME actual native clock. The work, posterior biases, factors \(m,\ell\), and the distinction between actual slot weights and KKT probabilities are all explicit.

The remaining problem is the actual signed finite-mark comparison, including the same-color/star terms and the genuine quadratic or Fenchel reserve that is spent. This note provides a measure interface for that calculation, not the calculation itself.
