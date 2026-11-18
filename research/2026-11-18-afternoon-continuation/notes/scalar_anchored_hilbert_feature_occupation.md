# HBP30 — Anchored Hilbert feature occupation estimate

Date: 2026-11-18. Authors: /root and /root/repository_identity.
**Complete auxiliary theorem; independent audit requested.**

The projection proof of the anchored Bregman estimate was supplied by /root. This note uses it to extend the audited HAO30 Gaussian amplitude cascade. The unanchored Hilbert perspective does NOT satisfy the required finite-endpoint bound; that failed version is explicitly excluded below.

**Recovered provenance.** AHE (`bb5dd8a68045c68edd1230d1c2add19aca887eea`) and AWH (`0b64fc679584db026487d014aca8e9a77b1a8181`) already establish the angular/Hilbert actual-law entropy and classical Hölder strategy. They are stronger precedents than FRA alone. AHE's displayed Hilbert feature is direction-independent, but its directional posterior estimate has a direction-uniform constant and can be applied parameterwise to a bounded angular family before integrating over the finite sphere. No unbounded point evaluation in an angular direct-integral Hilbert space is needed. The present note's quantitative gain is the stated \(L^\gamma\) occupation estimate with arbitrary initial probability and no initial moment hypothesis, proved by the anchored Gaussian finite-endpoint inequality and true-copy cascade. It does not claim the first angular/Hilbert Hölder theorem.

Sources:
- HAO30 v2, \`root_homogeneous_angular_kernel_occupation_estimate.md\`, blob \`1ea2739e3064b519b0eebe5ff54d780806b3b267\`.
- HFC30, \`scalar_square_summable_mark_features_occupation.md\`, blob \`414ffc9af85e6a1f03b28ddd1b952ac7396e8d79\`.
- RPC30, \`root_intrinsic_radial_feature_budget_obstruction.md\`, blob \`ab637eabefe1e31384567f4442c5cd510f66e616\`.
- FRA27, \`research/legacy-root/notes/2026-10-27a/finite_rank_nonlocal_adjoint_entropy_20261027a.md\`, blob \`2f510031b18ab0f23d485fe1b806a6c45185c454\`, supplies the older fixed-factor \(L\log L\) precedent; that inherited result is not being relabeled as new.

- AHE, \`research/2026-10-28-continuation/row_angular_hilbert_remainder_entropy.md\`, blob \`bb5dd8a68045c68edd1230d1c2add19aca887eea\`, and its independent audit \`3cb462fbc1216085e84b1124bf59507840214851\`.
- AWH, \`research/2026-10-28-continuation/row_angular_hilbert_window_holder.md\`, blob \`0b64fc679584db026487d014aca8e9a77b1a8181\`, and its independent audit \`594d54a21e0ccaf56b9eae7f1e95897979a083b9\`.

## 1. Actual coefficient class and theorem

Let \(\mathcal H\) be a separable real Hilbert space. Let \(b(t,r,\omega)\in\mathcal H\) be a deterministic strongly measurable profile with
\[
 \|b(t,r,\omega)\|_{\mathcal H}\le B.
\]
Let \(a_t(\omega)\in\mathcal H\) be a strongly measurable predictable actual feature, possibly depending on the entire original history, with
\[
 \|a_t(\omega)\|_{\mathcal H}\le R.
\]
Assume the profiles and features are even in \(\omega\). Let \(q_0(t,r,\omega)\) be deterministic and even, and suppose the actual row
\[
 q_t(r\omega)=q_0(t,r,\omega)
                   +\langle b(t,r,\omega),a_t(\omega)\rangle
 \quad\hbox{satisfies}\quad \lambda\le q_t\le\Lambda.       \tag{1}
\]

For any existing conservative kinetic law with this compensator, \(X'=V\), no continuous velocity martingale part and zero symmetric-truncation drift, there are structural \(\gamma>1\) and \(C<\infty\), depending only on
\[
 d,\sigma,\lambda,\Lambda,\quad (BR)^2,
\]
such that its full phase occupation has a density and
\[
 \int_0^T\int\rho_t(z)^\gamma\,dz\,dt
 \le C T^{1-d(1+2/\sigma)(\gamma-1)},\qquad
 d(1+2/\sigma)(\gamma-1)<1.                              \tag{2}
\]
The initial law may be any probability law. Constants do not depend on the Hilbert dimension, profile shapes, feature derivatives, or initial moments.

The cases \(B=0\) or \(R=0\) have no coefficient-feature debit and reduce directly to the deterministic-row HAO estimate. In what follows \(R>0\).

## 2. Why the unanchored perspective fails

For \(W(p,Q)=p^{\gamma-2}\|Q\|^2\), the desired inequality
\[
 B_W((u,uA),(v,vA'))\ge c u^\gamma\|A-A'\|^2
\]
is false on a general bounded feature ball. Take \(A=0\), \(\|A'\|=1\), and \(v/u\downarrow0\), with fixed \(\gamma>1\). The normalized Bregman divergence tends to zero while the proposed right side stays positive.

The fixed extra coordinate in the next section is essential.

## 3. A dimension-free anchored finite Bregman inequality

Define
\[
 V_R(p,Q)=R^2p^\gamma+p^{\gamma-2}\|Q\|^2,\qquad p>0.
\]
For \(1\le\gamma\le2\), this is jointly convex. One elementary verification uses \(\beta=2-\gamma\in[0,1]\): the Hessian of \(p^{-\beta}\|Q\|^2\) in direction \((s,Z)\) is
\[
 2p^{-\beta}\|Z-\beta Qs/p\|^2
 +\beta(1-\beta)p^{-\beta-2}\|Q\|^2s^2\ge0.
\]
The added \(R^2p^\gamma\) is convex too. The formulas apply in a Hilbert space by Fréchet differentiation.

**Finite-endpoint bound.** Whenever \(\|A\|,\|A'\|\le R\),
\[
 B_{V_R}((u,uA),(v,vA'))
       \ge \frac13\,u^\gamma\|A-A'\|^2
 \qquad (u,v>0,\ 1\le\gamma\le2).                       \tag{3}
\]

To prove it, augment the feature space by one real coordinate and set
\[
 U=(R,A),\qquad V=(R,A'),\qquad
 U=rV+W,\quad W\perp V,\qquad t=v/u.
\]
The restricted anchored perspective is the ambient convex perspective
\(p^{\gamma-2}\|\widetilde Q\|^2\) under the linear embedding
\(\widetilde Q=(Rp,Q)\). Therefore its finite Bregman divergence, divided by \(u^\gamma\), is exactly
\[
 \|W\|^2+\|V\|^2
 \left[r^2-(2r+\gamma-2)t^{\gamma-1}
                      +(\gamma-1)t^\gamma\right].        \tag{4}
\]
The bracket is nonnegative for every real \(r\) and \(t>0\): it is the scalar Bregman divergence of the jointly convex map \((p,q)\mapsto q^2p^{\gamma-2}\), evaluated at \((1,r)\) from \((t,t)\). For \(1<\gamma\le2\), equivalently its infimum over \(t\) is
\(r^2-[(2r+\gamma-2)/\gamma]_+^\gamma\ge0\). At \(\gamma=1\), the bracket is directly \((r-1)^2\), independently of \(t\).
No strictly positive lower bound for that scalar expression is claimed.

The first coordinate gives \(W_0=R(1-r)\). Orthogonality now yields
\[
 \begin{aligned}
 \|A-A'\|^2=\|U-V\|^2
  &=(r-1)^2\|V\|^2+\|W\|^2\\
  &\le \left(1+\frac{\|V\|^2}{R^2}\right)\|W\|^2
  \le3\|W\|^2.
 \end{aligned}
\]
Combine this with (4) to obtain (3). The constant is uniform in dimension, in \(\gamma\), and in \(R>0\). Also, on the feature ball,
\[
 0\le V_R(p,pA)\le2R^2p^\gamma.                         \tag{5}
\]

## 4. The exact Gaussian bridge for an actual Hilbert feature

At fixed physical time and direction, let \(p\) be the Gaussian observation of the actual phase law and let \(Q\) be the Gaussian observation of its actual Hilbert-valued coefficient measure. Boundedness and separability give a well-defined Bochner measure; its posterior feature \(A=Q/p\) obeys \(\|A\|\le R\).

For any Gaussian smoothing \(P_u\) in one or more directions, let
\(p_u=P_up\), \(Q_u=P_uQ\), and \(A_u=Q_u/p_u\). This posterior remains in the same ball. Jensen's exact Bregman identity and (3) give
\[
 \mathcal V_R(p,Q)-\mathcal V_R(p_u,Q_u)
 \ge\frac13\int dy\int G_u(y-x)p(x)^\gamma
                                      \|A(x)-A_u(y)\|^2dx. \tag{6}
\]
The lower-rank case is interpreted fiberwise.

The exact Gaussian bridge identity and the Hilbert triangle-square inequality give
\[
 \begin{aligned}
 &\int dx\,dx'\,G_{2u}(x-x')
       \min(p(x),p(x'))^\gamma\|A(x)-A(x')\|^2\\
 &\qquad\le12\,
     [\mathcal V_R(p,Q)-\mathcal V_R(P_up,P_uQ)] .         \tag{7}
 \end{aligned}
\]
Indeed, each of the two endpoint terms costs twice the right endpoint variance in (6); the other Gaussian factor integrates to one. All integrands are nonnegative and no independence of posterior variables is used.

Thus full directional stable subordination, including every mark radius, gives the same coefficient-energy control as in HAO, now for one Hilbert-valued feature rather than a list of scalar features.

## 5. Occupation proof

At the actual observed endpoints for a mark \(r\omega\), deterministic \(q_0\) cancels and
\[
 |A_{\rm row}(y')-A_{\rm row}(y)|^2
 =|\langle b(t,r,\omega),A(y')-A(y)\rangle|^2
 \le B^2\|A(y')-A(y)\|^2.                              \tag{8}
\]
Apply HAO's native endpoint inequality to the ACTUAL scalar effective row, which still lies in \([\lambda,\Lambda]\). It retains \(\lambda/2\) of the full isotropic stable energy and charges at most
\(C(\gamma-1)B^2\) times the vector-feature debit in (7).

At each fixed physical time and direction, the same Hilbert coefficient measure is used at every mark radius and observation age. The covariance-enlargement and logarithmic-age telescope in HAO therefore apply to \(\mathcal V_R\). By (5), the age-integrated debit at amplitude \(\theta\) is at most
\[
 C(\gamma-1)(BR)^2\,\theta^{-\sigma/2}
       E_\gamma(\mu_t*G_{\theta\Sigma_\varepsilon}).      \tag{9}
\]
There is no dimension factor.

The actual-copy estimate, discrete amplitude cascade, and fine-face absorption are otherwise exactly HAO. Choose \(1<\gamma\le3/2\) sufficiently close to one in terms of \((BR)^2\) and the structural constants. The initial face and approximate-identity limit then prove (2). The moment-free chain rule and complete-mark justification are supplied by HAO v2 Section 9.

No finite-dimensional projection of the original scalar row is made; such a projection could change its ellipticity. Hilbert Jensen, the finite Bregman estimate, and Bochner conditional expectation are applied directly to the actual bounded feature. Only the scalar actual row enters the physical generator.

HFC embeds into this theorem through
\[
 a=(\sqrt{c_j}a_j)_j,\qquad
 b=(b_j/\sqrt{c_j})_j,
\]
with \(R^2=C_f\), \(B^2=K\). This theorem allows a whole Hilbert ball, which need not fit inside any one summable-coordinate box.

## 6. A strict extension beyond all HFC box factorizations

Choose countably many disjoint positive-measure phase cells \(E_n\) and disjoint positive-width radial bands \(I_l\). Fix \(m\) and \(\varepsilon>0\) so \([m,m+\varepsilon]\subset[\lambda,\Lambda]\), and put
\[
 q(z,r\omega)=
 \begin{cases}
 m+\varepsilon 1_{E_l}(z),&r\in I_l,\\
 m,&r\notin\bigcup_l I_l .
 \end{cases}                                          \tag{10}
\]
Take \(\mathcal H=\ell^2\), \(a(z)=e_n\) on \(E_n\) and zero outside, and
\(b(r)=\varepsilon e_l\) on \(I_l\) and zero outside. Then (1) holds with \(R=1\), \(B=\varepsilon\), independently of the number of cells and bands. The kernel is even and admissible.

In contrast, suppose (10) had ANY HFC representation as an almost-everywhere identity of the phase kernel, with finite \(K,C_f\), allowing a different deterministic baseline and different coordinates. The identity is required for Lebesgue-almost-every phase and mark, not merely on the occupation of one selected law that might ignore some cells. Its Hilbert feature vectors lie in
\[
 \mathcal C=\{x\in\ell^2: |x_j|\le\sqrt{c_j}\},
 \qquad\sum_jc_j<\infty.
\]
This set is compact: its coordinate projections are bounded finite-dimensional boxes, and its squared tails are uniformly bounded by \(\sum_{j>N}c_j\to0\).

As in RPC30, fix good time and direction and average the deterministic profile over each radial band. The resulting vectors \(B_l\) have norm at most \(\sqrt K\), and the band identities hold at almost every phase. Select one admissible phase \(z_n\in E_n\) from a common full-measure set and let \(A_n\in\mathcal C\) be its feature vector. Subtract the identities for \(z_n,z_m\) on band \(I_n\), \(n\ne m\). The deterministic baseline cancels and
\[
 \langle B_n,A_n-A_m\rangle=\varepsilon.
\]
Therefore \(\|A_n-A_m\|\ge\varepsilon/\sqrt K\), impossible for infinitely many points in the compact set \(\mathcal C\). The case \(K=0\) is already impossible from the same identity.

Thus (10) belongs to the bounded Hilbert-ball class but to no finite-budget HFC summable-coordinate-box class, even after refactorization. This example is only a coefficient-class separation; no regularity failure is claimed.

## 7. Scope and boundary

RPC30's independent-sign table still forces \(B^2R^2\ge\sum_l\varepsilon_l^2\). In particular, arbitrary bounded even kernels do not have a structural Hilbert-ball factorization. The extension is a proper-class theorem and does not resolve the unrestricted target.

A classical Hölder deduction additionally requires a class-preserving minimizing selector and the explicit finite-interlacing/CB7 growth interface. Those are separate obligations; the occupation theorem itself does not silently supply them.

## Version record

Version 2 preserves the theorem and proof and makes two audit clarifications: the scalar infimum formula is restricted to gamma>1, with the gamma=1 bracket stated separately; the strict HFC separation concerns an almost-everywhere phase-kernel factorization. Version 1 remains preserved at blob `aeeb6264a2e1b75bce992bd4bc507c186fc17df9`.

Version 3 is a provenance-only correction following recovery of AHE/AWH: it adds their precise attribution and distinguishes the present L^gamma/no-initial-moment improvement from inherited angular/Hilbert entropy and Hölder scope. Every theorem, estimate and proof step from version 2 is unchanged. Version 2 remains preserved at `57031d3a3b7f1aea83aec39792d3c71b42963e1f`, with independent audit `8c91c741054d41627a9d29c59b056b1641a86f69`.
