# SC-SCF30-A1 — Review of the contact-compatible Gaussian Fisher calibration

**18 November 2026. Reviewer:** `/root/repository_identity`.

**Source:** SCF30 v1, blob `3401120582cbbfda9dae3f79984671181e4d4796`, intended path `research/2026-11-18-afternoon-continuation/notes/communication_sharp_contact_gaussian_fisher_calibration.md`.

**Verdict:** no gap found in the exact local Gaussian/second-order calibration. This review also notes that equality of the native gradients follows from a common translation even when the separation gauge is not differentiable.

## 1. Integrated binary-power derivative

After centering and whitening the two means, the common Gaussian factor in the raw risk is exactly
\[
 g(y)e^{-z^2/8}
 [\pi_0e^{-zy/2}+\pi_1e^{zy/2}]^{1-2p}
 (\pi_0\pi_1)^p.
\]
Thus source equation (1) has the correct Gaussian exponent and no missing mass power.

With \(M=2u-1\), one has
\[
 \partial_yM=(z/2)(1-M^2),\qquad
 \partial_y\log(\text{non-Gaussian factor})=(1-2p)(z/2)M.
\]
Gaussian integration by parts consequently gives
\[
 E_R(YM)=\frac z2[1-2pE_RM^2].
\]
Differentiating the displayed integral then gives exactly
\[
 Q/z^2=\frac p2[1+(1-2p)E_RM^2]\in[p/2,p(1-p)].
\]
These identities hold for every positive color ratio, and their \(z=0\) limits are regular.

## 2. Physical covariance and equal/opposite slopes

For the coefficient \(A=ks\) defined by the negative logarithmic weight slope, Gaussian tilting changes the two means by \(-CA\,dt,+CA\,dt\), multiplies both masses by \(\exp(|A|_C^2dt/2)\), and adds \(Cdt\) to their common covariance.

Writing \(d=\Gamma^{-1}L\), the derivative of the squared normalized separation is
\[
 \frac d{dt}(L^T\Gamma^{-1}L)
       =4\langle A,d\rangle_C-|d|_C^2.
\]
The resulting derivative is therefore source (4), with the stated signs. Completing its square and using \(Q/z^2\le p(1-p)\) proves the retained fraction
\[
 D_{\rm phys}\log E\ge(1-2p)^2F_C.
\]
The backward covariance contribution is negative and equals \(-F_B\). It is correctly included separately.

## 3. General mismatch and rare-color calibration

For \(A_0=A+B_0\), \(A_1=-A+B_0\), the common center displacement drops out by translation invariance. The mass derivatives are weighted by the actual Euler fractions
\[
 \vartheta_i=E_R[p+(1-2p)u_i],\quad
 \vartheta_0+\vartheta_1=1,\quad
 |\vartheta_0-\vartheta_1|\le1-2p.
\]
This reconstructs source (10).

Completing the square leaves
\[
 \tfrac12|A-2rd+tB_0|_C^2
 +\tfrac r2(1-4r)|d|_C^2
 +\tfrac12(1-t^2)|B_0|_C^2
 +2tr\langle d,B_0\rangle_C,
 \qquad r=Q/z^2.
\]
Young's inequality with \(\eta F_C\) and \(r\le p(1-p)\) gives precisely
\[
 D_{\rm phys}\log E
 \ge[(1-2p)^2-\eta]F_C
       -[2p(1-p)/\eta]|B_0|_C^2.
\]
The factor \(p\) in the mismatch cost is valid.

As \(\pi_1\downarrow0\), the mass-normalized risk and its relevant derivatives converge to those of \(f_0^{1-p}f_1^p\). Gaussian domination justifies the derivative passage at fixed separation and fixed slopes. The exact limit is
\[
 \frac12\bigl[(1-p)|A_0-pd|_C^2
                 +p|A_1+(1-p)d|_C^2\bigr],
\]
which vanishes at the stated unequal coefficients. The negative backward-copy term remains. This is a local diagnostic, not a stable-tail counterexample.

## 4. Exact contact does not require a differentiable gauge for gradient equality

Source (8), including identification with \(\nabla\Psi(L)\), is valid under its stated differentiability hypothesis.

For the equality of the two **native velocity gradients** needed in the Fisher calculation, that hypothesis can be weakened. If simultaneous velocity translation leaves the separation cost unchanged and the pair has exact contact, then
\[
 w\longmapsto
 \Psi(z_1-z_0)-[U(z_1+w)-U(z_0+w)]
\]
is nonnegative and vanishes at zero. Whenever the two field derivatives exist, its derivative at zero is zero, giving
\[
 \nabla_vU(z_0)=\nabla_vU(z_1).
\]
No derivative of \(\Psi\) occurs. On the two own-color fold branches this is exactly
\(\nabla_vH_0=-\nabla_vH_1\).

This observation covers a nondifferentiable kinetic gauge at zero velocity separation. It does not supply quantitative stability at a positive contact deficit.

## 5. Scope

The source correctly distinguishes an infinitesimal Gaussian physical covariance from the actual full stable operator. A valid stable application needs a compatible complete finite-mark reserve, the actual covariance derivative, all height changes, and true receiving terms.

ODP30 gives an explicit obstruction to estimating the derivative mismatch pointwise from a small contact deficit and the two sending-point paired clocks. FDI30 instead records a finite-amplitude inequality and its all-order stable interpolation under an expressly retained quadratic reserve. Neither note supplies the missing integrated native theorem.
