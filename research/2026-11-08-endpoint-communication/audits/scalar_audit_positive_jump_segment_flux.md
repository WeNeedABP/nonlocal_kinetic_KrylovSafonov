# Independent audit of the exact segment flux and its intermediate-scale obstruction

Date: 2026-11-09. Auditor: /root/scalar_endpoint.

CANDIDATES:
- JSF, notes/exact_positive_jump_segment_flux.md, e0188708ab2e323db9494e2faa0de5e1eea961cf.
- JSC, notes/exact_segment_flux_intermediate_annulus_obstruction.md, 5ec25bbabded9a73d42273518819bc6a8b959bb0.

VERDICT: **NO_GAP_FOUND in JSF1--12, in JSF13 for bounded or explicitly integrable signed perturbations, and in JSC's stated actual-law method obstruction.**

There is one scope clarification: an arbitrary signed function with compact velocity support and finite annular mark support need not be integrable against \(\mu(dz)\nu(dw)\). JSF13 is reviewed with bounded \(H\), or equivalently with the finite signed-measure integrability needed to define its tensor. Every KJN/JSC perturbation satisfies the stronger bound \(|H_j|\le1\), so this clarification does not affect any application or the claimed obstruction.

This is independent written scrutiny, not formal verification. No conclusion about the unrestricted Hölder target or a uniform kinetic Krylov estimate is approved.

## 1. Exact sources reviewed

Both complete candidates were read and their frozen hashes checked. The following historical sources were also read completely:

- KJN, krylov_jump_actual_forward_null_telescope_obstruction.md, 0bc93e4f9a16932038df04ae60c83b05b8ee289b;
- its matching independent audit, kjn_independent_audit.md, ea53636ea4e49d89c3772739d035d1e7b4b12017;
- FPT, fractional_potential_transport_commutator_20261025c.md, 06c02f6c45b7c0cd3fc7e674243c5ff4596d70cc.

The KJN audit was retrieved at the pinned repository base and hash-verified before exact local materialization. The new claims below are reconstructed directly. No external local-diffusion theorem is invoked.

## 2. Measure construction, distributional identity, and the full tail

For fixed \(R<\infty\), the trace mass of the positive tensor is bounded by
\[
 \Lambda\,\mu(\mathbb R^{2d})
 \int_{|w|\le R}\!\int_0^1(1-\vartheta)|w|^2
                       \,d\vartheta\,\nu(dw)
 =\frac{\Lambda |S^{d-1}|}{2(2-\sigma)}
                 R^{2-\sigma}\mu(\mathbb R^{2d}).
\]
This proves finiteness without a density or moment hypothesis on \(\mu\). Off-diagonal signed entries have finite variation controlled by the trace. All positive constructions therefore use Tonelli legitimately.

Taylor's integral formula is
\[
 \varphi(v+w)-\varphi(v)-w\cdot\nabla_v\varphi(v)
 =\int_0^1(1-\vartheta)
       (w\otimes w):D_v^2\varphi(v+\vartheta w)\,d\vartheta.
\]
There is no missing factor \(1/2\); its role is already the integral of
\(1-\vartheta\). Integration against the original incoming row gives precisely
\[
 \langle L_{\le R}^*\mu,\varphi\rangle
        =\langle J_R,D_v^2\varphi\rangle.
\]
The compensated core Taylor remainder is absolutely integrable. Increment evenness identifies it with the original symmetric principal value. It does not require source--receiver symmetry.

The tail uses the genuine finite-rate operator on \(|w|>R\). Its gain and loss measures each have mass at most
\(\Lambda |S^{d-1}|R^{-\sigma}\mu(\mathbb R^{2d})/\sigma\).
Thus the displayed total-variation estimate is correct. At orders where an isolated uncompensated first moment diverges, one may first use symmetric finite annuli: their linear terms are exactly zero, and the bounded gain-minus-loss integral has an absolutely convergent infinite-tail limit. No divergent linear tail is being assigned a value by itself.

The matrix mass calculation uses
\(\int_{S^{d-1}}\omega\otimes\omega\,d\omega=(|S^{d-1}|/d)I\).
This gives JSF5 and its exact constant. Monotonicity in \(R\) follows from adding positive segment measures.

For \(d=1\), disintegrate
\(\mu(dx,du)=m(dx)\mu_x(du)\) over the position marginal. Changing variables
\(v=u+\vartheta w\), for each \(\vartheta>0\), gives the density factor
\[
 |w|^{1-\sigma}\,\frac{1}{\vartheta}
   =|v-u|^{1-\sigma}\vartheta^{\sigma-2}.
\]
The cutoff \(R\) corresponds to \(|v-u|/\vartheta\le R\). Its increasing full-tail limit is exactly JSF6. When \(1<\sigma<2\),
\[
 \int_0^1(1-\vartheta)\vartheta^{\sigma-2}\,d\vartheta
                  =\frac1{\sigma(\sigma-1)}.
\]
For every compact velocity interval \(K\),
\[
 \sup_u\int_K |v-u|^{1-\sigma}\,dv<\infty.
\]
Consequently the full flux is locally finite relative to \(m(dx)\,dv\), including when \(\mu_x\) has atoms. The singular diagonal is only an almost-everywhere density issue. Against a compact smooth phase test, positive and negative parts of its bounded second derivative can be integrated against this locally finite limit. This justifies the monotone-limit distributional identity JSF8.

Equivalently, above order one the full Taylor remainder has a uniform integrable large-mark bound
\(2\|\varphi\|_\infty+|w|\|\nabla_v\varphi\|_\infty\).
Either argument retains the original full tail. For \(\sigma\le1\), the positive \(\vartheta\)-weight is not integrable at zero; the note correctly declines to construct such a full positive tensor.

The Gaussian-width example for the quotient is also correct:
\(J_\infty(0)\asymp\varepsilon^{1-\sigma}\) and
\(\mu(0)\asymp\varepsilon^{-1}\), so
\(J_\infty(0)/\mu(0)\asymp\varepsilon^{2-\sigma}\).
The polynomial flux tail divided by the Gaussian density is unbounded. No structural local diffusion coefficient follows.

## 3. The translation-perspective lemma, including its coefficient

For any nonzero finite positive \(\mu\), \(P=\mu*g_\Sigma\) is smooth and strictly positive. Gaussian damping makes every pointwise posterior moment used in the Hessian finite even if \(\mu\) has no moment. With covariance \(2\Sigma\),
\[
 D^2\log P=-\tfrac12\Sigma^{-1}
                +\hbox{a positive semidefinite posterior covariance}.
\]
Also \(P\) is bounded and integrable, so \(\int P^p<\infty\) for \(p>1\).

Let \(\beta=2-p\). The two lower Taylor inequalities for \(\log P\) give
\[
 \log P(u)-\log P(u+a)
     \le-a\cdot\nabla\log P(u)+\tfrac14 a^\top\Sigma^{-1}a
\]
and, with \(b=-\beta a/p\),
\[
 P(u)^p e^{-\beta a\cdot\nabla\log P(u)}
   \le P(u+b)^p
          e^{\,\beta^2 a^\top\Sigma^{-1}a/(4p)}.
\]
Translation preserves the integral. The two exponents add to
\[
 \frac{\beta}{4}+\frac{\beta^2}{4p}
      =\frac{\beta}{2p},
\]
because \(p+\beta=2\). This reconstructs JSF10 exactly.

As a check on sharp normalization, take \(\mu\) to be a point mass, so \(P\) itself is a Gaussian of covariance \(2\Sigma\). Completing the square gives equality in JSF10. The coefficient is therefore not merely a loose consequence of a density-ratio estimate.

## 4. Observed coercivity and the same-entropy potential

For \(a=(0,\vartheta w)\), the exact Gaussian pairing is
\[
 \tfrac12[g_\Sigma(z-a)+g_\Sigma(z+a)]
  =g_\Sigma(z)e^{-a^\top\Sigma^{-1}a/4}
       \cosh(z^\top\Sigma^{-1}a/2).
\]
The \(\cosh\) factor is at least one. Lower ellipticity is applied before this symmetric pairing, so the original state-dependent \(k\) creates no residual sign. Since
\(a^\top\Sigma^{-1}a\le R^2\|(\Sigma^{-1})_{vv}\|_{\rm op}\),
the angular and \(\vartheta\) integrals give exactly JSF11.

For the upper estimate, positivity implies
\(\|Q_R\|_F\le\operatorname{tr}Q_R\).
After bounding \(k\) by \(\Lambda\), the trace is a positive average of the translated \(P\)'s with total weight
\[
 C_R=\frac{|S^{d-1}|}{2(2-\sigma)}R^{2-\sigma}.
\]
Jensen for the square, followed by Tonelli and JSF10, proves JSF12. Its normalization
\(R^{2\sigma-4}C_R^2\) is independent of \(R\). No pointwise comparison of a shifted Gaussian mixture to \(P\) is used.

For completeness, if \(\beta=2-p\in(0,1)\), the Hessian quadratic form of
\(F(r,Q)=\|Q\|_F^2r^{-\beta}\) is
\[
 2r^{-\beta}\|dQ-\beta Q\,dr/r\|_F^2
 +\beta(1-\beta)r^{-\beta-2}\|Q\|_F^2(dr)^2\ge0.
\]
This proves the needed convexity for matrices as well as scalars. At a fixed core radius, both \(P\) and \(Q_R\) undergo the same further Gaussian convolution, so integrated convexity gives amplitude monotonicity. The argument does not compare different core radii.

## 5. Scalar null tensors and the exact JSC partial-annulus mode

For an integrable signed perturbation supported in a fixed velocity compact and a finite mark annulus, the corresponding segment tensor is a finite signed measure with compact velocity support. If its second velocity derivative vanishes, test first against any compact \(x\) test. The resulting velocity distribution has zero second derivative and must be affine. Its compact support forces it to be zero. Varying the \(x\) test proves JSF13. No such scalar uniqueness assertion is made for a matrix tensor in higher dimensions.

KJN's exact perturbations are bounded by one. Multiplication by the common actual density cancels the denominator in their definition, leaving the compact smooth velocity expression in JSC4. The inherited actual-law construction remains valid: finite-\(N\) interlacing gives a conservative full-tail even-row process, and the finite-rate Duhamel uniqueness identifies its density with the same \(\mu_t\). Its possibly \(N\)-dependent proposal rate is never used in the uniform estimates.

For
\(2\rho_j/3\le R\le3\rho_j/4\), all of \(A_j\) and none of \(B_j\) are in the core. Lacunarity places every smaller pair entirely in the core and every larger pair entirely outside it. The complete smaller pairs have exactly zero signed segment tensor by the preceding scalar argument. Thus the perturbative tensor contains one partial pair, with no geometric small-annulus remainder.

In its exact density formula, the source velocity is \(v-\vartheta w\). The scaled annular eigenmode calculation is
\[
 \rho^\sigma L_{B,\rho}g_\rho(v-\vartheta w)
  =-\psi_B\chi_v(v-\vartheta w)
                \cos((v-\vartheta w)/\rho)+O(\rho).
\]
The error has fixed compact support. Replacing the cutoff by \(\chi_v(v)\) costs another \(O(\rho)\). Pairing \(w\) and \(-w\) removes the sine part, and
\[
 \int_0^1(1-\vartheta)\cos(\vartheta u)\,d\vartheta
                  =\frac{1-\cos u}{u^2}.
\]
Consequently
\[
 J_R^{H_j}
   =-\frac{\psi_A\psi_B}{C_*}\rho^{2-\sigma}
       \chi_x\chi_v\cos(n_jx)\cos(v/\rho)
       +O(\rho^{3-\sigma})1_{\rm compact}.
\]
This verifies the sign, both powers, and the strictly positive mode size in JSC7. The normalized amplitude at \(R=q\rho\) is
\(-(\varepsilon\psi_A\psi_B/C_*)q^{\sigma-2}\), uniformly nonzero on the selected \(q\) interval.

## 6. Uniform weighted errors and the divergent amplitude loss

KJN's density has uniform compact derivative bounds, a uniform polynomial lower bound, and a uniform \(L^p\) bound. The same bounds hold for the observed \(P\), with the lower bound obtained by restricting the Gaussian to a fixed unit ball. Hence \(P^{p-2}\) is bounded above by a fixed polynomial.

At \(h=q^\sigma\rho^\sigma\), the Gaussian covariance has largest eigenvalue \(O(\rho^2)\) and determinant comparable to \(\rho^{4+2\sigma}\). Subtracting the compact cutoff inside the convolution gives \(O(\rho)\) on a fixed compact, uniformly in the oscillatory frequency. Outside that compact, the Gaussian tail beats the polynomial weight. Therefore the weighted norm error is \(O(\rho)\), including the compact \(O(\rho)\) tensor remainder.

The normalized baseline tensor is a fixed positive velocity-segment average of the smooth \(\mu_t\). Its derivatives on compact sets are uniformly bounded and it equals \(b_0\mu_t+O(R)\), with
\(b_0=1/(2-\sigma)\). After Gaussian observation, its global weighted norm is bounded by JSF12. This suffices for Cauchy--Schwarz against the \(O(\rho)\) error; no false pointwise quotient bound is needed. The remaining compact baseline cross term vanishes by integration by parts against the high frequency and the uniform compact derivative bounds.

The exact mode exponents are
\[
 E_\pm(u)=\int_0^u r^{2/\sigma-1}(r\mp1)^2\,dr,
 \qquad u=q^\sigma .
\]
They are uniformly positive and bounded on the specified compact interval. The squared-mode coefficient is \(1/8\): the product of two cosines is half the sum of the two modes, and each squared cosine has mean \(1/2\). The other mode products have diverging frequencies and integrate to zero against the compact smooth weight. This proves JSC11 uniformly in time, \(q\), and the two copy amplitudes.

The pure baseline amplitude loss is nonnegative by fixed-radius convexity. The two mode amplitude factors have a uniform strictly positive difference. Choose the first radius small enough to absorb the uniform \(O(\rho)\) and oscillatory errors, then the same geometric descendants work for every finite \(N\). There is no \(N\)-dependent error sum on a selected band. Each band has logarithmic length
\(\sigma\log[(3/4)/(2/3)]>0\).
Their nonnegative complement cannot subtract their contributions. This proves JSC3 with fixed \(c>0\).

## 7. The complementary tail and precise disposition

On an intermediate band the core forward term is
\[
 \frac{\chi_x\cos(n_jx)\rho^\sigma}{C_*}
                      L_{A,\rho}L_{B,\rho}g_\rho .
\]
The omitted \(B\) term is its exact negative, since the finite annular translation operators commute. In the cutoff-free central velocity region the core has positive coefficient
\[
 \frac{\chi_x\cos(n_jx)}{C_*}\rho^{-\sigma}
                            \psi_A\psi_B\cos(v/\rho).
\]
It is indeed the second derivative of the negative tensor mode just computed. Thus the large-mark partner is essential even though the retained core tensor is positive after addition of the baseline.

JSF supplies an exact original forward flux, an optimal Gaussian translation-perspective bound, and observed coercivity without changing the receiving measure or transport. JSC shows that these facts do not supply a uniform logarithmic amplitude telescope: the same smooth actual density supports arbitrarily many intermediate-scale losses at one fixed ellipticity tuple. The full scalar flux above order one avoids this split but retains its unbounded or degenerate density quotient.

Neither construction has the persistent native two-color profile required by the target contradiction. They are supported auxiliary results and a method obstruction, respectively, with the stated integrability clarification for signed tensors.
