# Sublinear overlap and a linear tensor potential

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: SLP.
Status: **exact auxiliary identity and scalar aligned-current inequality;
not a kinetic closure; independent audit requested**.

The unweighted monomial and its third-derivative positivity were proposed
by /root. This note reconstructs that algebra, supplies a global weight
with a native fine face, and keeps the covariance-direction issue in
dimensions greater than one explicit. Unlike a quadratic coefficient
potential, the potential below is linear in the physical flux density.
No derivative of the physical coefficient is assumed or estimated.

## 1. Scalar velocity identity

Other phase coordinates are parameters in this subsection. Let
\(P_0,P_1>0\), \(N_i=A_iP_i\), and
\[
0<\ell\le A_i\le L<\infty.                                      \tag{SLP1}
\]
Initially take smooth functions with enough decay to justify the
displayed integrations. Approximation or cutoffs are allowed only when
the corresponding terms converge. In particular this note does not
assert a chain rule for arbitrary unsmoothed measure densities.

Choose \(a,b>0\), put \(a_0=a,a_1=b\), and suppose
\(p=a+b<1\). Define
\[
R(P)=P_0^aP_1^b,\qquad
s_i=\partial_v\log P_i,\quad
M=\sum_i a_i s_i,\quad S=\sum_i a_i s_i^2,
\]
\[
\bar A=\sum_i a_iA_i,\quad
M_A=\sum_i a_i A_i s_i,\quad
S_A=\sum_i a_i A_i s_i^2.                                    \tag{SLP2}
\]
Subscripts on \(R\) below are derivatives with respect to the colored
density arguments, not phase derivatives. The linear potential density
is
\[
\mathscr L=\sum_i N_iR_i=R\bar A,
\qquad p\ell R\le\mathscr L\le pLR.                           \tag{SLP3}
\]

Let \(\eta\) be an auxiliary common **pure velocity unit heat** parameter:
\(\partial_\eta P_i=P_i''\),
\(\partial_\eta N_i=N_i''\). The physical local action in this lemma is
\(\partial_tP_i=N_i''\). It need not be the complete physical equation.
For \(E=\int R\), \(\mathcal L=\int\mathscr L\), integration by parts gives
\[
E_{\rm phys}'=\frac12\partial_\eta\mathcal L+\frac12\mathcal T,
\quad
\mathcal T=\int\sum_{i,j,k}N_iR_{ijk}P_j'P_k'.                 \tag{SLP4}
\]
Indeed
\(\partial_\eta\mathcal L=\int N_iR_{ij}P_j''+
\int R_iN_i''\), and one integration by parts in each term gives
\(2E_{\rm phys}'-\mathcal T\). This cancellation includes every
derivative of \(N_i\); it is not an assumption that \(A_i\) is constant.

Direct differentiation of the monomial yields
\[
\frac{\sum_{i,j,k}N_iR_{ijk}P_j'P_k'}R
=\bar A M^2-\bar A S-2MM_A+2S_A.                              \tag{SLP5}
\]
Using
\(M^2\le pS\), \(|M_A|\le L\sqrt{pS}\),
\(\bar A\le pL\), and \(S_A\ge\ell S\), one obtains
\[
\mathcal T\ge c_p\int RS,
\qquad c_p=2\ell-3pL.                                       \tag{SLP6}
\]
The positive term \(\bar A M^2\) was retained in SLP5 and only then
discarded in this lower bound. Thus any fixed
\(0<p<\min(1,2\ell/(3L))\) gives a positive constant. This permits
arbitrary fixed ellipticity contrast by taking a sufficiently small
fixed exponent.

The common heat identity is
\[
\partial_\eta E=\int R(S-M^2),\qquad
(1-p)\int RS\le\partial_\eta E\le\int RS.                    \tag{SLP7}
\]
Consequently the backward physical action plus a reference copy
diffusion \(0\le a_*\le c_p/4\) satisfies
\[
-E_{\rm phys}'+a_*\partial_\eta E
\le-\frac12\partial_\eta\mathcal L
       -\frac{c_p}{4}\int RS.                               \tag{SLP8}
\]
The derivative on the right is genuinely a signed derivative of a
nonnegative potential comparable with the overlap. No coefficient
gradient estimate or small coefficient contrast is used.

## 2. A global weight and its exact errors

For phase \((x,v)\in\mathbb R^{2d}\), choose \(k>d\),
\(m>d/2\), and normalize the smooth positive probability density
\[
\omega(x,v)=C\langle v\rangle^{-d-k}
       \left(1+\frac{|x|^2}{\langle v\rangle^2}\right)^{-m},
\qquad \langle v\rangle=(1+|v|^2)^{1/2}.                     \tag{SLP9}
\]
Its integrability follows by first integrating \(x\): the velocity
marginal is a constant times \(\langle v\rangle^{-k}\).
Its first and second phase logarithmic derivatives are bounded.
In addition
\[
|v\cdot\nabla_x\log\omega|
\le 2m\frac{|v||x|}{\langle v\rangle^2+|x|^2}\le m.           \tag{SLP10}
\]
Set \(w=\omega^{1-p}\),
\(E_w=\int wR\), and \(\mathcal L_w=\int wR\bar A\).
Let primes still denote the one velocity direction of Section 1.
The **exact** weighted identities are
\[
\begin{split}
(E_w)'_{\rm phys}
={}&\frac12\partial_\eta\mathcal L_w
 +\frac12\int w\sum_{i,j,k}N_iR_{ijk}P_j'P_k'\\
&+\frac12\int w''R\bar A
 +\int w'R(\bar A M-M_A),
\end{split}                                                   \tag{SLP11}
\]
\[
\partial_\eta E_w=\int wR(S-M^2)+\int w''R.                    \tag{SLP12}
\]
For example, the two weight terms in the expansion of
\(\partial_\eta\mathcal L_w\) become
\(-\int w''R\bar A-2\int w'N_iR_{ij}P_j'\), after integrating
the term containing \(N_i'\) once more. The last contraction equals
\(R(\bar A M-M_A)\). This proves SLP11 without leaving an
uncontrolled coefficient derivative in a localization error.

Since
\[
|\bar A M-M_A|\le(1+p)L\sqrt{pS},
\]
bounded \(|w'|/w\), \(|w''|/w\) and Young's inequality give
\[
\boxed{
-(E_w)'_{\rm phys}+a_*\partial_\eta E_w
\le-\frac12\partial_\eta\mathcal L_w
       -\frac{c_p}{8}\int wRS+C_wE_w,
\quad 0\le a_*\le c_p/4.}
                                                                    \tag{SLP13}
\]
Here \(C_w\) depends only on the fixed exponent, ellipticity bounds,
and the displayed weight-derivative bounds. In particular it is not a
copy-age singularity or a derivative of the actual coefficient.

The common first-order physical transport piece
\(\partial_tP_i=-v\cdot\nabla_xP_i\) contributes exactly
\(\int Rv\cdot\nabla_xw\), hence at most \(C_wE_w\) in absolute
value by SLP10. A mixed transport term created by an observation
convolution is a separate term; this statement does not erase it.

## 3. Native fine face without a phase-volume bound

Put \(P=P_0+P_1\), \(u=P_1/P\), \(q=\min(a,b)>0\), and
\(r=\int Pu(1-u)\). Since
\(u^b(1-u)^a\le[u(1-u)]^q\), generalized Hölder with powers
\(q,p-q,1-p\) gives
\[
\boxed{
E_w\le r^q\left(\int P\right)^{p-q}
             \left(\int\omega\right)^{1-p}
=r^q\left(\int P\right)^{p-q}.}
                                                                    \tag{SLP14}
\]
Thus \(\mathcal L_w\le pL E_w\) has the same vanishing fine face.
No upper phase-density bound, bounded output volume, or inverse
conditional-density moment is used. If fine risk is known only after
averaging over a finite physical-time strip, concavity of \(r^q\)
gives the corresponding averaged bound. Fixed exponents precede the
native limit.

Conversely, any structural lower bounds for both positive copied
colored densities on a fixed phase compact give a positive weighted
coarse overlap there, because \(w\) is positive. This is only the
elementary coarse implication; it must be supplied by the actual
observation used in an application.

## 4. Full finite outer action has a favorable monotonicity bound

Suppose a genuine outer jump action, after the common observation, is
\(J_i=J_i^+-J_i^-\), with \(J_i^+\ge0\) and
\(J_i^-\le K P_i\). This holds for the exact physical marks
\(|z|>R_0\), with
\(K=L_{\rm row}\nu\{|z|>R_0\}<\infty\), because the outgoing
rate is bounded before convolution and convolution is positive.
Every actual outer receiver is kept. Since \(R_i>0\) and
\(\sum_iP_iR_i=pR\),
\[
\int w\sum_iR_iJ_i\ge-pK E_w.                                \tag{SLP15}
\]
Thus its backward bad part is at most \(pK E_w\). There is no
translation comparison of \(w\), no row evaluated at a receiver,
and no tail moment hidden in SLP15. If \(R_0\) moves to zero,
the clock \(K\asymp R_0^{-\sigma}\) still has to be handled;
SLP15 is not an integrability assertion for a moving cutoff.

## 5. Matrix algebra and the exact direction limitation

For \(d>1\), let \(N_i=P_iA_i\) with symmetric matrices
\(\ell\operatorname{Id}\le A_i\le L\operatorname{Id}\).
Now \(s_i=\nabla_v\log P_i\),
\(M=\sum a_is_i\), \(S=\sum a_i|s_i|^2\), and
\(\bar A=\sum a_iA_i\). The third contraction is
\[
\frac1R\sum_{i,j,k,\alpha,\beta}
 N_i^{\alpha\beta}R_{ijk}
 (\partial_\alpha P_j)(\partial_\beta P_k)
=M^T\bar A M-\sum_i a_i s_i^T\bar A s_i
 -2M\cdot\sum_i a_iA_is_i+2\sum_i a_i s_i^TA_is_i.
                                                                    \tag{SLP16}
\]
The same lower bound \(c_pS\) follows. This is an actual
matrix-ellipticity estimate and not a simultaneous diagonalization of
the color matrices.

However, the matching derivative is a **matrix covariance-parameter
divergence**. Write \(\Theta\) for half the auxiliary Gaussian velocity
covariance, with directional convention
\(\partial_{\Theta;B}P=B:D_v^2P\). If
\(\mathcal L_{\alpha\beta}=
\int w\sum_iN_i^{\alpha\beta}R_i\), the derivative replacing
\(\partial_\eta\mathcal L_w\) in SLP11 is
\[
\operatorname{Div}_{\Theta}\mathcal L
=\sum_{\alpha,\beta}
\partial_{\Theta_{\alpha\beta}}\mathcal L_{\alpha\beta},       \tag{SLP17}
\]
where off-diagonal derivatives are paired according to the directional
convention above. The exact weighted matrix identity retains
\(\frac12\int R\bar A:D_v^2w\) and
\(\int R\nabla_vw\cdot
(\bar A M-\sum_i a_iA_is_i)\) as its weight errors.

In general SLP17 is **not** the derivative of
\(\operatorname{tr}\mathcal L\) along \(\Theta=\eta\operatorname{Id}\).
The mixed tensor indices matter. Nor is the pure velocity heat
parameter in Section 1 the same as a correlated kinetic copy age.
A scalar aligned identity alone does not settle either issue.

## 6. Research status and next exact calculation

The new established interface is SLP13 with the native global fine
bound SLP14. The available FST fixed Student observation supplies
bounded scalar or matrix \(A_i\) and retains a genuine physical
source fine-face payment, but it also has an explicit mixed transport
flux. The latter has not been absorbed here. A natural moving physical
cutoff changes the flux tensor itself, even at fixed physical law and
fixed observed densities; linearity of \(\mathscr L\) makes its shell
derivative transparent, but does not by itself prove cancellation.

The next action is to keep that shell derivative and the full outer
entropy action in the same formula, and separately to match SLP17 to
the genuine kinetic covariance geometry. Until those obligations are
resolved, this is an auxiliary local current lemma, not a target
Hölder theorem or an unrestricted nonlocal communication estimate.

### Sources and provenance

- Parent proposal for the monomial and unweighted SLP4--7, 9 November
  2026 research window; all formulas reconstructed in this note.
- `fixed_segment_tensor_native_coarse_refit.md` (FST), current source
  `59d39643e1bcfea79a06556ecbedca48b80b5d34`: exact physical tensor and
  bounded fixed-Student coefficient ratios.
- `fixed_physical_time_potential_rectangle_closing_criterion.md`
  (FPRC), `69127e75d8c458e52af236d9be511b51efe55ca8`: conditional
  rectangle criterion; it requires an actual matching copy derivative.
- `natural_cutoff_tensor_positive_shell_boundary.md` (NSB): the
  moving-shell issue to be recalculated for this linear potential.

All original-law, full-tail, true-exit, fixed-parameter, and classical
target requirements remain in force. None is replaced by this algebra.
