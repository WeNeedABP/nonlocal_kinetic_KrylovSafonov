# SC-GPM30-A1 — Review of the actual polynomial-KKT Gaussian pair moment bound

Date: 2026-11-18 UTC. Reviewer: /root/repository_identity.

Reviewed source: GPM30 v1 `a8ba46a62451d5af59a57945cf31a827d6235362`, intended path `research/2026-11-18-afternoon-continuation/notes/communication_polynomial_kkt_gaussian_pair_moments.md`.

**Result: NO_GAP_FOUND in the declared static pair-moment estimate, including its physical-direction scaling and independent-seed scope.** The source correctly does not claim a native finite-cross representation or Fisher retention through the complete mark complement.

## 1. Active posterior derivatives

Finite coefficient measures and Gaussian weighting give finite conditional phase moments at each fixed output, even when the original latent measure has no second moment. The logarithmic decision Hessian is positive for every nonzero slot, so the constrained optimizer and the displayed active derivatives are well defined.

With the actual augmented posterior on phase and polynomial degree,
\[
\eta_i=E k,\qquad \eta_i^2+\operatorname{Var}(k)=E k^2\le m\eta_i.
\]
The identities
\[
\nabla\log K=g_i+\eta_i\nabla t_i,\qquad
D_yg_i=S_i-I+c_i\otimes\nabla t_i
\]
are exact. The covariance with the degree is the derivative of the phase score with respect to the active logarithmic root. Its inclusion is essential.

## 2. The cutoff proof requires no boundary or latent-moment assumption

Integrating the divergence of \(\chi^2KQg_i\) gives GPM (7). Complete the square in \(\chi Q^{1/2}g_i\):
\[
-\chi^2|g_i|_Q^2-\chi^2\eta_i g_i^\top Q\nabla t_i
-2\chi g_i^\top Q\nabla\chi
\le \tfrac12\chi^2\eta_i^2|\nabla t_i|_Q^2
+2|\nabla\chi|_Q^2.
\]
Conditional covariance Cauchy--Schwarz gives
\[
|c_i^\top Q\nabla t_i|
\le\sqrt{\operatorname{tr}(QS_i)\operatorname{Var}(k)}
\,|\nabla t_i|_Q.
\]
After scalar Young and absorption of half the covariance integral, the exact degree inequality yields the coefficient \(m\eta_i\) in (8). The cutoff error is \(4\int K|\nabla\chi|_Q^2\). It tends to zero because \(\int K<\infty\), already supplied by the candidate roots \(b_i=1\).

If the decision-gradient energy is finite, dominated convergence on the right and Fatou on the left prove (9). If it is infinite, the extended inequality is automatic. This passage does not presume integrability of \(Kg_i\), a vanished boundary flux, or a finite unconditional phase covariance.

## 3. Pair mass, mean gap, and covariance remainder

For the actual two-slot pair,
\[
M=mKZ\beta_0\beta_1
=\frac{mK(1-p)p}{\eta_0\eta_1Z}\le mpK.
\]
Its mean-score-gap contribution is exactly the two-slot Fisher energy. The remaining conditional covariance contribution is at most
\[
mp\sum_i\left[2\operatorname{tr}(Q)\int K+
m\int K\eta_i|\nabla t_i|_Q^2\right].
\]
Because each slot weight is at least \(p\), the gradient part is at most \(m\mathcal V_Q\). Thus the sharper \((1+m)\mathcal V_Q\) coefficient and the \(4mp\,\operatorname{tr}(Q)\int K\) remainder in (13) are correct.

For a distinct pair in the three-slot setting, its mean gap is bounded by the full Fisher energy, its mass is again at most \(mpK\), and the same covariance argument applies. Summing three pairs changes only the fixed constants. This is a posterior-pair statement; it does not identify a star posterior with an original opposite-color population.

## 4. Stable-order interpolation and actual kinetic scaling

Hölder with respect to the SAME finite positive pair measure gives the stated sigma moment for every \(0<\sigma<2\). Scalar Young preserves the factor \(pE\) in the remainder:
\[
\int |\Delta z|_Q^\sigma\,d\Pi
\le\varepsilon\mathcal V_Q+C_{\varepsilon,m,n,\sigma}pE.
\]
No factor \(p^{-1}\) is hidden in this step when \(m\) is fixed as declared.

For general covariance \(\Omega\), the choice
\[
Q=\frac{\Omega^{-1/2}LL^\top\Omega^{-1/2}}{\kappa^2},
\qquad \kappa=\|\Omega^{-1/2}L\|,
\]
gives exactly the normalized physical score
\[
|\Delta z|_Q=|L^\top\Omega^{-1}(z_0-z_1)|/\kappa
\]
and \(\mathcal V_Q=\kappa^{-2}\mathcal V_L\). Multiplying the interpolated estimate by \(\kappa^\sigma\) verifies (15). The physical mark-direction Fisher has not been replaced by a larger full-phase norm.

An independent observation seed remains a latent Gaussian mean. The proof only uses finite positive coefficient masses, so no additional high seed moment or posterior floor appears.

## 5. Exact scope

GPM supplies a valid payment for an actual KKT pair score-gap sigma moment. It does not prove that the true native mixed current has this form. Its final section correctly retains the complete large-mark obligation and the TNC30 instantaneous calibration. In particular, a pair-dependent small-mark restriction can lose the positive quadratic Fisher scaling; the static moment estimate does not restore that lost reserve.
