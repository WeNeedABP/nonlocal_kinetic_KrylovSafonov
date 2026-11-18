# SCF30 — Equal contact gradients retain Gaussian Fisher; unequal gradients can cancel it

**Version 1, 18 November 2026.** This is an exact local Gaussian/second-order calibration of the exponential-height limit of VHP30. It proves a useful consequence of exact sharp-contact gradient equality. It is NOT a full original stable-mark theorem and not a quantitative near-contact estimate for an arbitrary evolving posterior.

The distinction matters: an affine local height can cancel a Gaussian physical Fisher contribution, while its global continuation and the complete stable tail may supply a separate reserve. No such tail is dropped in a claimed target proof here.

## 1. Two Gaussian point priors and an exact entropy derivative

Let \(\Gamma\) be positive definite on the phase space, and take
\[
 f_0(y)=\pi_0G_\Gamma(y-z_0),\qquad
 f_1(y)=\pi_1G_\Gamma(y-z_1),\qquad
 \pi_0+\pi_1=1,\quad \pi_i>0.
\]
Put \(L=z_1-z_0\), \(d=\Gamma^{-1}L\), and
\[
 z^2=L^{\mathsf T}\Gamma^{-1}L.
\]
For \(0<p<1/2\), set \(a=1-2p\),
\[
 R=(f_0+f_1)^a f_0^pf_1^p,\qquad E=\int R,\qquad
 Q=-z\,\partial_z\log E .
\]
At fixed \(\pi_i\), the integrated risk depends on \(\Gamma,L\) only through \(z\). The case \(z=0\) is obtained by continuity.

After translating and whitening, the only nontrivial coordinate is standard Gaussian. Thus
\[
 E=(\pi_0\pi_1)^p e^{-z^2/8}
 \mathbb E\left[
  \left(\pi_0e^{-zY/2}+\pi_1e^{zY/2}\right)^a
 \right],\qquad Y\sim N(0,1).
 \tag{1}
\]
Let \(u=f_1/(f_0+f_1)\), and let \(\mathbb E_R\) mean expectation with density \(R/E\). Write \(M=2u-1\). Gaussian integration by parts gives
\[
 \mathbb E_R(YM)
  =\frac z2[1-2p\,\mathbb E_RM^2].
\]
Differentiating (1) therefore gives the exact identity
\[
 \boxed{\quad
 \frac Q{z^2}
   =\frac p2[1+(1-2p)\mathbb E_R(2u-1)^2].
 \quad}                                                     \tag{2}
\]
In particular,
\[
 \frac p2\le\frac Q{z^2}\le p(1-p)\le\frac14 .
 \tag{3}
\]
The calculation is uniform in the color mass ratio; no balanced posterior assumption is made.

## 2. Physical covariance and equal/opposite height slopes

Let \(C\succeq0\) be an infinitesimal physical covariance matrix. Consider the local affine heights
\[
 H_0(\xi)=H_0(z_0)+s\cdot(\xi-z_0),\qquad
 H_1(\xi)=H_1(z_1)-s\cdot(\xi-z_1).
\]
The initial constant height factors can be absorbed into the positive masses \(\pi_i\).
With \(k>0\), use exponential weights \(e^{-kH_i}\), and put
\[
 A=ks.
\]
**Sign convention:** \(A\) is the NEGATIVE logarithmic weight slope of color 0:
\(e^{-k(H_0(\xi)-H_0(z_0))}=e^{-A\cdot(\xi-z_0)}\).
Color 1 has the opposite coefficient.

Under an infinitesimal Gaussian physical increment of covariance \(Cdt\), exponential tilting gives both masses the SAME growth factor
\(\exp(A^{\mathsf T}CA\,dt/2)\). Their means become
\(z_0-CA\,dt\) and \(z_1+CA\,dt\), and their common covariance becomes \(\Gamma+Cdt\).
Consequently
\[
 D_{\rm phys}\log E
 =\frac12|A|_C^2
   -\frac{2Q}{z^2}\langle A,d\rangle_C
   +\frac{Q}{2z^2}|d|_C^2 .
 \tag{4}
\]
Here \(|v|_C^2=v^{\mathsf T}Cv\). Completing the square yields
\[
 \boxed{\quad
 D_{\rm phys}\log E
 =\frac12\left|A-\frac{2Q}{z^2}d\right|_C^2
   +\frac{Q}{2z^2}
        \left(1-\frac{4Q}{z^2}\right)|d|_C^2 .
 \quad}                                                     \tag{5}
\]
The frozen-height physical contribution is
\[
 F_C=\frac{Q}{2z^2}|d|_C^2 .
\]
Equations (3) and (5) prove
\[
 \boxed{\qquad
 D_{\rm phys}\log E\ge(1-2p)^2F_C .
 \qquad}                                                    \tag{6}
\]
Thus arbitrary equal/opposite affine native height slopes retain a uniform fraction of the frozen Gaussian Fisher, even at very rare posterior proportions.

If the actual backward observation covariance contributes
\(d\Gamma/dt=-B\), \(B\succeq0\), its exact contribution is
\[
 D_{\rm copy}\log E=-\frac{Q}{2z^2}|d|_B^2.
 \tag{7}
\]
For example, \(B\preceq(1-2p)^2C\) makes the total local current nonnegative. In a stable argument, the physical covariance in this calibration would have to be supplied by a proved finite-mark reserve; (6) does not assert that substitution.

## 3. Why exact sharp contact has the required equal/opposite slopes

Let \(U\) be differentiable at two points \(z_0,z_1\), and suppose a translation-invariant modulus \(\Psi\), differentiable at \(L=z_1-z_0\), obeys
\[
 U(z_1')-U(z_0')\le\Psi(z_1'-z_0')
\]
near the pair, with equality at \((z_0,z_1)\). Differentiating the nonnegative deficit at its zero gives
\[
 \nabla U(z_0)=\nabla U(z_1)=\nabla\Psi(L).
 \tag{8}
\]
The statement applies to the relevant native velocity components whenever those derivatives of the actual gauge exist.

On the low and high branches, the folded own heights are
\(H_0=U\) and \(H_1=1-U\), respectively. Thus
\[
 \nabla H_0(z_0)=-\nabla H_1(z_1).
 \tag{9}
\]
This is exactly the condition of Section 2. It is an equal-magnitude restriction, not an opposite-orientation restriction on the raw field gradients.

The classical approximation to a sharp profile need not have exact contact at every later posterior pair. Equations (8)--(9) may not be asserted at near-contact points without an additional estimate.

## 4. Exact mismatch formula

For general local affine coefficients, write
\[
 A_0=k\nabla H_0=A+B_0,\qquad
 A_1=k\nabla H_1=-A+B_0 .
\]
Here the mismatch is
\[
 B_0=\frac k2(\nabla H_0+\nabla H_1).
\]
Let
\[
 \vartheta_i=\frac1E\int R[p+a u_i],\qquad
 t=\vartheta_0-\vartheta_1,\qquad |t|\le a.
\]
Translation invariance removes the common center motion. The exact physical derivative is
\[
 \begin{split}
 D_{\rm phys}\log E
 &=\frac12|A|_C^2+\frac12|B_0|_C^2
       +t\langle A,B_0\rangle_C\\
 &\quad-\frac{2Q}{z^2}\langle A,d\rangle_C+F_C .
 \end{split}                                                \tag{10}
\]
Set \(r=Q/z^2\) and complete the square in \(A-2rd\). The remaining cross term is \(2tr\langle d,B_0\rangle_C\). For every \(\eta>0\), Young's inequality gives
\[
 \boxed{\quad
 D_{\rm phys}\log E
 \ge[(1-2p)^2-\eta]F_C
       -\frac{2p(1-p)}{\eta}|B_0|_C^2 .
 \quad}                                                     \tag{11}
\]
To check the constant, the completed square leaves
\(\frac12(1-t^2)|B_0|_C^2\ge0\); then
\[
 2|t|r|d|_C|B_0|_C
 \le\eta\frac r2|d|_C^2
       +\frac{2t^2r}{\eta}|B_0|_C^2,
\]
and \(r\le p(1-p)\).
The mismatch coefficient is therefore \(O(p)\) for fixed \(\eta\).

Equation (11) identifies a concrete quantity for a future genuine near-contact estimate. It does not control that quantity by the existing native paired-second-difference clock.

## 5. Unequal slopes really can cancel the local physical Fisher

The equal-gradient restriction is substantive. Let \(\pi_1\downarrow0\), while keeping a fixed Gaussian separation and covariance. The raw risk, after its harmless rare-mass factor, tends to
\(f_0^{1-p}f_1^p\).
For arbitrary affine coefficients \(A_0,A_1\), the local physical logarithmic derivative tends to
\[
 \frac12\left[
 (1-p)|A_0-pd|_C^2
 +p|A_1+(1-p)d|_C^2
 \right].
 \tag{12}
\]
It vanishes at
\[
 A_0=pd,\qquad A_1=-(1-p)d.
 \tag{13}
\]
The backward copy still contributes
\(-p(1-p)|d|_B^2/2\). These slopes have the SAME orientation as (9), but unequal magnitudes unless \(p=1/2\). Calling \(A_i\) the positive logarithmic weight slope would reverse the convention and give an incorrect sign comparison.

Equation (12) is a local diagnostic. Extending those affine heights over all physical marks can violate the sharp far-field range and can create an infinite favorable Gaussian incoming tail under a stable generator. It is not a complete stable-row or target counterexample.

## 6. Finite-scale limitations

A small global Hölder contact deficit alone does not bound the gradient mismatch in (11). High-frequency odd perturbations can have a small amplitude and a large derivative, while their paired second difference at a chosen center is exactly zero. A correct native extension must therefore keep finite original height increments, the actual source geometry, or a separately proved averaged estimate.

What is established here is the exact contact-compatible Fisher retention (6), its precise mismatch error (11), and the failure of a purely local unrestricted-height replacement (12). The full stable, evolved-population, true-receiver argument remains open.
