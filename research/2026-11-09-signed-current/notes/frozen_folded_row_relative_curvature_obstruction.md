# A frozen FPR row can have positive copied current with vanishing relative raw curvature

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: FRC.

Status: **written auxiliary obstruction; independent audit requested**.
This disproves a frozen pointwise or positive-part absorption by the NRH
relative-curvature clock alone. It is not a counterexample to a signed
global temporal inequality, to NRH, or to the target. The native transport
source premise missing from the construction is explicit in Section 6.

## 1. Exact claim

Fix \(d=1\), any \(0<\sigma<2\), and any \(0<\lambda\le\Lambda\).
Use the genuine additive kinetic stable copy at copy age one, with a fixed
positive amplitude. There are a fixed three-atom tagged phase prior,
smooth bounded fields \(F_\alpha(x,v)\in[0,1]\), and the EXACT FPR rows
formed with \(\varepsilon=\alpha^2\), such that as \(\alpha\downarrow0\):

- the actual values on the tagged prior satisfy
  \(|F_\alpha-I|=\alpha\);
- for the corrected folded height
  \(G_\alpha=H_\alpha+B\alpha Q\), \(H_\alpha=\min(F_\alpha,1-F_\alpha)\),
  \(Q=(1+x^2+v^2)^{\beta/4}\), \(B>0\) fixed, the full raw curvature obeys

\[
\sup_{\operatorname{supp}\mu}
\frac{\int|\delta_w^2F_\alpha|\,|w|^{-1-\sigma}dw}
     {G_\alpha}
\le C\alpha;                                                \tag{FRC1}
\]

- the copied paired live-field current is uniformly strictly positive on
  a fixed observation neighborhood and a fixed nonzero mark annulus.
  In particular its positive-part integral over that set is bounded
  below independently of \(\alpha\).

The last assertion retains the usual negative receiving square. It remains
true after adding any fixed bounded nonnegative common square coefficient.
No copy, prior, receiving annulus, structural coefficient or spatial
anchor is allowed to depend on \(\alpha\).

The FPR formula and exact paired current are those of FPR
7c1ff7b4ed5a69584c75f81e158f04698308def3 and CBR
5dd3b3572b229db29b7b87e036d95964a0d24507. The genuine-copy Fourier
normalization is SFC e408d5a447d86aa2e26fb8b807dcd2c12fbe1967.
NRH's corrected-height clock is in this window's
[native relative-height note](native_relative_folded_height_exponential_clock.md).

## 2. A genuine kinetic copy has the needed posterior critical point

Write its density \(g(x,v)\). With a positive constant \(c_\sigma\)
absorbing the fixed copy amplitude, its characteristic function is

\[
\widehat g(\xi,\eta)=
\exp[-\Psi(\xi,\eta)],\qquad
\Psi(\xi,\eta)=c_\sigma\int_0^1|\eta-r\xi|^\sigma dr.          \tag{FRC2}
\]

The sign corresponds to the reflected spatial convention of SFC.
The exponent is homogeneous of degree \(\sigma\), continuous, and strictly
positive away from \((0,0)\). Norm equivalence on the unit circle gives
\(\Psi\ge c(|\xi|^\sigma+|\eta|^\sigma)\). Thus the Fourier integral
and all its polynomially weighted derivatives are integrable, so \(g\)
is smooth. It is centrally symmetric: \(g(-x,-v)=g(x,v)\).

We use the strict positivity of the additive kinetic density, also part
of the genuine-copy interface. An elementary verification is to retain
three disjoint finite jump-time windows inside \((0,1)\). Their velocity
marks map onto phase with rank two. For any prescribed target and any
point in the support of the remaining independent increment, choose
three nonzero mark centers solving the two linear phase equations;
the one-dimensional nullspace permits avoiding zero marks. Small
windows and mark neighborhoods then give a finite-jump component with
a positive continuous density near the required phase increment.
Convolution with the remaining increment gives positivity at the target.
All mark neighborhoods stay away from zero and therefore have positive
finite Lévy intensity. In particular \(g(x,0)>0\) for every real \(x\).

There exists \(a\ne0\) such that

\[
D:=\frac{g_{vv}(a,0)}{g(a,0)}
  -\frac{g_{vv}(0,0)}{g(0,0)}\ne0.                          \tag{FRC3}
\]

Here is a Fourier proof that does not assume a Gaussian copy. If FRC3
failed for every \(a\), then \(g_{vv}(x,0)=c_*g(x,0)\) for all \(x\).
Fourier transformation in \(x\), using FRC2, would imply

\[
\frac{\int_{\mathbb R}\eta^2 e^{-\Psi(\xi,\eta)}d\eta}
     {\int_{\mathbb R}e^{-\Psi(\xi,\eta)}d\eta}
=-c_*
\quad\hbox{for every }\xi.                                  \tag{FRC4}
\]

All these integrals are finite. The identity can also be interpreted in
tempered distributions before recognizing its continuous Fourier
representatives. But

\[
\Psi(\xi,\xi-\eta)=\Psi(\xi,\eta),
\]

by \(r\mapsto1-r\). The probability density proportional to
\(e^{-\Psi(\xi,\eta)}\) is therefore symmetric about \(\eta=\xi/2\).
Its second moment is at least \(\xi^2/4\), contradicting the constant
right side of FRC4. This proves FRC3. At a general fixed copy age
\(\tau\), the same argument gives the center \(\tau\xi/2\).

Take the balanced tagged prior

\[
P(I=0,Z=(0,0))=\tfrac12,\qquad
P(I=1,Z=(a,0))=P(I=1,Z=(-a,0))=\tfrac14.                     \tag{FRC5}
\]

Its observed tagged densities and posterior are

\[
p_0(x,v)=\tfrac12g(x,v),\quad
p_1(x,v)=\tfrac14[g(x-a,v)+g(x+a,v)],\quad
p=p_0+p_1,\quad u=p_1/p.
\]

On the line \(x=0\), both \(p_i\), and hence \(u\), are even in \(v\).
At \(o_*=(0,0)\), put \(U_*=u(o_*)[1-u(o_*)]>0\).
Differentiating the posterior quotient gives exactly

\[
u_v(o_*)=0,\qquad u_{vv}(o_*)=U_*D\ne0.                     \tag{FRC6}
\]

This is the required critical point with nonzero even curvature.

## 3. Smooth full-tail fields producing order-one FPR contrast

Choose a smooth \(0\le\chi\le1\) such that \(\chi=0\) near \(x=0\)
and \(\chi=1\) near both \(x=\pm a\). Choose a bounded smooth compactly
supported velocity function \(\phi\) equal to \(v^2\) on
\(|v|\le2r_0\), with \(0<r_0<1/4\). Set \(s=\operatorname{sign}D\) and

\[
F_\alpha(x,v)=\alpha+(1-2\alpha)\chi(x)+s\alpha^2\phi(v).
                                                                    \tag{FRC7}
\]

For sufficiently small positive \(\alpha\), this lies in \([0,1]\)
everywhere. It is smooth and bounded, and on the tagged atoms its values
are \(\alpha\) and \(1-\alpha\), because \(\phi(0)=0\).

On the entire velocity fibres over those atoms, for small enough \(\alpha\),

\[
H_\alpha(0,v)=\alpha+s\alpha^2\phi(v),\qquad
H_\alpha(\pm a,v)=\alpha-s\alpha^2\phi(v).                   \tag{FRC8}
\]

The raw full curvature on EVERY spatial fibre is

\[
A_\alpha(x,v)
=\alpha^2\int|\delta_w^2\phi(v)|\,|w|^{-1-\sigma}dw
\le C_\phi\alpha^2.                                        \tag{FRC9}
\]

The uniform bound follows from the bounded Hessian at small marks and
bounded \(\phi\) at large marks. All receiving tails are included.

Form the actual pointwise FPR multiplier

\[
q_\alpha(x,v,w)=m-\frac{\Lambda}{2}
\psi\!\left(\frac{\delta_w^2H_\alpha(x,v)}
{\alpha^2\min(|w|^2,1)}\right),
\quad
m=(\lambda+\Lambda)/2,\quad
\psi(y)=y/\sqrt{1+y^2}.                                    \tag{FRC10}
\]

It is even and remains in \([\lambda/2,\Lambda+\lambda/2]\).
For \(0<|w|\le r_0\), at the actual tagged states \(v=0\), the attached
multipliers are the constants

\[
q_0(w)=m-\frac{\Lambda}{2}\psi(2s),\qquad
q_1(w)=m+\frac{\Lambda}{2}\psi(2s),
\]

and thus

\[
\delta q(w)=q_1(w)-q_0(w)=s\Lambda\psi(2),\qquad
\delta q\,D=\Lambda\psi(2)|D|>0.                            \tag{FRC11}
\]

There is no coefficient approximation here: the factor \(\alpha^2\)
cancels exactly against the prescribed FPR regularizer.

At each tagged atom,
\(G_\alpha=\alpha[1+BQ]\ge\alpha\). Combining this with FRC9 proves FRC1.
In particular conditional averaging against the unchanged copied prior
still gives

\[
E[A_\alpha/G_\alpha\mid O=o]\le C\alpha
\quad\hbox{at every observation }o.                         \tag{FRC12}
\]

The same conclusion holds with any additional uniformly bounded latent
factor in the conditional expectation.

## 4. The full paired current remains positive

Fix any algebraic reference \(A_*<\lambda/2\), and put
\(a(o,w)=E[q_\alpha(w)\mid O=o]-A_*>0\). Its upper bound is structural.
For the binary tag define

\[
S(o,w)=u(o+(0,w))+u(o-(0,w))-2u(o),\qquad
D_{\rm odd}(o,w)=u(o+(0,w))-u(o-(0,w)).
\]

CBR's exact paired integrand, including its negative square, is

\[
j(o,w)=u(1-u)\delta q\,S
-\frac{a(o,w)}4[S^2+D_{\rm odd}^2].                         \tag{FRC13}
\]

At \(o_*\), evenness makes \(D_{\rm odd}=0\) EXACTLY. Smoothness and FRC6 give

\[
S(o_*,w)=U_*D\,w^2+O(w^4).
\]

Consequently

\[
j(o_*,w)=U_*^2\delta q D\,w^2+O(w^4)\ge c_*w^2
\quad (0<|w|\le r_*),                                     \tag{FRC14}
\]

after choosing one \(0<r_*<r_0\). The constants do not depend on \(\alpha\).
The negative square is fourth order at this critical point, while the
coefficient covariance term is second order.

Adding a fixed bounded nonnegative common square coefficient merely changes
the \(O(w^4)\) term at \(o_*\). Thus it does not remove FRC14 after reducing
\(r_*\). This includes retaining a fixed deterministic source square in
the frozen comparison; no source penalty has been silently dropped.

On the compact annulus \(r_*/2\le|w|\le r_*\), continuity supplies a fixed
observation neighborhood \(B(o_*,\delta_*)\) where the integrand remains
strictly positive. Since \(p>0\) there,

\[
\int_{B(o_*,\delta_*)}p(o)
\int_{r_*/2\le|w|\le r_*}j_+(o,w)|w|^{-1-\sigma}dw\,do
\ge c_{**}>0.                                             \tag{FRC15}
\]

This is a localized positive-part statement. It does not declare the
signed integral over all observations and marks positive.

For the LIVE label \(F_\alpha\), its values on the prior are
\(\alpha+(1-2\alpha)I\). Its posterior is
\(u_\alpha=\alpha+(1-2\alpha)u\); covariance and receiving increments both
acquire the factor \(1-2\alpha\). Therefore its complete paired current is
exactly \((1-2\alpha)^2j\). The same lower bound holds for small \(\alpha\).
The native ambiguity of the live values is only
\(E F_\alpha(1-F_\alpha)=\alpha(1-\alpha)\).

## 5. The inequality excluded

The construction rules out a uniform frozen bound of the localized
positive current by a bounded multiple of copied risk times

\[
E[A_\alpha/G_\alpha\mid O],
\]

or by an integral of that relative-curvature quantity against the same
fixed prior and uniformly bounded weights. The proposed right side is
\(O(\alpha)\); FRC15 stays strictly positive. On the fixed annulus any
structural bounded mark multiplier makes no difference to this conclusion.

It also explains the failure mechanism more precisely than merely noting
that \(q_\alpha\) need not converge to a constant: cheap microscopic
curvature in the FOLDED field can create the coefficient contrast, while
the genuine kinetic-copy posterior acquires its even curvature from
spatial tag geometry. These are different curvatures.

An additional derivative of a potential, a signed global cancellation,
an explicit transport term, or an original source term could change this
comparison. This note excludes none of those possibilities.

## 6. Missing native premise and the next admissible use

The fields FRC7 do not solve the homogeneous ancient native equation.
For a stationary field, even with an admissible original row \(k\),

\[
(\partial_t+v\partial_x)F_\alpha+L_kF_\alpha
=(1-2\alpha)v\chi'(x)+s\alpha^2L_k\phi(v).                  \tag{FRC16}
\]

At the three retained source fibres the transport term is zero, but in the
connecting spatial transition it is not small as \(\alpha\to0\).
Its global unbounded-\(v\) growth also prevents declaring it a small
whole-space native source. On each fixed velocity box its nonvanishing
transition source is already sufficient to show the mismatch.

Thus these are a frozen-row calibration, not a sharp native family. NRH's
supermartingale premise fails exactly at that unpaid source term; NRH
itself is not contradicted. A useful NRH application must exploit signed
physical-time/transport structure or a potential derivative, rather than
an instantaneous absolute replacement of the copied current by
\(dK/G\). The complete target remains unresolved.

