# KDM30 — Kinetic Fourier-ray damping of the complete radial remainder

**18 November 2026. Status: proved auxiliary full-future estimate;
independent audit requested.**

This extends FTM30's homogeneous constant-row calibration to genuinely
kinetic Fourier rays, including a velocity-frequency focus. It bounds
the complete time-integrated canonical angular remainder, including
all large marks. The original row is constant. Neither the exact
two-anchor normalization nor an arbitrary-row future estimate is claimed.

Source: FTM30 v3 e19e3c22b8541480a637a54dddcc1d40679eba7f and its
audit 5e4a707ea9bcda23d872b4cdce8e0add88729ae8; GHR30
7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2.
The large-mark focus estimate in Section 4 was pointed out by /root.

## 1. A uniform kinetic action integral

Fix \(d\ge1\), \(0<\sigma<2\), \(\nu>0\), and \(M\ge0\).
For \(b_0,k\in\mathbb R^d\), put
\[
 B=|b_0|+|k|^{1/(1+\sigma)}>0,\qquad
 b(u)=b_0+ku,\qquad
 J(u)=\int_0^u|b(s)|^\sigma ds .
\]
Then
\[
 \int_0^\infty e^{-2\nu J(u)}|b(u)|^Mdu
                         \le C_{\sigma,M,\nu}B^{M-\sigma}.
                                                               \tag{1}
\]
The constant does not depend on the angle between \(b_0\) and \(k\),
or on whether the ray crosses zero.

To prove this, set \(u=B^{-\sigma}\tau\),
\(a=b_0/B\), \(c=k/B^{1+\sigma}\). Then
\[
 |a|+|c|^{1/(1+\sigma)}=1,\qquad
 J(B^{-\sigma}\tau)=\int_0^\tau|a+cs|^\sigma ds .
\]
Finite-dimensional norm equivalence for affine functions on \([0,1]\)
gives
\[
 \int_0^\tau|a+cs|^\sigma ds
       \ge c_\sigma\tau\bigl(|a|^\sigma+|c\tau|^\sigma\bigr).
                                                               \tag{2}
\]
For example, normalize the pair \((a,c\tau)\) by the sum of its
norms; the integral of the nonzero affine function has a strictly
positive minimum on that compact set. Its span has dimension at
most two, so the same proof is uniform over the ambient dimension.

For \(\tau\ge1\), the normalization implies that the right side of
(2) is at least a fixed multiple of \(\tau\): either
\(|a|\ge1/2\), or \(|c|\ge2^{-(1+\sigma)}\).
Also \(|a+c\tau|\le1+\tau\). The resulting exponentially weighted
polynomial integral is uniformly finite. Scaling back proves (1).

One also has the exact identity
\[
 \int_0^U e^{-2\nu J(u)}|b(u)|^\sigma du
                 =\frac{1-e^{-2\nu J(U)}}{2\nu}\le(2\nu)^{-1}.
                                                               \tag{3}
\]
No lower bound on the instantaneous frequency is used in (3).

## 2. Exact whole-future kinetic modes

Let \(m_0=(\lambda+\Lambda)/2\), and let \(c_{d,\sigma}>0\)
be defined by \(L_\sigma\cos(b\cdot v)
=-c_{d,\sigma}|b|^\sigma\cos(b\cdot v)\), with
\(L_\sigma f=\frac12\int\delta_w^2f\,|w|^{-d-\sigma}dw\).
Fix \(0<T\le1\). For each mode \(j\), choose \(k_j,b_{T,j}\in\mathbb R^d\),
\[
 B_j=|b_{T,j}|+|k_j|^{1/(1+\sigma)}\ge1,\qquad c_j\ge0,
\]
\[
 b_j(t)=b_{T,j}+k_j(T-t),\quad
 J_j(u)=\int_0^u|b_{T,j}+k_js|^\sigma ds,\quad
 a_j(t)=c_jB_j^{-2}e^{-m_0c_{d,\sigma}J_j(T-t)}.
\]
For a finite number \(N\) of modes, set
\[
 H(t,x,v)=G\alpha+\alpha^2\sum_{j=1}^N
        a_j(t)\cos\bigl(k_j\cdot x+b_j(t)\cdot v+\phi_j\bigr).
                                                               \tag{4}
\]
The free-flight derivative of every cosine phase is zero, while
\(a_j'=m_0c_{d,\sigma}|b_j(t)|^\sigma a_j\). Therefore
\[
 (T+m_0L_\sigma)H=0                                      \tag{5}
\]
on the complete future strip.

If \(\sum_jc_jB_j^{-2}\le C_0\), then
\(|H-G\alpha|\le C_0\alpha^2\); choosing alpha sufficiently small
gives \(G\alpha/2\le H\le2G\alpha<1/4\).
This is a single positive-height calibration, with no fold switches.

Take the actual prescribed row
\[
 q(t,z,w)=m_0-\frac{\Lambda}{2}
    \tanh\left(\frac{\delta_w^2H(t,z)}
                        {\alpha^2\min(|w|^2,1)}\right).
                                                               \tag{6}
\]
It retains every mark and lies in
\([\lambda/2,\Lambda+\lambda/2]\). Its exact native drift is
\[
 (T+L_q)H=-K,\qquad
 K=\frac{\Lambda}{4}\int\delta_w^2H
     \tanh\left(\frac{\delta_w^2H}{\alpha^2\min(|w|^2,1)}\right)
                         \nu_\sigma(dw)\ge0.                   \tag{7}
\]
The native material derivative and curvature satisfy
\[
 \sup_t\bigl(\|TH\|_\infty+\|A_H\|_\infty+\|K\|_\infty\bigr)
       \le C\alpha^2\sum_j c_jB_j^{\sigma-2},                    \tag{8}
\]
\[
 \int_0^T\bigl(\|TH\|_\infty+\|A_H\|_\infty+\|K\|_\infty\bigr)dt
       \le C\alpha^2\sum_jc_jB_j^{-2}.                           \tag{9}
\]
For (8), scale as in Section 1 and use boundedness of
\(e^{-\nu J(u)}|b(u)|^\sigma/B^\sigma\).
For (9), use the first-power version of (3). These are pointwise
phase bounds, so they hold along every actual law with row (6).

## 3. Small-mark radial remainder

Write \(w=r\omega\). Its bounded angular limit is
\[
 q_{\rm ang}(t,z,\omega)=m_0-\frac{\Lambda}{2}\tanh\left[
       -\sum_j a_j(t)(b_j(t)\cdot\omega)^2
                    \cos(k_j\cdot x+b_j(t)\cdot v+\phi_j)\right].
                                                               \tag{10}
\]
It is even in \(\omega\) and independent of \(r\).

For \(0<r\le1\), the Lipschitz property of tanh and
\(|1-2(1-\cos s)/s^2|\le C\min(s^2,1)\) give
\[
 |q-q_{\rm ang}|
 \le C\min\left\{1,\sum_j
        a_j(t)|b_j(t)|^2\min(|b_j(t)|^2r^2,1)\right\}.           \tag{11}
\]
Let \(0<\kappa\le1/2\). The radial integral satisfies, for all \(n\ge0\),
\[
 \int_0^1\min(n^2r^2,1)^2r^{-1-\sigma\kappa}dr
                         \le C_{\sigma,\kappa}n^{\sigma\kappa}.
                                                               \tag{12}
\]
For \(n<1\), its left side is \(n^4/(4-\sigma\kappa)\),
which obeys the same bound; this includes the frequency focus.

The squared norm of the \(j\)-th summand in (11), in
\(L^2(dt\,r^{-1-\sigma\kappa}dr\,d\omega)\), is at most
\[
 C c_j^2B_j^{-4}
   \int_0^T e^{-2m_0c_{d,\sigma}J_j(u)}
                         |b_{T,j}+k_ju|^{4+\sigma\kappa}du
 \le C c_j^2B_j^{-\sigma(1-\kappa)},                            \tag{13}
\]
by (1). Minkowski sums the square roots of these bounds.

## 4. Every large mark, including the focus

For \(r>1\), comparison of the true second-difference coefficient
with the angular coefficient gives, for one summand,
\[
 C a_j(t)\bigl[\min(1,|b_j(t)|^2r^2)+|b_j(t)|^2\bigr].
\]
After squaring and integrating the full large-mark tail,
\[
 \int_{|w|>1}(\text{this summand})^2\nu_\sigma(dw)
 \le C a_j(t)^2
       \bigl[\min(1,|b_j(t)|^\sigma)+|b_j(t)|^4\bigr].           \tag{14}
\]
Indeed the first radial integral is
\(\int_1^\infty\min(1,n^4r^4)r^{-1-\sigma}dr
 \le C\min(1,n^\sigma)\).
Its behavior for \(n<1\) cannot be replaced only by \(n^4\).

The first term of (14) integrates in time to at most
\(C c_j^2B_j^{-4}\), by (3). The second integrates to at most
\(C c_j^2B_j^{-\sigma}\), by (1) with \(M=4\). Since
\(B_j\ge1\), \(0<\sigma<2\), and \(0<\kappa<1\), both are bounded by
\[
 C c_j^2B_j^{-\sigma(1-\kappa)}.                               \tag{15}
\]
Minkowski again sums the square roots. Thus no tail or near-zero
instantaneous frequency is discarded.

## 5. Complete norm and actual occupation consequence

There is a bounded deterministic even envelope \(\epsilon(t,w)\)
for \(q-q_{\rm ang}\), obtained by capping the bounds above, such that
\[
 \int_0^T\!\int\epsilon(t,w)^2
      \min(1,|w|^{\sigma(1-\kappa)})\nu_\sigma(dw)\,dt
 \le C_{\sigma,\kappa,d,m_0,\Lambda}
       \left[\sum_{j=1}^N
             c_jB_j^{-\sigma(1-\kappa)/2}\right]^2.             \tag{16}
\]
The constant is independent of \(T\le1\), the number of modes, their
directions, their velocity-focus times, and the phases \(\phi_j\).

For instance, geometric \(c_j\) and sufficiently rapidly geometric
\(B_j\) make (8), (9), and (16) uniform in the number of modes.
The time-dependent-envelope form of GHR proved in FTM then gives
a structural actual \(L^\gamma\) occupation bound for (6), without
initial moments, whenever the right side of (16) is uniformly bounded
for one fixed positive \(\kappa_0\). This is the same original selected
law throughout the estimate.

The kinetic focusing example \(b_T=0\), \(|k|=B^{1+\sigma}\)
has its relevant velocity-frequency scale \(B\) a time
\(B^{-\sigma}\) before the focus. Equation (16) pays that layer
rather than assuming the frequency is fixed over the future strip.

This is a quantitative constant-row future mechanism. A variable
original row introduces an actual coefficient/field interaction in
the mode evolution; no bound for it is supplied here. The exact
two-anchor normalization and the unrestricted native comparison
problem remain separate.
