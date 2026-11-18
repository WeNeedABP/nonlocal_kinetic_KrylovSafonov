# GPM30 — Actual polynomial-KKT Gaussian pair moments have a small-p remainder

**18 November 2026, version 1.** Proved auxiliary posterior-pair moment estimate. It controls the real Gaussian score-gap tails under the actual KKT pair weight, without a posterior density floor or a latent second-moment assumption. It does NOT supply a native finite-cross representation or retain Fisher through large true marks.

Sources: EXF30 `6fe0555e0dee5c89d2d8d5bba56a63417317ba65`; TSCF30 `dd10608b49a555db23ca074d8d8cd01980cc0523`; KPM30 `5c078b6e6eb418d0112b90297bb52d1a292aab30`. The active covariance proof was derived here; /root/repository_identity independently reconstructed it and supplied the cutoff argument and the sharper \(1+m\) constant before this note was frozen. No exhaustive novelty claim is made relative to the repository's older general moment-matrix work.

## 1. The precise positive-polynomial Gaussian prior

Whiten the actual Gaussian covariance at the one time/age under consideration, so its density is the standard \(n\)-dimensional Gaussian. Any independent observation seed is retained as part of the latent Gaussian mean, not replaced by a fitted kernel.

For slot \(i\), let
\[
 \Phi_i(y,b)=\sum_{k=1}^m b^k
                  \int G(y-z)\,d\mu_{ik}(z),\qquad
 D_i={1\over m}\partial_{\log b}\Phi_i .
 \tag{1}
\]
The finite positive coefficient measures may retain original height, history and seed labels; \(z\) denotes only their Gaussian mean. Assume each active slot is nonzero. The two-slot weights are
\(\omega_0=1-p,\omega_1=p\), \(0<p\le1/2\), and the constraint is
\(\sum_i\omega_i t_i=0\), \(t_i=\log b_i\). At the exact optimizer,
\[
 D_i(y,b_i(y))=K(y),\qquad
 \eta_i=\partial_t\log D_i(y,e^t)|_{t_i},\qquad
 Z=\sum_i\omega_i/\eta_i,\quad
 \beta_i={\omega_i/\eta_i\over Z}.
 \tag{2}
\]
Finite coefficient masses imply \(\int K\le E=\int F<\infty\), by the candidate \(b_i=1\).

Let \(\pi_i^y\) be the ACTUAL conditional probability on the augmented latent pair \((z,k)\) whose unnormalized weight is
\[
 {k\over m}b_i(y)^kG(y-z)\,d\mu_{ik}(z).
\]
Its total mass is \(K\). Put
\[
 g_i=E_{\pi_i}(z-y),\quad
 S_i=\operatorname{Cov}_{\pi_i}(z),\quad
 c_i=\operatorname{Cov}_{\pi_i}(z,k),\quad
 v_i=\operatorname{Var}_{\pi_i}(k).
 \tag{3}
\]
Then \(\eta_i=E_{\pi_i}k\), and
\[
 1\le\eta_i\le m,\qquad
 \eta_i^2+v_i=E_{\pi_i}k^2\le m\eta_i .
 \tag{4}
\]
All these conditional moments are finite at each output, since a polynomial times a Gaussian is bounded as a function of the latent mean against a finite coefficient measure.

The exact active differentiation identities are
\[
 \bar g:=\nabla\log K=g_i+\eta_i\nabla t_i,
 \tag{5}
\]
\[
 D_y g_i=S_i-I+c_i\otimes\nabla t_i .
 \tag{6}
\]
The last term in (6) is essential: the root is the actual output-dependent optimizer. Omitting it would give a false posterior-covariance estimate.

## 2. A cutoff covariance estimate

Let \(Q\succeq0\) be any constant matrix. Write
\(|a|_Q^2=a^\top Qa\). For a smooth compact cutoff \(\chi\), integrate (6) against \(\chi^2K\):
\[
 \begin{split}
 \int\chi^2K\,\operatorname{tr}(QS_i)
 &=\operatorname{tr}(Q)\int\chi^2K
   -\int\chi^2K\,\bar g^\top Qg_i\\
 &\quad-2\int\chi K\,\nabla\chi^\top Qg_i
       -\int\chi^2K\,c_i^\top Q\nabla t_i .
 \end{split}                                               \tag{7}
\]
Use (5). The two terms involving \(g_i\) are bounded above by
\[
 {1\over2}\chi^2\eta_i^2|\nabla t_i|_Q^2
                       +2|\nabla\chi|_Q^2
\]
pointwise, by completing the square in \(\chi Q^{1/2}g_i\).

Conditional covariance Cauchy--Schwarz gives
\[
 |c_i^\top Q\nabla t_i|
 \le\sqrt{\operatorname{tr}(QS_i)\,v_i}\,
                                    |\nabla t_i|_Q
 \le\tfrac12\operatorname{tr}(QS_i)
                  +\tfrac12v_i|\nabla t_i|_Q^2 .
\]
Absorb half of the covariance integral in (7) and use (4):
\[
 \boxed{\quad
 \int\chi^2K\,\operatorname{tr}(QS_i)
 \le2\operatorname{tr}(Q)\int\chi^2K
       +m\int\chi^2K\eta_i|\nabla t_i|_Q^2
       +4\int K|\nabla\chi|_Q^2 .
 \quad}                                                   \tag{8}
\]
Choose \(\chi_R=1\) on the radius-\(R\) ball, supported in the radius-\(2R\) ball, with gradient \(O(1/R)\). Since \(\int K<\infty\), the last term vanishes. Fatou and monotone/dominated convergence on the nonnegative right side give
\[
 \boxed{\quad
 \int K\,\operatorname{tr}(QS_i)
 \le2\operatorname{tr}(Q)\int K
                      +m\int K\eta_i|\nabla t_i|_Q^2 .
 \quad}                                                   \tag{9}
\]
The statement has its natural extended interpretation if the right side is infinite. No boundary flux assumption or latent second moment has been used.

## 3. The actual opposite-color KKT pair

The exact two-slot Fisher form is
\[
 {\cal V}_Q
 =\int mKZ\operatorname{Var}_\beta(Q^{1/2}g_i)
 =\int mK\sum_i\omega_i\eta_i|\nabla t_i|_Q^2 .
 \tag{10}
\]
The equality follows from (5) and the derivative of the constraint. Define
\[
 M(y)=mKZ\beta_0\beta_1,\qquad
 d\Pi_y=M(y)\,d\pi_0^y(z_0,k_0)\,d\pi_1^y(z_1,k_1).
 \tag{11}
\]
This is the actual pair weight, not a product of unweighted original occupations. Its mass obeys
\[
 M(y)={mK(1-p)p\over\eta_0\eta_1Z}\le mpK(y).
 \tag{12}
\]
For each output,
\[
 E_{\pi_0\otimes\pi_1}|z_0-z_1|_Q^2
 =|g_0-g_1|_Q^2+\operatorname{tr}(QS_0)
                               +\operatorname{tr}(QS_1).
\]
The mean-gap part integrates to exactly \({\cal V}_Q\). For the two covariance terms, use (12), (9), and
\[
 p\sum_{i=0,1}\eta_i|\nabla t_i|_Q^2
       \le\sum_i\omega_i\eta_i|\nabla t_i|_Q^2.
\]
This proves
\[
 \boxed{\quad
 \int\!\int |z_0-z_1|_Q^2\,d\Pi_y\,dy
 \le(1+m){\cal V}_Q
               +4mp\,\operatorname{tr}(Q)\int K .
 \quad}                                                   \tag{13}
\]
The small parameter \(p\) remains on the mass remainder. It has not been canceled by a rare-color conditional covariance.

## 4. Every stable-order score-gap moment below two

Assume \(\|Q\|\le1\), with \(\operatorname{tr}(Q)\le n\), and let
\(0<\sigma<2\). Hölder on the SAME positive pair measure gives
\[
 \int\!\int |z_0-z_1|_Q^\sigma\,d\Pi_y\,dy
 \le\left(mp\int K\right)^{1-\sigma/2}
      \left[(1+m){\cal V}_Q+4mpn\int K\right]^{\sigma/2}.
\]
For every \(\varepsilon>0\), scalar Young therefore yields
\[
 \boxed{\quad
 \int\!\int |z_0-z_1|_Q^\sigma\,d\Pi_y\,dy
       \le\varepsilon{\cal V}_Q
                   +C_{\varepsilon,m,n,\sigma}\,pE .
 \quad}                                                   \tag{14}
\]
Constants may depend on the declared fixed polynomial degree \(m\). No claim of uniformity for an arbitrary growing-\(m\) schedule is made.

Return to a general actual covariance \(\Omega\) and physical mark map \(L\). Set
\[
 B=\Omega^{-1/2}L,\qquad \kappa=\|B\|,\qquad
 Q=BB^\top/\kappa^2,
\]
when \(\kappa>0\), and let
\(\Delta_{01}=\Omega^{-1/2}(z_0-z_1)\).
The normalized physical score gap is
\[
 |\Delta_{01}|_Q
 ={\,|L^\top\Omega^{-1}(z_0-z_1)|\over\kappa}.
\]
Moreover \({\cal V}_Q=\kappa^{-2}{\cal V}_L\). Equation (14) consequently has the useful exact scaling
\[
 \boxed{\quad
 \int\!\int|L^\top\Omega^{-1}(z_0-z_1)|^\sigma
                    \,d\Pi_y\,dy
 \le\varepsilon\kappa^{\sigma-2}{\cal V}_L
                   +C_{\varepsilon,m,n,\sigma}p\kappa^\sigma E .
 \quad}                                                   \tag{15}
\]
This is the physical-direction version; a full-phase Fisher norm is not substituted for the kinetic mark-direction Fisher.

## 5. Three-slot scope and actual independent seeds

The same argument applies to each distinct pair in EXF's three-slot weights
\((1-2p,p,p)\), \(p\le1/3\). At least one slot has weight \(p\), so each pair mass is at most \(mpK\). The sum of its covariance-energy terms is bounded by the full Fisher energy because every slot weight is at least \(p\). Thus (13)--(15) hold for each pair, and summing the three pairs changes only the fixed constants.

This observation does not identify a star pair with a genuine opposite-color native pair. KPM's exact star restriction and any same-color/root-bias decomposition remain necessary if a particular cross term requires them.

An independent Poisson/Student observation seed can be included in the latent Gaussian mean throughout (1)--(15). The height and original history remain their actual latent labels. The cutoff proof requires only finite coefficient measures, so no \(1/p\) seed moment, Gaussian likelihood ratio, or posterior density floor is introduced.

## 6. What this does and does not close

The estimate supplies a legal payment for a sigma-power of the ACTUAL conditional Gaussian score gap. Combined with FDI's bounded amplitude interpolation, it can pay a residual of that exact pair form by a small Fisher fraction plus a \(Cp\) clock.

However one must first derive the native finite-cross expression with this pair weight and keep the complete mark complement. Restricting the reserve to a pair-dependent ball of radius inverse score gap can reduce its Fisher scaling from \(|d|^2\) to \(|d|^\sigma\); (15) does not restore the lost positive reserve.

In particular TNC30 `581a2701155bca3f570573272914737005521438` gives an instantaneous full-stable calibration with physical growth of order \(|d|^\sigma E\) while Gaussian copy is of order \(|d|^2E\). It does not obey the complete future PDE hypotheses or disprove an integrated history/horizon criterion, but it prevents interpreting this static pair-tail lemma as a universal local native coercivity theorem. The finite-cross identity and the actual integrated horizon structure remain essential.
