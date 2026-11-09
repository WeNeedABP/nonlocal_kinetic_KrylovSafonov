# A common folded selector with a classical constant core

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: CFC.

Status: **written auxiliary candidate; independent audit requested**.
The pointwise comparison and own-law ledger below retain a quantitative
small-core error. They do not give a uniform core radius or uniform overlap.

## 1. Why OPRT cannot be inserted directly into CSL/YCD

Exact frozen inputs inspected in full:

- CSL, research/2026-11-04-window/challenge_smooth_selector_signed_limit.md,
  blob 11a28b6ac5c30d043c2068c73d5369eeec0cda7c; matching root audit
  f104726ba4c39b0b6d57f3ce191b794df90f1447.
- YCD, research/2026-11-04-window/challenge_alpha_young_measure_core_defect.md,
  blob 3f8565f180dad31f16cc555290d8c47bb776ded7; matching root audit
  d0c831ec10b897ab732587d25af3b64ff326e674.
- FPR, research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md,
  blob 7c1ff7b4ed5a69584c75f81e158f04698308def3; paired-trace audit
  7b5937872c29589b921b3048a48f503e08561798.
- OPRT, this window's [ordinary posterior trace](ordinary_posterior_cadlag_receiving_trace.md).
  Its common-family trace theorem is used only after constructing the new law.

There are two distinct mismatches. CSL/YCD's outer row is
\(a^I=m-(\Lambda/2)e_I\tanh(\delta_w^2F/\eta)\).
It depends on the immutable tag; a shared additive lower baseline is not
the common conditional future required by OPRT. Also FPR is variable on
arbitrarily small marks, while CSL/YCD impose a constant core. That
infinite-activity change is not covered by the finite-rate agreement or
likelihood arguments.

YCD7's covariance is integrated against its finite-core density
\(p(t,z)\,dt\,dz\). OPRT is integrated against the FPR occupation and its
actual receiving measures. Their spatial projections have not been
compared at the same physical time. Therefore OPRT does not, as written,
remove YCD's correlated moment or singular initial-fibre trace.

## 2. A literal common-law replacement

Write \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\), and set

\[
l=\lambda/2,\quad m=(\lambda+\Lambda)/2,\quad
H(u)=\min(u,1-u),\quad \psi(a)=a/\sqrt{1+a^2}.
\]

For a field \(F\), abbreviate \(H_F=H\circ F\). At fixed \(r,\varepsilon>0\)
define

\[
q_{r,\varepsilon}[F](t,z,w)=
\begin{cases}
l,& |w|\le r,\\
m-\dfrac{\Lambda}{2}
\psi\!\left(\dfrac{\delta_w^2H_F(t,z)}
{\varepsilon\min(|w|^2,1)}\right),&|w|>r.
\end{cases}                                                   \tag{CFC1}
\]

This row is increment even, independent of the tag, and lies between
\(\lambda/2\) and \(\Lambda+\lambda/2\). It consists of the additive full
stable baseline \(l\nu\) and a nonnegative perturbation on \(|w|>r\), of
potential proposal rate at most \(M_r=\Lambda\nu(|w|>r)\). Literal finite
interlacing constructs one common Markov family. Its positive-time phase
marginals have densities: after the last potential proposal before a
deterministic positive time there is a fresh positive-length additive
kinetic stable segment. No density bound uniform as \(r\downarrow0\) follows.

## 3. The error uses the raw classical field, not a Hessian of its fold

Use the backward convention

\[
(\partial_t+v\cdot\nabla_x)F+L_kF=g,\qquad
\lambda\le k\le\Lambda,\quad k(w)=k(-w).                       \tag{CFC2}
\]

Choose a supporting slope \(s\in\partial H(F)\); thus \(|s|\le1\), and
\(s=1\) below \(1/2\), \(s=-1\) above \(1/2\). Write

\[
D=\delta_w^2F,\quad D_H=\delta_w^2H_F,\quad
R_w=sD-D_H\ge0.                                               \tag{CFC3}
\]

For \(|s|=1\), \(|D|\le |D_H|+R_w\). At the fold value choose either endpoint
slope, so the same inequality holds. Either predictable endpoint convention
is compatible with the concave Tanaka formula; an additional local-time
term has the favorable sign.

For \(|w|>r\),

\[
(q-k)D_H\le-\frac{\lambda}{2}|D_H|
+\frac{\Lambda}{2}\varepsilon\min(|w|^2,1),                    \tag{CFC4}
\]

because \(|m-k|\le(\Lambda-\lambda)/2\) and
\(y\psi(y/a)\ge |y|-a\). The paired drift integrand of the folded field is

\[
(q-k)sD-qR_w=(q-k)D_H-kR_w.
\]

Consequently its outer part is bounded by

\[
-\frac{\lambda}{2}|D|-\frac{\lambda}{2}R_w
+\frac{\Lambda}{2}\varepsilon\min(|w|^2,1).                    \tag{CFC5}
\]

On the core, the exact raw-field identity gives instead

\[
(l-k)sD-lR_w
\le-\frac{\lambda}{2}|D|-\frac{\lambda}{2}R_w+\Lambda|D|.
                                                                    \tag{CFC6}
\]

Thus the core error needs only \(|\delta_w^2F|\). A potentially singular
second derivative of the concave fold has not been estimated absolutely.

Set

\[
\begin{aligned}
A_F&=\int |\delta_w^2F|\,d\nu,&
C_{F,r}&=\int_{|w|\le r}|\delta_w^2F|\,d\nu,\\
\mathcal R_F&=\int R_w\,d\nu,&
J_{d,\sigma}&=|S^{d-1}|\left(\frac1{2-\sigma}+\frac1\sigma\right).
\end{aligned}
\]

The resulting drift inequality along the actual \(q\)-law is

\[
dH_F(t,Z_t)+\frac{\lambda}{4}(A_F+\mathcal R_F)(t,Z_t)dt
\le dN_t+
\left(|g|+\frac{\Lambda}{2}C_{F,r}
+\frac{\Lambda}{4}\varepsilon J_{d,\sigma}\right)(t,Z_t)dt.
                                                                    \tag{CFC7}
\]

Concave Tanaka local time is retained on the favorable left side.
One rigorous formulation first applies the semimartingale Tanaka formula to
the classical raw field \(F(t,Z_t)\). Its jump remainder is nonnegative.
The even jump compensator pairs the two receiving remainders into \(R_w/2\).
After localization, finite annuli justify all comparisons; monotone
convergence removes the inner cutoff in the nonnegative remainders.
The raw field is classical, so its absolutely convergent paired generator
and local drift are available. This procedure does not require a pointwise
generator for \(H_F\) at its cusp.

If \(\|D_v^2F\|_{\rm op}\le M\) on the core source/receiver segments, then

\[
C_{F,r}\le \frac{|S^{d-1}|}{2-\sigma}M r^{2-\sigma}.           \tag{CFC8}
\]

This is an individual classical-field estimate. No uniform Hessian bound for
the continuous sharp profile is asserted.

## 4. Own-law native risk and receiving energy

Here is a convenient exact global statement. Assume \(F\) is bounded and
classical on the whole phase space and \([0,T]\), and that its localized
drift identities and the following quantities are integrable. Let \(I\) be
an immutable initial tag under the common law from Section 2. Define

\[
\begin{aligned}
\delta&=E|F(0,Z_0)-I|,\\
\rho_T&=\sup_{t\le T}E\,\operatorname{dist}(F(t,Z_t),[0,1]),\\
\Gamma_T&=E\int_0^T|g(t,Z_t)|dt,\qquad
\Xi_{r,T}=E\int_0^T C_{F,r}(t,Z_t)dt,\\
\mathcal B_T&=\delta+\rho_T+\Gamma_T+\frac{\Lambda}{2}\Xi_{r,T}
+\frac{\Lambda}{4}\varepsilon T J_{d,\sigma}.
\end{aligned}                                                     \tag{CFC9}
\]

All expectations here are under this NEW \(q_{r,\varepsilon}\)-law.
Since \(H(u)\ge-\operatorname{dist}(u,[0,1])\) and
\(H(F(0,Z_0))\le |F(0,Z_0)-I|\), CFC7 implies

\[
E\int_0^T(A_F+\mathcal R_F)(t,Z_t)dt\le4\mathcal B_T/\lambda.
                                                                    \tag{CFC10}
\]

For the localization passage, first keep the globally bounded raw field
fixed. The stopped folded values are uniformly bounded, and the stopping
times exhaust the conservative path. At deterministic \(T\) there is no
actual jump almost surely, because the compensator has no deterministic-time
atom. Bounded convergence therefore identifies the endpoint with
\(H_F(T,Z_T)\). Only then apply the deterministic-time bound \(\rho_T\).
One does not bound a random localization overshoot directly by \(\rho_T\).

Writing \(F(t,Z_t)=F(0,Z_0)+M_t+B_t^F\), with \(M\) a martingale after the
stated integrability/localization passage, and using
\(|q-k|\le\Lambda-\lambda/2\), gives

\[
E\,\operatorname{Var}_{[0,T]}B^F
\le\Gamma_T+\frac{2(\Lambda-\lambda/2)}{\lambda}\mathcal B_T.
                                                                    \tag{CFC11}
\]

For \(e_I=1-2I\), use

\[
|u-I|\le e_I(u-I)+2\operatorname{dist}(u,[0,1]).
\]

The martingale expectation conditional on the initial tag is zero, and hence

\[
\sup_{t\le T}E|F(t,Z_t)-I|
\le\delta+\Gamma_T+
\frac{2(\Lambda-\lambda/2)}{\lambda}\mathcal B_T+2\rho_T
\le C_{\lambda,\Lambda}\mathcal B_T.                         \tag{CFC12}
\]

For \(F^{\rm cl}=\operatorname{clip}_{[0,1]}F\), the inequality
\(|F^{\rm cl}-I|^2\le |F-I|\) implies that the ordinary phase Bayes risk
\(r_q(t)=E(I-E[I\mid Z_t])^2\) satisfies

\[
\sup_{t\le T}r_q(t)\le C_{\lambda,\Lambda}\mathcal B_T.         \tag{CFC13}
\]

OPRT now applies on this SAME common family. Its canonical receiving trace
therefore has the full actual-row bound

\[
\int_0^T\!\int\mu^q_t(dz)\!\int q_{r,\varepsilon}(t,z,w)
[b_q^{\rm tr}(t,z+(0,w))-b_q(t,z)]^2\nu(dw)dt
\le r_q(T)-r_q(0)\le C_{\lambda,\Lambda}\mathcal B_T.          \tag{CFC14}
\]

This is the precise advantage over inserting the FPR trace into YCD's
different law.

A localized statement keeps the actual stopping time, full receiving values
and folded field at the TRUE exit in CFC7. The compact source set needs a
core receiver collar for CFC8. Paying the original exterior and true-exit
terms and removing the stop are separate native-approximation duties; they
are not inferred here from continuity of \(U_\alpha\).

## 5. The quantitative gate remains

For each fixed classical field with the GLOBAL Hessian bound in CFC8,
choosing \(r\) after that bound makes \(\Xi_{r,T}\) arbitrarily small.
With only local Hessian bounds, this conclusion requires a separately paid
localization, core receiver collar and true-exit passage. Bounded global
classical regularity alone does not assert a bounded global Hessian.
If the other native budgets are small,
CFC constructs a literal common constant-core law with both a positive-time
density and small ordinary receiving energy.

However this does not restore YCD2's FIXED-radius compactness. On a
classical/native sequence the sufficient condition is
\(M_j r_j^{2-\sigma}\ll1\), so \(r_j\) can tend to zero. The bounded
perturbation modulus used in YCD2 contains
\(M_{r_j}\asymp r_j^{-\sigma}\) and is no longer uniform.

Similarly a positive common-component mass \(c(r)\) contradicts CFC13 only
after proving the compatible inequality

\[
C_{\lambda,\Lambda}\mathcal B_T(r,\varepsilon)<c(r).
\]

Small native error and selection of \(r\) AFTER each field do not establish
this rate. The elementary Hessian bound does not supply a uniform relation
between the native index and \(r\).

The next concrete test is a positive-time compactness or common-occupation
estimate for these common folded finite-core laws using CFC10/CFC14, with a
modulus effective as \(r\downarrow0\). Alternatively one needs a fixed-radius
native estimate for \(\Xi_{r,T}\). Neither is proved here. YCD7's full
functional, including its initial trace, has not been shown to vanish.

