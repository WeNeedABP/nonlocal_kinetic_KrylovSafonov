# Native Lipschitz spatial curves with linear receiving-fiber purity

**NLC31 v1, 18 November 2026.** Author: /root/communication.
Status: auxiliary geometric selection lemma; written proof, independent
review requested. It does not provide a regular dependence of future
original laws on the birth time, or a same-clock overlap theorem.

Inputs are the exact sharp ancient profile and its true finite-horizon
MRP laws, source blob 24bf43568433987c8b6f000bae1ca60d227d8b25 and audit
15450747f135539d2ae4b766654532b2c57a0183, together with STE
a1de247bcedcfc1a67087f94cacc7252ab3a76b2. All are in
research/legacy-root/notes/2026-10-27a/. The proof uses the same
positive first-record compensation convention as DRS30/FTL31, but
a finite channel covering all receiving velocities.

## 1. Statement

Fix a structural tuple, a horizon \(0<H\le1\), and the two exact
unit-separated sharp anchors. Let \(U_\alpha\) be the reflected sharp
profile, with \(U_\alpha(0,z_i)=i\), and put
\(b_\alpha=\operatorname{clip}_{[0,1]}U_\alpha\).
For every sufficiently small fixed \(\alpha>0\), there are two
deterministic spatial curves \(x_i^\alpha:[0,H]\to\mathbb R^d\) such that

\[
 x_i^\alpha(0)=x_i,\qquad
 |x_i^\alpha(t)-x_i^\alpha(s)|\le M|t-s|,                 \tag{1}
\]

with one structural finite \(M\), and one fixed smooth positive
probability density \(r(v)\) on all \(\mathbb R^d\), independent of
\(\alpha\), for which

\[
 \int_0^H\int_{\mathbb R^d}
 r(v)|b_\alpha(t,x_i^\alpha(t),v)-i|\,dv\,dt
                         \le C_H\alpha.                 \tag{2}
\]

The curves are positions of individual genuine original paths on
explicit bounded-velocity events. Selecting a path is only an
existence argument for the deterministic field inequality (2);
it does not turn that path into a positive-mass stopped sublaw.
The conclusion holds in every dimension.

## 2. A bounded own stop has linear native bit deficit

On the original MRP law from anchor \(i\), every honest stop
\(\tau\le H\), including independent marking coins, satisfies

\[
                  E_i|b_\alpha(\tau,Z_\tau)-i|
                                  \le C_H\alpha.        \tag{3}
\]

The exact \(U_\alpha\) is a true uniformly integrable martingale
on this finite horizon. STE's global range estimate and the true
stable path-maximum moment bound imply

\[
 E_i\sup_{0\le t\le H}
 \operatorname{dist}(U_\alpha(t,Z_t),[0,1])
                                  \le C_H\alpha.        \tag{4}
\]

The spare positive phase moment above the exponent ceiling pays
the logarithm in STE's range bound, uniformly in \(\alpha\).
For \(i=0\), optional sampling gives \(EU_\alpha(\tau)=0\) and

\[
 E b_\alpha(\tau)
 =E[U_\alpha(\tau)^--(U_\alpha(\tau)-1)^+]
 \le E\operatorname{dist}(U_\alpha(\tau),[0,1]).
\]

For \(i=1\) use \(EU_\alpha(\tau)=1\) and the reversed clipping
identity. This proves (3). The proof uses linear bit fidelity;
using only the quadratic jump energy would introduce an avoidable
square-root loss.

## 3. A finite actual channel covers the whole velocity fiber

Let \(M_0\) bound the two initial velocities. The true maximal
estimate permits a structural \(M>M_0\) such that

\[
 G=\{\sup_{0\le t\le H}|V_t-V_0|\le M-M_0\}
                       \quad\hbox{has probability at least }3/4.
                                                               \tag{5}
\]

Choose a smooth positive probability density \(r(v)\) with

\[
 r(v)\le C_r(1+M+|v|)^{-d-\sigma}.                       \tag{6}
\]

For example a suitable normalized power of
\(1+|v|^2\) works, with structural constants. If \(|V_{t-}|\le M\),
the original lower kernel bound gives

\[
 K_t(v-V_{t-})\ge
 \lambda(M+|v|)^{-d-\sigma}
 \ge(\lambda/C_r)r(v).                                  \tag{7}
\]

At the immaterial single point \(v=V_{t-}\), use the measure
interpretation of the kernel. Choose

\[
        0<a_0\le\min(\lambda/C_r,\;1/(4H)).              \tag{8}
\]

Until the first tag and while the original velocity has remained
in the prescribed quiet band, mark a subchannel of true jumps with
postvelocity intensity \(a_0r(v)\,dv\,dt\). This finite, not
separately even, subchannel is an ordinary thinning of actual
jumps; the complete original row and its characteristics are
unchanged. Denote its first tag time by \(S\), and set
\(T=S\wedge H\), with the fallback if no tag occurs.

By (3),

\[
 E_i[{\bf1}_{\{S\le H\}}
       |b_\alpha(S,X_S,V_S)-i|]\le C_H\alpha.             \tag{9}
\]

Let \(A_t\) be the predictable event of quiet prehistory and no
previous channel tag. Positive first-point compensation rewrites
the left side as

\[
 a_0 E_i\int_0^H {\bf1}_{A_t}
       \int r(v)|b_\alpha(t,X_t,v)-i|\,dv\,dt.            \tag{10}
\]

Position does not jump at the receiving velocity mark. Equation
(10) uses the actual original row; no deterministic-flight
replacement is made.

The expected number of channel tags before \(H\) is at most
\(a_0H\le1/4\). Hence the event

\[
                     E=G\cap\{\hbox{no channel tag by }H\}
\]

has probability at least \(1/2\). On this *whole-path* event,
\(A_t\) holds at almost every \(t\). Restricting the nonnegative
compensator integral in (10) to \(E\) gives

\[
 E_i\!\left[{\bf1}_E
       \int_0^H\int r(v)|b_\alpha(t,X_t,v)-i|\,dv\,dt
       \right]\le C_H\alpha/a_0.                        \tag{11}
\]

The future event \(E\) is used only for this positive lower bound.
The law conditional on \(E\) is not asserted to have the original
generator or martingale property.

Because \(P_i(E)\ge1/2\), at least one path in \(E\) has the
nonnegative integral in (11) at most \(2C_H\alpha/a_0\).
Its position is \(M\)-Lipschitz, since its actual velocity is
bounded by \(M\). Select one such path for each color. This proves
(1)--(2), absorbing the fixed channel rate into the constant.

## 4. A compact curve family and an exact crossing limitation

Define the receiving mean

\[
                  m_\alpha(t,x)=\int r(v)b_\alpha(t,x,v)\,dv.
\]

Binary linearity makes (2) equivalent to

\[
              \int_0^H|m_\alpha(t,x_i^\alpha(t))-i|\,dt
                                      \le C_H\alpha.    \tag{12}
\]

The sharp same-time modulus gives

\[
 |m_\alpha(t,x)-m_\alpha(t,y)|
                         \le |x-y|^{\alpha/(1+\sigma)}. \tag{13}
\]

Consequently

\[
 \int_0^H
 \left[1-|x_1^\alpha(t)-x_0^\alpha(t)|^{\alpha/(1+\sigma)}
 \right]_+dt\le2C_H\alpha.                              \tag{14}
\]

For \(a\ge0\), \(1-e^{-a}\ge(1-e^{-1})\min(a,1)\).
Thus (14) supplies the uniform truncated logarithmic separation bound

\[
 \int_0^H
 \min\!\left\{\log_+\frac1{|x_1^\alpha(t)-x_0^\alpha(t)|},
              \frac{1+\sigma}{\alpha}\right\}\,dt
                                      \le C'_H.         \tag{15}
\]

The constants are independent of \(\alpha\). By uniform boundedness
and (1), a sequence of these curve pairs has a uniformly convergent
subsequence. If \(x_i\) are its limiting Lipschitz curves, Fatou's
lemma applied to fixed truncations and then monotone convergence yield

\[
 \int_0^H\log_+\frac1{|x_1(t)-x_0(t)|}\,dt\le C'_H.       \tag{16}
\]

Their coincidence set therefore has zero time measure. Isolated
crossings remain possible: a linear crossing has an integrable
logarithmic singularity. A crossing-time law can concentrate on a
small bad-time set, and (12) gives no uniform bound on that density.

The stronger source geometry is useful but does not permit
differentiation of a rough original continuation with respect to its
birth time. Its proof only constructs the curves and pays the native
receiving field on them. A genuine quantitative crossing-time or
source-sensitive transport estimate is the remaining obligation.

