# Adaptive folded regularization: a weighted coefficient clock and its scale gate

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: AFR.
Status: **auxiliary calculation and frozen scaling obstruction; independent audit requested**.

This note records precisely what changes if the FPR smoothing height is
proportional to its positive corrected folded height. All stochastic claims
below refer to the SAME resulting row. They are not changes of measure from
the older deterministic-epsilon FPR law.

## 1. Classical same-law hypotheses

Write \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\), and
\(D_wF=F(z+w)+F(z-w)-2F(z)\), with velocity translation understood.
Let a classical field \(U\) satisfy
\[
TU+L_kU=f,\qquad
T=\partial_t+v\cdot\nabla_x,\qquad
L_kU=\tfrac12\int D_wU\,k(t,z,w)\nu(dw),
\quad \lambda\le k\le\Lambda,\quad k(w)=k(-w).
\]
The equation is used only before an actual stopping time within its
equation region, and its complete receiving field is retained.

Set \(H=\min(U,1-U)\). Assume a prescribed correction gives
\(G=H+B\alpha Q\ge\alpha Q\ge\alpha>0\), and that
\[
|f|\le c_fG,\qquad
|\mathcal A_q Q|\le C_QQ,\qquad
E G_0\le C_0\alpha.
\tag{AFR1}
\]
Here \(\mathcal A_q=T+L_q\). The Lyapunov bound must hold on the
actual row below; a bound uniform over the structural row class suffices.
Its localization and true-exit passage are retained as hypotheses.
The NRH pointwise gauge supplies this correction for its stated ancient
field; a classical prelimit must separately retain that correction and
the source/exit costs. No derivatives of the ancient continuous limit
are asserted here.

Let \(R(t)>0\) and \(c(t)>0\) be deterministic continuous functions, with
finite bounds on the fixed strip under consideration. Define
\[
r_R(w)=R^\sigma\min\{|w|^2/R^2,1\},\qquad
J=\int r_R(w)\nu(dw)
=|S^{d-1}|\left(\frac1{2-\sigma}+\frac1{\sigma}\right).
\tag{AFR2}
\]
The value of \(J\) is independent of \(R\). Use the pointwise row
\[
q=m-\frac{\Lambda}{2}
 \psi\!\left(\frac{D_wH}{c(t)G\,r_{R(t)}(w)}\right),
\quad
m=\frac{\Lambda+\lambda}{2},\quad
\psi(a)=\frac a{\sqrt{1+a^2}}.
\tag{AFR3}
\]
It remains even, continuous at each nonzero mark when the field is
continuous, and belongs to \([\lambda/2,\Lambda+\lambda/2]\).
Assume the common-family/localized martingale realization for this exact
row. For a fixed bounded classical field the fixed-generator argument
of CPB §3 applies, with the strictly positive state-dependent denominator.
This statement does not automatically give a uniform classical-prelimit
gauge or an unstopped native range estimate.

## 2. Folded coercivity and the weighted coefficient action

Let \(s(U)=1\) below and at \(1/2\), and \(-1\) above it, and put
\[
R_w^{\rm fold}=s(U)D_wU-D_wH\ge0,\qquad
A_H=\int|D_wH|\nu(dw),\qquad
R_H=\int R_w^{\rm fold}\nu(dw).
\]
The FPR comparison is now
\[
(q-k)D_wH
\le-\frac{\lambda}{2}|D_wH|
    +\frac{\Lambda}{2}cG r_R(w).
\]
Consequently concave Tanaka gives
\[
dG=dM-dK+a_tdt,\qquad
dK\ge\left(\frac{\lambda}{4}A_H+
                \frac{\lambda}{2}R_H\right)dt,
\tag{AFR4}
\]
where the residual \(|f|-s(U)f\) is absorbed into the nonnegative clock,
and one may take
\[
a_t=|f|+\frac{\Lambda J}{4}c(t)G+B\alpha\mathcal A_qQ,
\qquad
|a_t|\le b(t)G,\quad
b(t)=c_f+BC_Q+\frac{\Lambda J}{4}c(t).
\tag{AFR5}
\]
Because \(|D_wU|\le |D_wH|+R_w^{\rm fold}\), the same clock still pays
\((\lambda/4)A_Udt\). Possible cusp/local-time terms remain favorable.
The full folded integrals are interpreted by the finite-annulus/Tanaka
passage used in CPB, rather than assumed pointwise finite at a cusp.

Define
\[
A_t=\int_0^t\frac{dK_s}{G_{s-}},\qquad
B_t=\int_0^t b(s)ds.
\]
The integrating-factor argument from NRH gives
\[
e^{A_t-B_t}G_t\text{ is a nonnegative supermartingale},\qquad
Ee^{A_T}\le C_0e^{B_T}.
\tag{AFR6}
\]
Stopped versions use the true value and the retained localization premise.

The elementary inequality \(\psi(a)^2\le |a|\) now gives the exact new
coefficient estimate
\[
\begin{aligned}
\int r_{R(t)}(w)|q-m|^2\nu(dw)
&\le \frac{\Lambda^2}{4c(t)G}A_H,\\
\int_0^T c(t)\int r_{R(t)}|q-m|^2\nu(dw)dt
&\le\frac{\Lambda^2}{\lambda}A_T.
\end{aligned}
\tag{AFR7}
\]
Thus the latter weighted action has exponential moment at parameter
\(\lambda/\Lambda^2\), with bound \(C_0e^{B_T}\).
Since \(q,m\ge l=\lambda/2\),
\[
(\sqrt q-\sqrt m)^2\le\frac{|q-m|^2}{4l},
\]
so the corresponding WEIGHTED Hellinger action has the same conclusion,
with its displayed additional constant. This is not the unweighted
likelihood action of the full infinite-activity path law.

For example, on \(|w|\ge aR(t)\),
\[
\int(\sqrt q-\sqrt m)^2\,1_{\{|w|\ge aR\}}\nu(dw)\,dt
\le
\frac{\Lambda^2}{2\lambda^2c(t)R(t)^\sigma
                         \min(a^2,1)}\,dA_t.
\tag{AFR8}
\]
This inequality is useful only with its time-dependent multiplier retained.

## 3. The directed copy-scale tradeoff is explicit

For genuine copy age \(\tau=L-t\), choose \(R(t)=\tau^{1/\sigma}\).
The posterior's relative second score has size \(R^{-2}\). On each
fixed bounded mark range \(|w|\le c_0R\), relative translation comparison
and the symmetric Taylor remainder therefore bound its paired second
difference by \(C_{c_0}|w|^2R^{-2}u(1-u)\).
This is a local mark estimate: arbitrary large translations can move a
tiny posterior to order one, so it is not a global bound by a constant
times \(u(1-u)\). Outer tails need their own exact receiving comparison.
Using (AFR7) or its absolute-value analogue on the stated bounded mark
range leaves the factor
\[
\frac1{c(t)R(t)^\sigma}=\frac1{c(t)\tau}.
\tag{AFR9}
\]
Conditional priors and any remaining posterior factor must still be
proved separately; (AFR9) is only the scale factor in such an estimate.

Taking \(c(t)=c_*/\tau\) makes (AFR9) bounded. On the truncated directed
strip \(\delta\le\tau\le L\), however, (AFR5)--(AFR6) then cost
\[
B_T\ \ge\ \frac{\Lambda Jc_*}{4}\log(L/\delta),
\qquad
C_0e^{B_T}
=C_0e^{(c_f+BC_Q)T}(L/\delta)^{\Lambda Jc_*/4}.
\tag{AFR10}
\]
For fixed positive \(\delta\) this is a valid same-law estimate. It has
no uniform fine-face limit. In particular it is not legitimate to use the
bounded factor in (AFR9) while dropping (AFR10).
On a single cell of duration comparable to \(R^\sigma\), the constants
are finite and structural when \(c=c_*/R^\sigma\); this alone does not
telescope infinitely many cells.

## 4. A frozen FPR example still forces the copy-age factor

Here is a scaling corollary of FRC, with the adaptive denominator itself.
It shows why a scale-free pointwise current bound cannot replace (AFR9).
It is not a native counterexample.

Work in dimension one with the exact genuine kinetic copy. FRC proves that
its age-one density \(g\) has some \(a\ne0\) for which
\[
D=\frac{g_{vv}(a,0)}{g(a,0)}
  -\frac{g_{vv}(0,0)}{g(0,0)}\ne0.
\]
At age \(\tau\), put \(\rho=\tau^{1/\sigma}\).
Give tag zero mass \(1/2\) at \((0,0)\), and tag one mass \(1/4\) at each
\((\pm a\tau\rho,0)\). The copied posterior is the age-one posterior in
the variables \((x/(\tau\rho),v/\rho)\). At the central readout it has
zero first velocity derivative and nonzero second derivative
\(u(1-u)D/\rho^2\).

Fix \(c>0\). Choose a smooth spatial \(\chi_\tau\in[0,1]\), zero near
the central atom and one near the other two. Choose a smooth bounded
nonnegative compactly supported \(\phi\), equal to \(v^2\) near zero,
with \(c\|\phi\|_\infty\le1/4\), and let
\[
U_{\alpha,\tau}(x,v)
=\alpha+(1-2\alpha)\chi_\tau(x)
 +\operatorname{sign}(D)c\alpha\phi(v).
\tag{AFR11}
\]
For sufficiently small \(\alpha\) it takes values in \([0,1]\).
At each source fiber the fold stays on one branch for every velocity.
Consequently
\[
A_H(0,x_i,0)=A_U(0,x_i,0)
=c\alpha A_\phi(0),\qquad
G(0,x_i,0)\asymp\alpha,
\tag{AFR12}
\]
for \(G=H+B\alpha Q\), \(Q=(1+|x|^2+|v|^2)^{\beta/4}\), fixed \(B\ge1\).
Thus \(A_H/G\le C_c\) at all three atoms and under every copied
conditional mixture of them, uniformly in \(\alpha,\tau\).

Use the adaptive row (AFR3) with \(R=1\), so its denominator is
\(cG\min(|w|^2,1)\). On all sufficiently small nonzero marks the two
source-fiber folded second differences have opposite signs and size
\(2c\alpha w^2\). Since the source heights are \(\alpha(1+BQ(x_i,0))\),
the row contrast tends, as \(\tau\downarrow0\), to a fixed nonzero
contrast with the sign of \(D\). It is bounded away from zero for all
small \(\tau\).

At the central readout, on marks \(w=\rho z\), with \(z\) in a fixed
sufficiently small nonzero annulus, the copied posterior's paired
increment is \(u(1-u)D z^2+O(z^4)\). The paired positive current is
therefore bounded below by \(c_1z^2\); at that central readout its retained
negative square and every fixed bounded common source square are
\(O(z^4)\). Near the center a first derivative need not vanish: a rescaled
readout neighborhood of radius \(e\) contributes an additional
\(O(e^2z^2)\) negative square. First fix the small nonzero mark annulus,
then shrink that readout neighborhood so these extra terms leave a
positive lower bound throughout it. These choices are independent of
\(\alpha,\tau\). Integrating in that neighborhood and annulus gives
\[
\int_{\rm local\ readout}\int_{\rho\,{\rm annulus}}
                 (\text{paired current})_+\nu(dw)\,P_\tau(dz)
\ge c_2\rho^{-\sigma}=\frac{c_2}{\tau}.
\tag{AFR13}
\]
The current for the frozen live values \(\alpha,1-\alpha\) differs by
the factor \((1-2\alpha)^2\), so the same uniform lower bound persists.
All constants in (AFR12)--(AFR13) may depend on the fixed \(c,B,\phi\)
and structural parameters, but not on the shrinking copy age.

This defeats a uniform pointwise/local-positive-part estimate of this
current by \(C A_H/G\), even for adaptive regularization. The factor
\(1/\tau\) cannot be removed solely from a frozen row identity.
At the source anchors \(TU=v(1-2\alpha)\chi_\tau'=0\) instantaneously.
Across the connecting spatial transition its transport derivative is
large. The example does not satisfy a small native source/transport
budget over a time interval, so it neither contradicts AFR6 nor CPB
nor the original target.

## 5. Precise next use-point

The adaptive row supplies a genuine exponential WEIGHTED coefficient
action on its own law. It removes the old amplitude-only FRC mechanism
at fixed age, but it does not provide a scale-uniform current absorption,
an unweighted full-path likelihood, or a free fine-face limit. A next
successful estimate must retain temporal transport or a signed
cross-scale term and its actual prior; (AFR10) and (AFR13) are explicit
tests for that estimate.

Exact sources:
- NRH, \`native_relative_folded_height_exponential_clock.md\`,
  blob \`7ba22c6e64b07a5dc6cb1b6db5f0f2ba3de0e714\`;
- FRC, \`frozen_folded_row_relative_curvature_obstruction.md\`,
  blob \`2a420bb621c7b62e7287e01b4a9bdf37da5f0af0\`;
- FPR, \`research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md\`,
  blob \`7c1ff7b4ed5a69584c75f81e158f04698308def3\`;
- CPB, \`classical_prelimit_common_folded_transport_bridge.md\`, especially
  §§2--4 for fixed-classical realization and finite-annulus folded passage;
- SFC, \`research/legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md\`,
  blob \`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967\`.

Version record: v1 is preserved at
\`../versions/adaptive_folded_regularizer_weighted_coefficient_clock_v1.md\`,
blob \`d85bc1f465f6e9be7e433db7273b39e66904d8e4\`. This revision restricts
the relative posterior score to its valid bounded mark range and records
the output-neighborhood contribution to the negative square in AFR13.

