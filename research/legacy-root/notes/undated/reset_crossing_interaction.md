# Actual reset paths: a collision interaction and a crossing-cost obstruction

Written by `/root/small_contrast_independent_audit`, 2026-10-24.
**Status: new auxiliary calculations, author checked; independent review pending.**
The full target and the reset observability problem remain unresolved. The
positive statement below is a cutoff-uniform inequality for two independent
actual paths. The negative statement uses actual positive-noise reset dynamics,
not a zero-diffusion geometric model. It rules out charging a fixed posterior
loss to each spatial crossing; it does not rule out loss over a fixed interval.

## RCI1 — Model and notation

Use the real spatial line version of RL1 in `reset_label_observability.md`.
Thus original increments have even density

\[
 J_\epsilon(t,x,v,w)=k(t,x,v,w)|w|^{-1-\sigma}
       \mathbf1_{\{\epsilon\le |w|\le L\}},
 \qquad \lambda\le k\le\Lambda,
\]

and an independent rate-\(q\) clock resets velocity to a fixed bounded,
compactly supported density \(\rho_*\), of mean zero and variance
\(\kappa_*>0\). All parameters except \(\epsilon\) are fixed. For each
\(\epsilon>0\) this is the explicit finite-proposal actual process. In this
note the upper cutoff and global reset are retained; no passage to the
original target is asserted.

Take two independent copies, with arbitrary initial laws having uniformly
bounded fourth spatial and velocity moments. They may use the same kernel,
as needed for labels; RCI2--RCI3 in fact allow two different admissible kernels.
Write

\[
 Y_t=X_t^1-X_t^0,\quad W_t=V_t^1-V_t^0,\quad
 h(t)=\frac{1-e^{-qt}}q.
\]

The even original jumps have zero affine-velocity drift. Hence

\[
 dY_t=W_t\,dt,\qquad dW_t=-qW_t\,dt+dN_t,
 \tag{RCI1.1}
\]

where \(N\) is a square-integrable martingale. Independence of the two copies
gives no cross bracket, and their jump times do not coincide almost surely.
Consequently

\[
 \frac{d\langle N\rangle_t}{dt}
 =a_2(t,X_t^0,V_t^0)+a_2(t,X_t^1,V_t^1)
      +q(2\kappa_*+|V_t^0|^2+|V_t^1|^2)
 \ge 2q\kappa_*.
 \tag{RCI1.2}
\]

The standard velocity cutoff argument in RL1 proves (RCI1.1)--(RCI1.2).
Its second/fourth moment recursion also gives, for each fixed \(T>0\),

\[
 \sup_{0\le t\le T}\mathbb E(|V_t^0|^4+|V_t^1|^4)\le C_4,
 \qquad \mathbb E|Y_T|^4\le M_4,
 \tag{RCI1.3}
\]

with constants depending only on \(q,\rho_*,\sigma,\Lambda,L,T\) and the
initial moment bounds, not on \(\epsilon\) or the coefficients. For the
second inequality use
\(|Y_T|^4\le8|Y_0|^4+8T^3\int_0^T|W_t|^4dt\).

## RCI2 — Exact smooth collision identity

For \(\delta>0\), put

\[
 \phi_\delta(y)=\sqrt{y^2+\delta^2},\qquad
 \eta_\delta(y)=\frac12\phi_\delta''(y)
   =\frac{\delta^2}{2(y^2+\delta^2)^{3/2}}.
\]

Thus \(\eta_\delta\ge0\), \(\int\eta_\delta=1\),
\(|\phi_\delta'|\le1\), and
\(0\le\phi_\delta(y)-|y|\le\delta\). Define

\[
 I_\delta(t)=\mathbb E\phi_\delta(Y_t),\quad
 J_\delta(t)=\mathbb E[\phi_\delta'(Y_t)W_t],\quad
 C_\delta(t)=\mathbb E[\eta_\delta(Y_t)W_t^2].
\]

Then

\[
 I_\delta'(t)=J_\delta(t),\qquad
 J_\delta'(t)+qJ_\delta(t)=2C_\delta(t)
 \tag{RCI2.1}
\]

in the absolutely continuous/distributional sense, and therefore

\[
 \boxed{\ I_\delta(T)=I_\delta(0)+h(T)J_\delta(0)
        +2\int_0^T h(T-t)C_\delta(t)\,dt.\ }
 \tag{RCI2.2}
\]

To check the delicate drift, \(Y\) is continuous and of finite variation,
so the product rule gives

\[
 d[\phi_\delta'(Y_t)W_t]
 =\phi_\delta''(Y_t)W_t^2dt
   -q\phi_\delta'(Y_t)W_tdt+\phi_\delta'(Y_t)dN_t.
\]

There is no jump correction in \(Y\), no derivative of a coefficient, and
no independence assertion about the integrand and the future noise.
The last integral has mean zero after localization and then in the limit,
since \(|\phi_\delta'|\le1\) and \(N\) is square-integrable. For fixed
\(\delta\), the second moments justify all remaining terms. Solving the
linear scalar equation yields (RCI2.2).

For spatial/phase densities the collision term has the explicit form

\[
 C_\delta(t)=\iint\!\iint
 \eta_\delta(y-x)(w-v)^2
 p_t^0(x,v)p_t^1(y,w)\,dx\,dv\,dy\,dw.
 \tag{RCI2.3}
\]

The measure version is equally valid. No product of two limiting singular
spatial densities is being defined. In particular (RCI2.2) is the safe
form when \(\delta\downarrow0\) could produce a concentrated crossing trace.

## RCI3 — A cutoff-uniform positive collision bound for nearby starts

The actual reset variance forces a positive amount of the collision
functional. Set

\[
 B_T=2q\kappa_*\int_0^T h(t)^2dt>0,\qquad
 i_T=\frac{B_T^{3/2}}{M_4^{1/2}}>0,
 \tag{RCI3.1}
\]

where any uniform bound \(M_4>0\) from (RCI1.3) may be used. Suppose

\[
 \mathbb E|Y_0|+h(T)\mathbb E|W_0|\le i_T/4,
 \qquad 0<\delta\le i_T/4.
 \tag{RCI3.2}
\]

Then, for every \(\epsilon>0\) and every pair of admissible actual kernels,

\[
 \boxed{\quad
 \int_0^T h(T-t)C_\delta(t)\,dt\ge i_T/4.
 \quad}
 \tag{RCI3.3}
\]

Indeed variation of constants in (RCI1.1), followed by stochastic Fubini,
gives the exact identity

\[
 Y_T=Y_0+h(T)W_0+\int_0^T h(T-t)\,dN_t.
\]

The last term is orthogonal in \(L^2\) to the initial sigma field. Thus
\(\mathbb E Y_T^2\ge B_T\). Holder's inequality in the form
\(\mathbb E Y_T^2\le(\mathbb E|Y_T|)^{2/3}
(\mathbb E|Y_T|^4)^{1/3}\) implies \(\mathbb E|Y_T|\ge i_T\).
Inserting this, \(I_\delta(0)\le\mathbb E|Y_0|+\delta\), and
\(|J_\delta(0)|\le\mathbb E|W_0|\) in (RCI2.2) proves (RCI3.3).

This is an actual-path, positive, two-copy collision inequality, uniform
in both the original microscopic cutoff and the collision smoothing scale.
It uses transport as well as variance production. It is stronger information
than a weak diffusion limit, but it is not ordinary spatial overlap.

For example, where an unmollified density formula is justified, its integrand
would be

\[
 C(t)=\int[\rho^0 S^1+\rho^1 S^0-2m^0m^1](t,x)\,dx.
 \tag{RCI3.4}
\]

It contains products of spatial densities rather than
\(\int\min(\rho^0,\rho^1)dx\). There is no structural density bound to
remove that weight. Since (RCI3.3) holds even for two different kernels, it
also cannot by itself exploit the shared-generator label constraint.

## RCI4 — An actual crossing need not cost fixed posterior loss

Here is a precise obstruction to a direct conversion from crossing traces
to label dissipation. Fix one \(\epsilon\in(0,L)\), choose the constant
original coefficient \(k\equiv\lambda\), and retain the same positive
rate-\(q\) reset. Its total event rate is the finite constant

\[
 r=\lambda\int_{\epsilon\le|w|\le L}|w|^{-1-\sigma}dw+q.
\]

Fix \(a>0\) and a crossing time \(t_*>0\). For small \(\ell>0\), let
\(g_\ell^0,g_\ell^1\) be smooth probability densities supported respectively
within phase distance \(\ell^2\) of
\((a t_*,-a)\) and \((-a t_*,a)\). Add the same small strictly positive
smooth probability density \(g_*\), with all moments finite, to each:

\[
 \mu_{0,\ell}^i=(1-\theta)g_\ell^i+\theta g_*,\qquad 0<\theta<1/4.
\]

The initial mixture is strictly positive, so RL2's posterior and exact
outgoing energy apply. Take the two copies independently. With probability
at least

\[
 c_*=(1-\theta)^2e^{-2r(t_*+1)}>0
 \tag{RCI4.1}
\]

both start in their narrow core components and have no original event or
reset before \(t_*+\ell\), for \(0<\ell<1\). On this event their positions
are straight lines. Their signed difference has slope \(2a+O(\ell^2)\)
and crosses zero in
\(I_\ell=[t_*-\ell,t_*+\ell]\), once \(\ell\) is sufficiently small.
The two velocities at the crossing remain separated by at least \(a\).

Nevertheless, for the actual two-law posterior, the full outgoing jump
plus reset energy is bounded at every time by

\[
 \mathcal E(t)\le r,
\]

because \(0\le b\le1\), the outgoing total rate is \(r\), and the mixture
has mass one. The exact identity RL2.1 therefore gives

\[
 R(t_*-\ell)-R(t_*+\ell)\le 2r\ell\longrightarrow0.
 \tag{RCI4.2}
\]

The obstruction persists if the crossing functional includes the actual
opposite posterior labels. To see this, choose \(g_*\) with a bounded
velocity marginal. For the constant original kernel, the normalized
original jump-mark density has finite supremum norm, because \(\epsilon\)
is fixed and positive. Conditional on at least one original event and no
reset, the velocity law is a convolution containing that mark density;
conditional on a reset, it is a convolution containing the last reset
density. Thus the velocity marginal of all paths with at least one event
has a bounded density, uniformly in \(\ell\) and time. The common initial
component also has a uniformly bounded velocity density. These bounds
need not be uniform in \(\epsilon\); none is claimed here.

Let \(A_i\) denote the event that copy \(i\) starts in its core and has
no event before \(t_*+\ell\). Its sublaw at an earlier time \(t\) is
dominated by \(\mu_{t,\ell}^i\). On \(A_0\) velocity lies in the interval
\(H_0=[-a-\ell^2,-a+\ell^2]\), and similarly \(A_1\) uses
\(H_1=[a-\ell^2,a+\ell^2]\). The opposite core no-event component misses
these intervals. Hence

\[
 \mathbb E[\mathbf1_{A_0}b_t(Z_t^0)]
 \le\int_{\{v\in H_0\}}b_t\,d\mu_{t,\ell}^0
 \le\mu_{t,\ell}^1\{v\in H_0\}\le C\ell^2,
\]

and likewise
\(\mathbb E[\mathbf1_{A_1}(1-b_t(Z_t^1))]\le C\ell^2\).
The middle inequality is the pointwise identity
\(b\mu^0=\mu^0\mu^1/(\mu^0+\mu^1)\le\mu^1\), interpreted through
densities. It uses the actual posterior of the full laws, not the label
attached only to a selected path branch.

Define the labeled collision functional

\[
 C^{\rm lab}_\delta(t)=\mathbb E\left[
 \eta_\delta(Y_t)W_t^2
 |b_t(Z_t^1)-b_t(Z_t^0)|^2\right].
 \tag{RCI4.3}
\]

On \(A_0\cap A_1\), \(Y\) is affine with slope at least \(a\), and
its values at the two endpoints of \(I_\ell\) are respectively at most
\(-a\ell/2\) and at least \(a\ell/2\), for small \(\ell\). Therefore

\[
 \int_{I_\ell}\eta_{\ell^2}(Y_t)W_t^2dt
 =|W|\int_{Y(I_\ell)}\eta_{\ell^2}(y)dy\ge a/2.
\]

The replacement of the label factor by one on this branch costs at most
\(C\ell\) after integration: use independence of the two copies, the
two preceding \(C\ell^2\) error bounds,
\(1-|b_1-b_0|^2\le2[b_0+(1-b_1)]\), the bounded core velocities, and
\(\|\eta_{\ell^2}\|_\infty=1/(2\ell^2)\). The interval length is
\(2\ell\). Consequently, for all sufficiently small \(\ell\),

\[
 \boxed{\quad
 \int_{I_\ell} C^{\rm lab}_{\ell^2}(t)dt\ge a c_*/4>0,
 \qquad D_{I_\ell}\le2r\ell\longrightarrow0.
 \quad}
 \tag{RCI4.4}
\]

Thus even in this actual positive-noise, positive-density model, a spatial
crossing with probability bounded below and with a nonzero velocity gap
does not incur a fixed positive label loss on its crossing interval.
In particular there is no inequality
\(D_I\ge c\,\mathbb P\{\text{a spatial crossing in }I\}\)
with \(c>0\) independent of the interval length and the admissible initial
densities. Equation (RCI4.4) also rules out a uniform bound
\(D_I\ge c\int_I C^{\rm lab}_\delta(t)dt\) with these quantifiers and
uniformly in \(\delta\). The crossing mechanism is not a substitute for a label trace
estimate over a structural time interval.

This example is inside RL's finite-activity model. It is not an admissible
untruncated-kernel counterexample to the original Holder target, nor a
counterexample to a fixed-time reset observability bound. The cutoff is
fixed in the obstruction; no divergent-rate limit is used. A genuinely
new observability argument would have to use more than the positive
collision mass in RCI3, for example a controlled spread of its crossing
trace together with the same-generator outgoing energy. Neither of these
new calculations asserts that additional estimate.

## Dependencies and precise remaining scope

The load-bearing inputs read were RL1--RL6, finite-activity FA1, RR1--RR3,
FR1--FR6, RV3--RV6, and the moment interaction MI1--MI3. Only RL1's moment
recursion and RL2/FA1's finite-rate posterior identity are used as proof
dependencies above; their relevant arguments are also reconstructed here.
No external theorem is used. RCI2--RCI3 add an unconditional actual-path
collision inequality. RCI4 refutes the proposed per-crossing charge under
the exact quantifiers displayed. No spatial-overlap lower bound, uniform
label-loss bound, or full-target theorem has been proved.

## RCI5 — Natural large-reset-rate scale

**Status: appended author-checked refinement; independent review pending.**
The preceding RCI1--RCI4 prefix is preserved from the separately reviewed
version `be54acddda639db3863f89ff8eb770b8514f1ebf`. This refinement gives an
explicit \(q\)-dependence for the collision inequality. It still gives no
ordinary overlap or total-variation bound.

Fix \(T>0\), \(\sigma,\Lambda,L,\rho_*\), and an initial velocity fourth
moment bound \(K_4\). Assume only \(\mathbb E|Y_0|<\infty\) for the spatial
initial difference; no \(q^{-2}\) fourth-moment assumption on \(Y_0\) is
needed. Let \(q\ge\max(1,2/T)\). There is \(c_T>0\), depending on these
fixed parameters but not on \(q,\epsilon,k\), such that

\[
 \mathbb E|Y_0|+h(T)\mathbb E|W_0|\le \frac{c_T}{8\sqrt q},
 \qquad 0<\delta\le\frac{c_T}{4\sqrt q}
 \tag{RCI5.1}
\]

implies

\[
 \boxed{\quad
 \int_0^T h(T-t)C_\delta(t)dt\ge\frac{c_T}{4\sqrt q},
 \qquad \int_0^T C_\delta(t)dt\ge\frac{c_T\sqrt q}{4}.
 \quad}
 \tag{RCI5.2}
\]

Here the copy construction and the collision quantity are exactly those
of RCI1--RCI2. In particular no weak Brownian limit is taken.

### Fourth moment of the actual integrated martingale

For \(q\ge1\), RL1's moment equations first give
\(\sup_t\mathbb E|V_t^i|^2\le C\), then
\(\sup_t\mathbb E|V_t^i|^4\le C\), uniformly in \(q\) and \(\epsilon\).
For the latter bound use

\[
 \frac d{dt}\mathbb E|V_t^i|^4
 \le -q\mathbb E|V_t^i|^4
       +6A_2\mathbb E|V_t^i|^2+A_4+q\int u^4\rho_*(u)du.
\]

Define the martingale, for \(0\le s\le T\),

\[
 M_s=\int_0^s h(T-t)\,dN_t.
\]

Let \(a_t,d_t\) be the predictable rate integrals of its squared and
fourth-power jump increments. By (RCI1.2), \(h\le q^{-1}\), the original
fourth-increment bound \(a_4\le A_4\), and
\(|u-v|^4\le8(|u|^4+|v|^4)\),

\[
 \mathbb E a_t^2\le C q^{-2},\qquad
 \mathbb E d_t\le C q^{-3}.
 \tag{RCI5.3}
\]

These estimates require only the just-established velocity fourth moment.
For example, \(a_t\le C q^{-1}(1+|V_t^0|^2+|V_t^1|^2)\), while the
fourth-power rate before multiplication by \(h^4\) is bounded by
\(C+Cq(1+|V_t^0|^4+|V_t^1|^4)\).

Write \(c_t\) for the signed third-power increment rate. Cauchy--Schwarz
on the jump measure gives \(|c_t|\le\sqrt{a_t d_t}\). The polynomial
jump formula for \(M^4\), after taking expectations, therefore gives

\[
 \mathbb E M_s^4
 \le8\int_0^s\mathbb E(M_t^2 a_t)dt
       +3\int_0^s\mathbb E d_tdt.
 \tag{RCI5.4}
\]

Indeed the exact nonmartingale terms are
\(6M^2a+4Mc+d\), and \(4|M|\sqrt{ad}\le2M^2a+2d\).
There is no unrecorded continuous martingale part. The ordinary fourth
moment localization is legitimate for each finite-cutoff process; the
bounds below then remove the localization. Equivalently its already
finite velocity fourth moments and the integration-by-parts identity
\(M_s=Y_s-Y_0+h(T-s)W_s-h(T)W_0\) give finite fourth moments of the
stochastic convolution without any spatial initial moment: bound
\(Y_s-Y_0=\int_0^sW_tdt\) by Jensen's inequality.

Put \(F=\sup_{s\le T}\mathbb E M_s^4\). Cauchy--Schwarz and (RCI5.3)
give

\[
 F\le \frac{CT}{q}\sqrt F+\frac{CT}{q^3},
 \qquad
 F\le C\left(\frac{T^2}{q^2}+\frac{T}{q^3}\right)
       \le\frac{C_T}{q^2}.
 \tag{RCI5.5}
\]

Only the terminal-time representation is needed for the next step:
\(Y_T=Y_0+h(T)W_0+M_T\). Its stochastic term has

\[
 \mathbb E M_T^2\ge2q\kappa_*\int_0^T h(t)^2dt
 \ge\frac{\kappa_* T(1-e^{-1})^2}{q}
       =\frac{b_T}{q},
 \tag{RCI5.6}
\]

since \(h(t)\ge(1-e^{-1})/q\) on \([1/q,T]\), whose length is at least
\(T/2\). Interpolation as in RCI3 gives
\(\mathbb E|M_T|\ge b_T^{3/2}C_T^{-1/2}q^{-1/2}\). Choose this positive
constant as \(c_T\). Then

\[
 \mathbb E|Y_T|\ge\frac{c_T}{\sqrt q}
                 -\mathbb E|Y_0+h(T)W_0|.
\]

In (RCI2.2), the two initial terms have upper bound
\(\mathbb E|Y_0|+h(T)\mathbb E|W_0|+\delta\). Combining these facts
with (RCI5.1) yields the first inequality in (RCI5.2). The second follows
from \(0\le h\le q^{-1}\). Notice that the initial spatial fourth moment
never entered this argument; mere \(L^1\) proximity is not being upgraded
to a fourth-moment bound.
