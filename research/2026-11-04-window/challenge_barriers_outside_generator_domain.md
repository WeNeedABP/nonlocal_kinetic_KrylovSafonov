# Logarithmic contacts may use barriers outside the generator domain

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: BGD. Status: exact extension of the capped contact argument
in LSCN. The temporal contact and exact target remain open.

The point is limited but useful: after taking the transport derivative
DIRECTLY from the original field, the added positive barrier need not
have a finite nonlocal generator. One must retain the capped receiving
comparison; separately writing \(L_k u\) and \(L_k\Psi\) would be invalid.

## BGD1. The admissible algebra

Let \(TW+L_kW=g\) hold at the original classical sources, with the
original receiving field and an integrable original generator. Suppose
\(W\ge-\alpha Q_\alpha\), with the sharp range envelope of LSCN3.
For a positive, transport-differentiable function \(\Phi\), put
\[
u=W+\alpha\Phi>0,\qquad F=-\log u.
\]
The identity
\[
TF=\frac{L_kW}{u}-\frac gu-\frac{\alpha T\Phi}{u}
\tag{BGD1}
\]
requires no definition of \(L_k\Phi\) or \(L_ku\). At a velocity
quadratic upper contact for \(F-B|v-c|^2\), the same two pointwise
comparisons as LSCN7 give
\[
-\frac{\delta_w^2W}{2u}
\le\min\left\{
1-e^{-B|w|^2}\cosh(2B(v-c)\cdot w)
                   +\frac{\alpha}{2u}\delta_w^2\Phi,
\quad
\frac Wu+\frac{\alpha[Q_\alpha(v+w)+Q_\alpha(v-w)]}{2u}
\right\}.
\tag{BGD2}
\]
The left side is the actual original integrand. An integrable upper
bound on the MINIMUM is sufficient. Neither entry needs to be separately
integrable. Finite-annulus integration followed by the capped bound
justifies this use without subtracting two divergent integrals.

## BGD2. Polynomial exponents are no longer capped by sigma or dimension

Fix any \(\beta>0\) and any \(M>\max(2,\beta)\). Take
\(0<\alpha<\min(\beta,\sigma)/8\), and set
\[
V=\langle v\rangle,\quad
\widehat Y=\left\langle\frac{x-sv}{1+s}\right\rangle,\quad
\Psi=\widehat Y^M V^{\beta-M}+V^\beta,
\qquad
\Phi=K\ell_\alpha(s)\Psi.
\tag{BGD3}
\]
The same gauge calculation as LSCN4 gives
\(Q_\alpha\le C\ell_\alpha\Psi\). A structural \(K\) gives
\(u\ge\alpha\ell_\alpha\Psi\) on the native diagonal. There is no
condition \(\beta<\sigma\) or \(M-\beta<d\) in this positivity argument.

For \(S=\widehat Y+V\) and \(|w|\le cV\), product differences give
\[
\frac{|\delta_w^2\Psi|}{\Psi}
\le C\left[
 \left(\frac{|w|}{V}\right)^2
 +\left(\frac{|w|}{S}\right)^2
 +\left(\frac{|w|}{S}\right)^M
 \right].
\tag{BGD4}
\]
Indeed the velocity shift of \((x-sv)/(1+s)\) has coefficient at most
one. For \(a(y)=\langle y\rangle^M\), split at \(|z|\le S\) and
\(|z|>S\): its normalized second difference is at most
\(C(|z|/S)^2\) in the former region and
\(C(|z|/S)^M\) in the latter. Its first-difference cross term with
\(V^{\beta-M}\) is treated by the same two-region split and Young's
inequality. The pure denominator and \(V^\beta\) differences cost
\(C|w|^2/V^2\). All constants are independent of time and of a horizon.

Since \(S\ge V\), \(\sigma<2\), and \(M>2\), capping the right side
at one and integrating gives
\[
\int\min\left\{\frac{(\delta_w^2\Psi)_+}{\Psi},1\right\}\nu(dw)
\le C V^{-\sigma}.
\tag{BGD5}
\]
The exterior \(|w|>cV\) costs only its finite measure because of the
cap. In particular receivers near zero velocity cannot introduce the
uncapped IWB factor \(V^{M-\beta-d}\).

The original range cap in BGD2 is bounded on \(|w|\le cV\); its exterior
integral is \(O(V^{-\sigma})\), exactly as in LSCN10--11. This uses
\(\alpha<\sigma\) for the ORIGINAL field and \(\alpha<\beta\) for the
barrier domination, not \(\beta<\sigma\).

Combining BGD1--5 proves the native contact inequality
\[
TF\ge-C(B^{\sigma/2}+V^{-\sigma})
 -\vartheta\frac{\ell_\alpha'}{\ell_\alpha}
 +\vartheta\frac{M}{1+s}\chi f-\frac{|g|}{u},
\tag{BGD6}
\]
where \(\vartheta=K\alpha\ell_\alpha\Psi/u\), and \(\chi,f\) are the
same nonnegative fractions as in LSCN17. Thus the favorable transport
term is also retained. At \(\beta\ge\sigma\), the separate generators
\(L_k\Psi\) and \(L_ku\) may diverge. They have not been used in this
proof, and BGD6 must not be justified by a divergent log-generator
identity.

## BGD3. Parameter consequences and limitations

The borderline choice \(\beta=\sigma\) is legitimate in BGD6. Constants
can be kept bounded as \(\beta\uparrow\sigma\) with \(\beta\) in a fixed
positive interval; no factor \(1/(\sigma-\beta)\) is introduced by
integrating the barrier tail. Also \(M\) can be a large fixed number in
any spatial dimension.

At a fixed initial-time receiver center of size \(A\), the positive
field is bounded by \(C\alpha(A^\sigma+A^\beta)\). Hence the paired
anchor logarithmic debit is
\(2\max(\sigma,\beta)\log A+O(1)\). The fixed-strip separation exponent
from IWB correspondingly becomes
\[
\gamma=\frac{M-2\beta+2\max(\sigma,\beta)+\varepsilon}{M-C_0}.
\tag{BGD7}
\]
For \(\beta=\sigma\), this is
\((M+\varepsilon)/(M-C_0)\). The previous strict \(\sigma-\beta\)
loss can therefore be removed without assigning a divergent generator
to a polynomial barrier.

This does not remove the cheap ancient characteristic geometry
\(x_i\approx s v_i\), nor the moving-center derivative in LSCN20.
Even with the improved exponents, a time-boundary comparison must keep
the actual \(\ell_\alpha\) derivative and the \(C_0\log R\) growth.
No cancellation of those terms or complete solution is claimed here.
