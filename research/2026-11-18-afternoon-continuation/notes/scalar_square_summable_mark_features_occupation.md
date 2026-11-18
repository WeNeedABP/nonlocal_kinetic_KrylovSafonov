# HFC30 — Square-summable coefficient features in the Gaussian amplitude cascade

Date: 2026-11-18. Author: /root/repository_identity.
**Proved extension of HAO30; independent audit requested.**

Sources:
- HAO30, \`root_homogeneous_angular_kernel_occupation_estimate.md\`, blob \`0cb62d1a2a6a0c079fcea5fadec94d11fc82d9a1\`.
- HMC30, \`scalar_radial_profile_occupation_and_holder_bridge.md\`, blob \`184e39a61669320a86be09b4da6d97b60743d16f\`.
- Earlier FRA27, \`research/legacy-root/notes/2026-10-27a/finite_rank_nonlocal_adjoint_entropy_20261027a.md\`, blob \`2f510031b18ab0f23d485fe1b806a6c45185c454\`.

**Inherited-result guard.** FRA27 already establishes \(L\log L\) phase occupation for bounded \(\ell^1\) factorizations into fixed mark shapes, with an initial finite-moment hypothesis. The scalar-amplitude occupation theorem and the basic fixed-feature strategy are therefore inherited. The deduction here gives the HAO \(L^\gamma\) conclusion without initial moments, permits time-dependent deterministic profiles and arbitrary angular dependence of each actual feature, and uses the precise square-summable profile condition below. It does not claim that every displayed example has no alternative FRA factorization.

## 1. Actual-law statement

Let \(c_j>0\), \(j\ge1\), be constants with
\[
 C_f=\sum_j c_j<\infty.
\]
Let \(b_j(t,r,\omega)\) be deterministic measurable even profiles satisfying
\[
 \sum_j \frac{|b_j(t,r,\omega)|^2}{c_j}\le K
 \quad\hbox{for almost every }(t,r,\omega),              \tag{1}
\]
where \(K<\infty\). Null sets can be given admissible representatives.

Let \(a_{t,j}(\omega)\) be actual predictable features, even in \(\omega\), with \(|a_{t,j}(\omega)|\le1\). They may depend on the full actual history. Let \(q_0(t,r,\omega)\) be deterministic and even. Suppose the actual row
\[
 q_t(r\omega)=q_0(t,r,\omega)+
                  \sum_j b_j(t,r,\omega)a_{t,j}(\omega) \tag{2}
\]
obeys \(\lambda\le q_t\le\Lambda\). Assume an existing conservative kinetic law with this compensator, no continuous velocity martingale part, zero symmetric-truncation drift, and \(X'=V\). Its initial law may be any probability law.

Then some \(\gamma>1\) and \(C<\infty\), depending only on
\[
 d,\sigma,\lambda,\Lambda,\quad K C_f,
\]
satisfy
\[
 \int_0^T\int\rho_t(z)^\gamma\,dz\,dt
 \le C T^{1-d(1+2/\sigma)(\gamma-1)},\qquad
 d(1+2/\sigma)(\gamma-1)<1.                              \tag{3}
\]
In particular the actual phase occupation has the asserted density. No coefficient derivative, radial modulus, or initial moment is used.

The case with no features is interpreted separately as a deterministic row and has zero feature debit.

## 2. Uniform convergence and the actual observed feature identity

Weighted Cauchy--Schwarz gives, uniformly in all deterministic variables and all permitted feature values,
\[
 \sum_{j>N}|b_j a_{t,j}|
 \le \sqrt K\left(\sum_{j>N}c_j\right)^{1/2}
 \longrightarrow0.                                    \tag{4}
\]
Thus the actual series is absolutely and uniformly convergent. It defines a measurable predictable row. Conditional expectation and convolution may be interchanged with this series.

At a fixed physical time, age, and Gaussian amplitude, let \(p\) denote the actual observed phase density and let
\[
 A_j(y)=
 \frac{\int G(y,z)\,E[a_{t,j}(\omega)1_{Z_t\in dz}]}{p(y)}
 \in[-1,1].
\]
For each \(\omega\), these are fixed features as observation age varies at that physical time. The actual observed row is
\[
 A_{r,\omega}^{\rm row}(y)
 =q_0(t,r,\omega)+\sum_j b_j(t,r,\omega)A_j(y)
 \in[\lambda,\Lambda].                                \tag{5}
\]
For two output endpoints \(y,y'\), the deterministic baseline cancels and
\[
 \left|A_{r,\omega}^{\rm row}(y')-A_{r,\omega}^{\rm row}(y)\right|^2
 \le K\sum_j c_j |A_j(y')-A_j(y)|^2.                    \tag{6}
\]
This finite receiving-endpoint inequality is the entire new input.

## 3. Native energy, common-feature telescope, and summation

Apply HAO(2) to the actual effective row (5). Its true lower bound retains the same \(\lambda/2\) full isotropic stable energy. By (6), its coefficient debit is at most
\[
 C(\gamma-1)K\sum_j c_j\,J_\gamma(p,A_j),               \tag{7}
\]
with the actual ray direction used for each \(J_\gamma\).

Shift each bounded feature to \(F_j=2+A_j\in[1,3]\). Feature differences are unchanged. The HAO perspective
\[
 V_\gamma(p,pF_j)=p^\gamma F_j^2
\]
therefore has its uniform finite Bregman lower bound, now with the fixed feature interval \([1,3]\), and is bounded above by \(9p^\gamma\).

For every \(j,\omega\), run the full Gaussian bridge, subordination, covariance enlargement, and age telescope from HAO(6)--(16). The same actual feature measure remains fixed throughout its radius and age integrals. Its age-integrated debit is at most
\[
 C\theta^{-\sigma/2}
       E_\gamma(\mu_t*G_{\theta\Sigma_\varepsilon}).
\]
All quantities in the debit sum are nonnegative, so Tonelli allows summation over \(j\) and angular integration. Equation (7) consequently costs at most
\[
 C(\gamma-1) K C_f\,\theta^{-\sigma/2}
       E_\gamma(\mu_t*G_{\theta\Sigma_\varepsilon}).      \tag{8}
\]

The Gaussian-copy cascade is unchanged: its weights and small initial amplitude depend only on the original coercive lower bound and structural parameters. The super-exponential weight sum controls every \(\theta_n^{-\sigma/2}\) factor. Choose \(\gamma>1\) close enough to one to absorb (8) into the identical fine face, and also ensure integrability of the initial Gaussian face. This proves (3) exactly as in HAO.

For countably many features there is no extra differentiation of the series: (4) justifies the actual coefficient identity, (6) bounds the exact native debit, and the subsequent feature sum is nonnegative. The actual-law entropy chain and infinite Gaussian cascade are justified by the same bounded-row Gaussian estimates used in HAO. No derivative of a feature is introduced.

## 4. Examples and comparison with stronger radial assumptions

### Finite features

For \(N<\infty\), bounded deterministic profiles \(|b_j|\le B_j\) always admit (1). One convenient choice is \(c_j=B_j\) for nonzero \(B_j\), giving \(K\le\sum_jB_j\) and \(K C_f\le(\sum_jB_j)^2\). Constants can depend on this finite feature budget, but not on the profile shapes or on the measurable phase dependence of the features.

### Disjoint radial shells

Suppose at each \((t,\omega)\) the deterministic radial sets \(I_j(t,\omega)\) are disjoint, and
\[
 b_j(t,r,\omega)=\varepsilon_j1_{\{r\in I_j(t,\omega)\}},
 \qquad \sum_j\varepsilon_j^2<\infty.
\]
Take \(c_j=\varepsilon_j^2\), omitting zero amplitudes. At most one term in (1) is nonzero, so \(K=1\) and
\[
 K C_f=\sum_j\varepsilon_j^2.                           \tag{9}
\]
The features may vary arbitrarily in the sending phase, history, time, direction, and shell index.

For example, on geometric shells \(I_j=(2^{-j-1},2^{-j}]\), amplitudes \(\varepsilon_j=\varepsilon_*/j\) satisfy (9). The squared perturbation integrated against the Lévy measure relative to the natural constant baseline can nevertheless diverge:
\[
 \sum_j \varepsilon_j^2
       \int_{2^{-j-1}<|w|\le2^{-j}}|w|^{-d-\sigma}\,dw
 \asymp\sum_j \frac{\varepsilon_*^2}{j^2}2^{j\sigma}
 =\infty.                                             \tag{10}
\]
This verifies that the displayed profile condition is not a finite-quadratic-action assumption relative to that baseline. The displayed \(\ell^1\) shell-amplitude sum also diverges. No assertion about all possible alternative coefficient factorizations is needed.

By contrast, infinitely many disjoint shells of one fixed positive amplitude do not satisfy (9). Allowing such a divergent budget would invalidate the fine-face absorption; this is not a route to the unrestricted class.

## 5. An explicit subclass with a classical Hölder conclusion

For a classical equation, take deterministic profiles as above and assume the full feature box is elliptic:
\[
 \lambda+\sum_j|b_j(t,r,\omega)|
 \le q_0(t,r,\omega)
 \le\Lambda-\sum_j|b_j(t,r,\omega)|.                    \tag{11}
\]
Let every \(a_j(t,x,v,\omega)\) be measurable, even, and valued in \([-1,1]\). This stronger envelope ensures that all sign selections below remain admissible.

For the nonnegative velocity-cutoff supersolution \(G\) used in CB7/HMC, put
\[
 J_{j,\omega}G
  =\frac12\int_0^\infty b_j(t,r,\omega)
                    \delta_{r\omega}^2G\,r^{-1-\sigma}\,dr.
\]
From (1) and \(\sum c_j<\infty\),
\(\sum_j|b_j|\le\sqrt{K C_f}\).
Therefore
\[
 \sum_j\int_{\mathbb S^{d-1}}|J_{j,\omega}G|\,d\omega
 \le C\sqrt{K C_f}\int_{\mathbb R^d}
                  |\delta_w^2G|\,|w|^{-d-\sigma}\,dw<\infty.
\]
The class infimum is consequently
\[
 L_{q_0}G-\sum_j\int_{\mathbb S^{d-1}}|J_{j,\omega}G|\,d\omega,
\]
attained by the measurable even choices \(a_j=-\operatorname{sign}J_{j,\omega}G\), with zero chosen at equality. Equation (11) retains the original ellipticity. Dominated paired-increment estimates give phase continuity of this infimum. If time dependence is only measurable, use the fixed-good-time Fubini repair in HMC Section 5.

Restore \(\lambda\) below \(\eta\), replacing the deterministic baseline by \(\lambda\) there and every \(b_j\) by \(b_j1_{\{r\ge\eta\}}\). Condition (1), its budget \(K C_f\), and the full feature-box ellipticity persist. The restored row has the explicit finite-proposal evolution of CB7a. Its comparison error on a fixed classical compact is \(O(\eta^{2-\sigma})\), or the corresponding uniform absolute second-difference tail in the more general stated classical domain.

The uniform occupation estimate (3) supplies stopped projected PO exactly as in HMC(5). The inherited CB2--CB7/NB2 growth, covering, and exterior-tail proof then yields the repository's classical Euclidean interior Hölder estimate for the subclass (11), with constants and exponent depending on
\[
 d,\sigma,\lambda,\Lambda,K C_f.
\]
Kinetic scaling and reversal of deterministic time arguments preserve this budget. The conclusion requires the same classical regularity convention as CB7/HMC. It is not inferred from phase density alone.

## 6. Remaining unrestricted obstruction

The coefficient-feature budget controls how many independent radial features can act at substantial amplitude. Boundedness and evenness of an arbitrary measurable row do not supply a finite \(K C_f\). In particular the radius-dependent folded selector of the main research route is not known to admit such a structural budget. The unrestricted exact target remains open.
