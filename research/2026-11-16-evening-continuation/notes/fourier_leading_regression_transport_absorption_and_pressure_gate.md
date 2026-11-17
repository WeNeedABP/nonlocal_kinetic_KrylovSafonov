# Leading transport absorption for the actual affine-velocity regression

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **LTA26**, version 1.
Status: complete scoped refinement; independent audit requested.
The centered-pressure current and the exact native coarse-face timing
remain open.

This is a consequence of the SAME ordinary natural law and the
dimension-one, \(\sigma>1\) affine-velocity regression in BCV26.
It combines its two leading transport terms before estimating them.
For a ridge no larger than a structural multiple of the position-noise
width, those terms are paid by the already-retained full collision
dissipation. Only the centered third-moment current remains.
No all-time scalar-risk coercivity or zero-ridge limit is asserted.

## 1. Exact law, moments, and frozen parameters

Use BCV26 v2 Sections 7--8, blob
`8be4e3e3899e49b9e9d41c6d86144feef922d328`, on the SAME ordinary
conservative natural law and its fixed-future harmonic field \(0\le U\le1\).
The dimension is one and \(1<\sigma<2\). Its full natural moment
estimate permits a fixed \(3<p_0<1+2\sigma\), so every transport
flux below is integrable. The original increment-even row, canonical
ground drift, full receiving tails, and true constant reset are unchanged.

At fixed positive \(\epsilon,\rho\), observe
\(Y=X+\epsilon Z_x\), with Student density
\(k_\epsilon(z)=c\epsilon^{-1}(1+z^2/\epsilon^2)^{-p}\),
\(p>1/2\). Use the exact current affine optimizer
\[
 u=E_yU,\quad \bar v=E_yV,\quad
 s=E_y(V-\bar v)^2,\quad c_v=E_y[(U-u)(V-\bar v)],
\]
\[
 b=\frac{c_v}{s+\rho},\qquad
 a=u-b\bar v,\qquad F=a+bV,\qquad e=U-F,
\]
and
\[
 R_\rho=E e^2+\rho\int m b^2.
                                                        \tag{LTA1}
\]
Both parameters are held fixed when computing physical currents.
The normal equations are \(E_y e=0\) and
\(E_y[e(V-\bar v)]=\rho b\).

BCV28 and BCV30 give structural constants \(C_0,c_0>0\) such that
\[
 C_\rho\le C_0R_\rho+W_U
                 -c_0 E[b(Y)^2\langle V\rangle^2],
                                                        \tag{LTA2}
\]
\[
 T_\rho=2\int m\{\rho b\,\partial_yu
            -\rho b^2\,\partial_y\bar v
            +H\,\partial_yb\},
 \qquad H=E_y[e(V-\bar v)^2].                            \tag{LTA3}
\]
All terms use the current optimizer and the same actual posterior.

## 2. The exact risk-weighted score identity

Let
\[
 \ell_y(X)=\partial_y\log k_\epsilon(y-X),\qquad
 |\ell_y(X)|\le p/\epsilon .
\]
Differentiating only the observation kernel gives
\[
 \partial_yu=E_y[(U-u)\ell_y],\qquad
 \partial_y\bar v=E_y[(V-\bar v)\ell_y].
\]
Consequently the combination appearing in LTA3 is EXACTLY
\[
 D:=\partial_yu-b\,\partial_y\bar v
       =E_y[e\,\ell_y],
 \qquad |D|^2\le(p^2/\epsilon^2)E_y e^2.                \tag{LTA4}
\]
There is no derivative of \(b\) in this identity: the displayed
combination is formed before differentiating the predictor itself.
The error is measured by the actual regression residual, not by the
larger raw-position variance.

Young's inequality and \(E_y\langle V\rangle^2\ge1\) imply
\[
 2\rho|bD|
 \le \frac{c_0}{2}b^2E_y\langle V\rangle^2
       +\frac{2p^2}{c_0}\frac{\rho^2}{\epsilon^2}E_y e^2.
                                                        \tag{LTA5}
\]
Combining LTA2--5 with the complete reverse physical ledger yields
\[
 \boxed{
 -\frac d{dt}R_\rho
 \le \left(C_0+\frac{2p^2}{c_0}\frac{\rho^2}{\epsilon^2}\right)R_\rho
       +W_U
       -\frac{c_0}{2}E[b(Y)^2\langle V\rangle^2]
       +2\int mH\,\partial_yb .
 }                                                       \tag{LTA6}
\]
Thus, for any fixed structural \(L<\infty\), the choice
\[
 0<\rho\le L\epsilon                                    \tag{LTA7}
\]
makes the complete collision PLUS both leading transport terms obey
a bounded linear clock, independent of the two positive parameters.
The ordinary native budget pays \(\int W_U\). The full retained
coefficient-square dissipation is still available at half its previous
size. No fresh work or source has been introduced.

## 3. Exact form of the one remaining pressure current

For clarity, set \(\widetilde\ell_y=\ell_y-E_y\ell_y\).
The centered moment derivatives give
\[
 (s+\rho)\partial_yb
   =\partial_yc_v-b\,\partial_ys
   =E_y[e(V-\bar v)\widetilde\ell_y].                    \tag{LTA8}
\]
This yields the risk-weighted derivative estimate
\[
 |\partial_yb|^2
 \le\frac{4p^2}{\epsilon^2}
             \frac{s}{(s+\rho)^2}E_y e^2,
                                                        \tag{LTA9}
\]
and the exact remaining current is
\[
 2\int m\,\frac{H}{s+\rho}
               E_y[e(V-\bar v)\widetilde\ell_y].          \tag{LTA10}
\]
No sign is assigned to this expression. In particular, a conditional
fourth moment or a uniform conditional pressure lower bound is not
inferred from LTA8--9. The third moment supplied by BCV makes the
original expression \(H\,\partial_yb\) integrable at each fixed
positive \(\epsilon,\rho\); it does not provide a tight native clock
for that expression.

## 4. Faces and parameter motion are separate obligations

At a genuine product birth with the immutable bit \(I\), the same
constant-\(\eta\) receiver gives \(c_v=0\), hence
\[
 R_\rho(I)=r_X(I)\quad\hbox{for every }\rho>0.
\]
The ridge value is a contraction quadratic form in its target.
Therefore, at the SAME birth and observation width,
\[
 R_\rho(U)\ge
 \left(\sqrt{r_X(I)}-\sqrt{E|U-I|^2}\right)_+^2.           \tag{LTA11}
\]
At later times,
\[
 0\le R_\rho(U)\le r_X(U)\le r_X(I)+2E|U-I|.              \tag{LTA12}
\]
These bounds are uniform in the positive ridge. Thus LTA7 does not
sacrifice an already established product-birth coarse face or the
same-prior spatial fine budget. It does NOT establish a coarse face
for every shrinking width, for every physical time, or for a previously
chosen diagonal whose coarse-face timing has not been checked.

For a varying ridge, the envelope also gives
\[
 \partial_\rho R_\rho=\int mb^2.
\]
For a varying Student width, differentiating the nonnegative complete
loss plus ridge penalty against its relative scale score gives
\[
 |\partial_\epsilon R_\rho|
                  \le C_p\epsilon^{-1}R_\rho.           \tag{LTA13}
\]
The optimizer derivatives cancel in both formulas. Accordingly a moving
physical-time choice adds the exact term
\(-\rho'(t)\int mb^2\) and the separate width derivative
\(-\epsilon'(t)\partial_\epsilon R_\rho\) to the reverse ledger.
LTA6 is the frozen-parameter statement; no moving-scale cost has been
silently absorbed.

## 5. Provenance and remaining mathematical action

The complete BCV26 v2 was independently audited by the author before
this refinement. RGR26 v1,
`46e047b40da47b982f42af832f53b7aa57bff0ad`, supplies the analogous
bounded-feature regression envelope but is not used to authorize an
unbounded feature. BCV's separate dimension, order, moment, and
full-tail proofs are retained here.

The author proposed the combined identity LTA4 to the parent; the parent
requested that its absorption and the unchanged native faces be frozen.
The new scoped step is LTA6--7, with LTA8 recording the exact same-posterior
pressure remainder. The next executable action is to estimate LTA10 using
the fixed future spatial reward and actual native chronology. Generic
Student scores, a fresh product covariance, or formal removal of the
ridge do not pay it. The complete target remains unresolved.
