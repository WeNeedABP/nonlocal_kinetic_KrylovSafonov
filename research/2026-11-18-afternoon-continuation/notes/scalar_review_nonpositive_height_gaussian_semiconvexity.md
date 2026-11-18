# SC-NHG30-A2 — Nonpositive-height Gaussian semiconvexity and a moment-free entropy proof

**18 November 2026. Reviewer:** `/root/repository_identity`.

**Reviewed source:** NHG30 v2, blob `15b083af398e062403685f82489dece7ce9b8c67`, intended path `research/2026-11-18-afternoon-continuation/notes/root_gaussian_semiconvexity_nonpositive_shifted_heights.md`.

**Verdict:** no gap found in the stated auxiliary identities. The direct argument in Section 3 below supplies the finite translation-entropy passage without a latent phase moment or a truncation-of-optimizers assumption. It also records the corresponding integrated Fisher matrix bound. None of these conclusions includes the changing native height or a complete original-mark current.

## 1. Joint convexity of the actual optimized density

For the declared nonpositive height \(h=-u\), \(u\ge0\), and integer \(m\), the positive binomial formula
\[
 (e^t+u)^m=\sum_{k=0}^m {m\choose k}e^{kt}u^{m-k}
\]
makes
\[
 \tfrac12 y^T\Omega^{-1}y+
 \log\sum_j\alpha_j\Phi_j(y,e^{t_j})
\]
a logarithmic Laplace transform of a positive measure, hence jointly convex. The quadratic factor exactly cancels the \(y\)-quadratic term in the Gaussian. A finite \(m\)-th negative-height moment gives all required coefficients; it imposes no phase moment.

The feasible affine subspace \(\sum_j\alpha_jt_j=0\) is independent of \(y\). Infimal projection of this jointly convex function is convex. The logarithm commutes with the positive infimum. Therefore
\[
 D^2\log F\succeq-\Omega^{-1}.
\]

The three weights are positive in the stated range \(0<p\le1/3\), and each color has positive mass. Sending a decision coordinate to \(+\infty\) makes its positive highest-power term diverge; the linear constraint forces such a coordinate whenever the decision vector escapes to infinity. This gives coercivity, consistently with SGH30's interior optimizer. Gaussian convolution and the height moments give smooth coefficient functions, and the nondegenerate KKT system supplies the asserted smoothness.

## 2. Multiplier semiconvexity

The polynomial
\[
 D_j(y,e^t)=e^t\int(e^t+u)^{m-1}\rho_j(y,du)
\]
has nonnegative coefficients and only powers \(1,\ldots,m\). Thus its log has the same joint semiconvexity in \(y,t\). At the optimizer its logarithmic decision elasticity satisfies \(1\le\eta_j\le m\).

Differentiating \(D_j(y,e^{t_j(y)})=K(y)\) gives
\[
 \nabla\log K=g_j+\eta_j\nabla t_j.
\]
Multiplication by \(\alpha_j/\eta_j\), summation, and differentiation of the decision constraint yield
\[
 \nabla\log K=\sum_j\beta_jg_j,\qquad
 \beta_j=\frac{\alpha_j/\eta_j}{\sum_\ell\alpha_\ell/\eta_\ell}.
\]
In the finite displacement inequality, precisely the same weights cancel the decision secants:
\[
 \sum_j\beta_j\eta_j(t_j(y+v)-t_j(y))=0.
\]
This establishes
\[
 \log K(y+v)\ge\log K(y)+v\cdot\nabla\log K(y)
                    -\tfrac12v^T\Omega^{-1}v.
\]
No frozen-\(y\) replacement of the optimizing decisions occurs.

Finally \(D_j\le\Phi_j\) pointwise, since \(b\le b+u\), so \(0<K\le F\). The trial decision \(b_j=1\) makes \(\int F<\infty\). Both translating references therefore have finite mass.

## 3. A direct moment-free lemma

Let \(Q>0\) be \(C^2(\mathbb R^n)\), with finite mass \(M=\int Q\), and suppose
\[
 D^2\log Q\succeq-C
\]
for a fixed positive semidefinite matrix \(C\). No moment of \(y\), no entropy assumption, and no pointwise tail bound is required.

### 3.1 Integrated Fisher matrix

For a constant vector \(e\), the exact pointwise identity is
\[
 \partial_{ee}Q
 =Q\left[\partial_{ee}\log Q+(e\cdot\nabla\log Q)^2\right].
\]
Take a smooth compact cutoff \(\chi_R\), equal to one on \(B_R\), supported in \(B_{2R}\), and with
\(\|\partial_{ee}\chi_R^2\|_\infty\le C_e/R^2\). Integrating twice by parts on its compact support gives
\[
 \int\chi_R^2 Q(e\cdot\nabla\log Q)^2
 \le \int Q\,\partial_{ee}\chi_R^2
       +(e^TCe)\int\chi_R^2Q
 \le C_eM/R^2+(e^TCe)M .
\]
Fatou's lemma as \(R\to\infty\) proves
\[
 \boxed{\quad
 \int Q\,\nabla\log Q\otimes\nabla\log Q
       \preceq MC .
 \quad}                                                     \tag{A1}
\]
In particular \(\nabla Q\in L^1\), by Cauchy--Schwarz and finite mass. A second cutoff integration gives
\[
 \int\partial_eQ
 =\lim_{R\to\infty}\int\chi_R\partial_eQ
 =-\lim_{R\to\infty}\int Q\,\partial_e\chi_R=0 .
 \tag{A2}
\]

### 3.2 Each finite translation entropy is finite and bounded

Semiconvexity gives
\[
 \log\frac{Q(y)}{Q(y+v)}
 \le-v\cdot\nabla\log Q(y)+\tfrac12v^TCv .
 \tag{A3}
\]
The right side, multiplied by \(Q\), is integrable by (A1).
The negative part of the relative-entropy integrand is integrable independently: with \(r=Q(y)/Q(y+v)\),
\[
 [Q(y)\log r]_- =Q(y+v)[r\log r]_-
 \le e^{-1}Q(y+v).
\]
Thus the positive part is integrable as well by (A3), and the relative entropy is a genuine finite integral. Since \(Q\) and its translate have equal mass, it is nonnegative. Integrating (A3) and using (A2) gives
\[
 0\le D(Q\Vert Q(\cdot+v))
 \le\tfrac12(v^TCv)M.
 \tag{A4}
\]
Replacing \(v\) by \(-v\), or translating the variables, proves the reverse bound.

Consequently
\[
 \begin{split}
 \int [Q(y+v)-Q(y)]\log\frac{Q(y+v)}{Q(y)}\,dy
 &=D(Q(\cdot+v)\Vert Q)+D(Q\Vert Q(\cdot+v))\\
 &=-\int Q(y)\Delta_v^2\log Q(y)\,dy\\
 &\le(v^TCv)M .
 \end{split}                                                \tag{A5}
\]
All changes of variables are applied to the already integrable relative-log differences. No potentially infinite \(\int Q\log Q\) terms are split apart.

Applying this lemma with \(C=\Omega^{-1}\) and \(Q=F,K\) proves NHG30 (7) in exactly its declared scope. It also yields (A1) for both actual references.

## 4. Sign and current scope

The nonpositive-height condition is essential. For \(h>0\), the active function \(\log(e^t-h)^m\) has negative second derivative in \(t\); the positive-polynomial proof cannot be extended to it.

The minority coefficient estimate at the end of NHG30 is algebraically valid:
\[
 \sum_j\alpha_jA_j-A_*
 =p(A_0-A_*)+p(A_1-A_*),
\]
whose magnitude is at most \(2p(\Lambda-\lambda)\). This does not control the different elasticities, all even-paired physical remainders, or the changing-height source.

A subtraction of a positive-height record changes native characteristics and receiving bookkeeping and has not been justified by this lemma. The result is an exact observation input, not a full signed current or an unrestricted Hölder conclusion.

## Version lineage

NHG30 v2 incorporates the direct cutoff/Fisher argument supplied in this review. I read the revised Section 3 and verified it agrees with the proof above. The earlier v1 review is preserved as blob `e12d3763e1ac6fc155d70cee4ade015acfe0128e`; the joint-convexity and current-scope checks are unchanged.
