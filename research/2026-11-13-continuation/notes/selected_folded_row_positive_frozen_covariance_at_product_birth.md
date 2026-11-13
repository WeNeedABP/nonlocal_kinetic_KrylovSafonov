# A selected folded row has positive frozen covariance at a true product birth

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **PRC-S**, version 2.
Status: proved local frozen calibration; independent audit requested.

This tests PRC's SIGNED coefficient covariance, not merely row distance.
It uses the exact folded selector on one bounded smooth two-color field
and an actual product birth. The selected covariance stays positive on
a fixed output/mark box while the full field work there tends to zero.

It does NOT produce the global native fixed-future investigation.
It does not defeat a bounded-risk clock or the retained negative
physical forms. The point is narrower: the selector relation alone
does not pay PRC's covariance by a vanishing local field-work term.

## 1. Product geometry and a fixed posterior with negative curvature

Work in dimension one, fix 0<sigma<2, and put
\[
 r(v)=c_r(1+v^2)^{-(1+\sigma)/2},\qquad
 g(v)=\exp[-(1+v^2)^{\beta/2}],\quad0<\beta<1.
\]
Let rho be JBP's fixed positive even receiver with smooth bounded
relative derivatives; rho(y) proportional to exp(-sqrt(1+y^2))
is one admissible choice. Let h be JBP's positive subexponential
position weight.

Choose a small FIXED a>0. The literal original product birth is
\[
 P(I=0)=P(I=1)=1/2,\qquad X=(2I-1)a,\qquad V\sim r,
 \tag{PCS1}
\]
with V independent of I. This is the original first-product receiver,
before a natural ground tilt. All velocities are retained.

Take tau=1 and, at first for the calculation only, epsilon=0:
\[
 O=(F,D)=(X+V,V-Y),\quad Y\sim\rho,\quad
 dN=g(V)h(F)\,dP.
\]
The two output densities are
\[
 p_i(f,d)=\tfrac12 h(f)A(f-x_i)\rho(f-x_i-d),
 \quad A(v)=r(v)g(v),\quad x_0=-a,\ x_1=a.
 \tag{PCS2}
\]
In particular, on d=f and along the physical direction (1,1),
the rho factors are equal constants rho(a), and
\[
 u(f,f)=
 {A(f-a)\over A(f-a)+A(f+a)}=:u_0(f).
 \tag{PCS3}
\]

There is a fixed s_0>0 and a fixed small neighborhood of
(s_0,s_0) on which the second physical-direction derivative of
this posterior is strictly negative. Here is a direct check.

Let l=log A, m=1+sigma, K=m+beta and
L=6m+3beta(2-beta)>0. Then
\[
 l''(0)=-K,\qquad l''''(0)=L.
\]
The log odds in PCS3 are k(f)=l(f-a)-l(f+a), and
\[
 k'(0)=2Ka+O(a^3),\qquad k'''(0)=-2La+O(a^3).
\]
For the logistic function, its first and third derivatives at zero
are 1/4 and -1/8. Therefore
\[
 u_0''(0)=0,\qquad
 u_0'''(0)=\tfrac14k'''(0)-\tfrac18[k'(0)]^3
          =-\tfrac12La+O(a^3)<0                         \tag{PCS4}
\]
once a is fixed sufficiently small. Choose s_0>0 small, then a
compact output rectangle K_O centered at (s_0,s_0), and
0<w_1<w_2<1, all fixed, so that the whole line segment
O+r(1,1), |r|<=w_2, stays in the region of negative directional
second derivative. Hence
\[
 \delta^2_{(w,w)}u(O)\le-c_0 w^2,\qquad
 O\in K_O,\quad w_1\le|w|\le w_2.                       \tag{PCS5}
\]
Shrink the choices so that all corresponding limiting velocities
f-a and f+a lie inside one small box |v|<v_0/2.

Now choose one POSITIVE Gaussian width epsilon>0 sufficiently small,
and keep it fixed afterward. In PCS2 this convolves the f coordinate
of each unweighted color density with a Gaussian of width epsilon;
the common h(f) factor is outside and cancels from u. The densities
and their first two output derivatives converge uniformly on compact
sets as epsilon decreases to zero. Their denominators have a
positive compact lower bound. Thus PCS5 survives, with c_0/2,
for this fixed positive epsilon. The posterior and output density
are independent of alpha in all that follows.

Moreover, under either conditional color and any O in K_O, the
parent velocity is concentrated in |v|<v_0: its density contains
the Gaussian factor centered at f-x_i, whose centers lie in
|v|<v_0/2. Boundedness of the other factors and a positive compact
denominator give
\[
 \sup_{O\in K_O,\ i=0,1}
 P_N(|V|>v_0\mid O,I=i)\le\delta_0                     \tag{PCS6}
\]
for any prescribed fixed small delta_0, by taking epsilon smaller.
All these parameter choices precede alpha.

## 2. One smooth field and its EXACT folded selector

Let b>0 be a sufficiently large fixed constant and c=b+1. Put
\[
 \phi_0(v)=c+b\cos v,\qquad \phi_1(v)=c-b\cos v.
\]
Choose a smooth function theta(x) in [0,1], equal to zero in a
neighborhood of -a and to one in a neighborhood of a. Define
\[
 W_\alpha(x,v)=
   [1-\theta(x)]\alpha^2\phi_0(v)
       +\theta(x)[1-\alpha^2\phi_1(v)] .
 \tag{PCS7}
\]
For small alpha this is globally bounded and smooth, with
0<=W_alpha<=1. At the two source positions it is uniformly near
the corresponding bit, for EVERY velocity:
\[
 W_\alpha(-a,v)=\alpha^2\phi_0(v),\qquad
 W_\alpha(a,v)=1-\alpha^2\phi_1(v).
\]
In particular the fold H=min(W,1-W) at those positions is
exactly alpha^2 phi_i.

Fix one physical time t_0. Use precisely GSM's selector, including
its epsilon_alpha(t_0)=alpha^2/(1+t_0)^2:
\[
 q_\alpha(x,v,w)=m_q-\tfrac{\Lambda}{2}
 \psi\!\left({\delta_w^2H_{W_\alpha}(x,v)
                    \over \epsilon_\alpha(t_0)r_0(w)}\right),
 \quad m_q={\Lambda+\lambda\over2},\quad
 \psi(z)={z\over\sqrt{1+z^2}} .
 \tag{PCS8}
\]
Here r_0(w)=min(w^2,1); it is unrelated to the velocity density r.
At both source positions all senders are outside the gray band,
so GSM's gray cutoff equals one there.

For |w|<1, set
\[
 B(v,w)=2b(1+t_0)^2\cos(v){1-\cos w\over w^2}.
\]
Then at the actual colored parents, EXACTLY,
\[
 q_\alpha(-a,v,w)=m_q+\tfrac{\Lambda}{2}\psi(B(v,w)),
 \quad
 q_\alpha(a,v,w)=m_q-\tfrac{\Lambda}{2}\psi(B(v,w)).
 \tag{PCS9}
\]
These expressions are independent of alpha. By choosing v_0,w_2
small and b large, ensure psi(B)>=9/10 throughout
|v|<=v_0 and w_1<=|w|<=w_2.

The same conclusion survives any GSM-style smooth even row q_{s,alpha}
in the structural interval with
|q_{s,alpha}-q_alpha|<=lambda/8 on these good senders.
Such smoothing cannot erase the displayed separation. Inside the
velocity box its lower-color row is at least
m_q+9Lambda/20-lambda/8, and its upper-color row is at most
m_q-9Lambda/20+lambda/8.

No global compact-phase CPB model or its global native input is
being asserted for W_alpha. The frozen selector is the exact one;
the needed uniform approximation on the good sender box is the
same actual GSM condition. Bounded uniformly continuous derivatives
of the displayed field also permit the usual local smooth
approximation there.

## 3. Positive signed covariance on a fixed actual output box

Let c_alpha(O,w) be PRC5's conditional covariance for q_{s,alpha}
under the SAME output law N of PCS1, with its fixed epsilon>0:
\[
 c_\alpha(O,w)
 =u(O)(1-u(O))
  [E_N(q_{s,\alpha}\mid O,I=1)
        -E_N(q_{s,\alpha}\mid O,I=0)] .
\]
The row is uniformly bounded outside |v|<=v_0. Taking delta_0
in PCS6 small enough, the two box bounds in Section 2 therefore imply
\[
 E_N(q_{s,\alpha}\mid O,I=1)
       -E_N(q_{s,\alpha}\mid O,I=0)
       \le-c_1\Lambda<0                               \tag{PCS10}
\]
uniformly in O in K_O, the fixed mark annulus, alpha, and the allowed
choice of smoothing. Because both output color densities are
strictly positive on K_O, u(1-u)>=c_2 there.

Combining PCS5 and PCS10 gives
\[
 c_\alpha(O,w)\delta^2_{(w,w)}u(O)\ge c_3 w^2>0
 \quad(O\in K_O,\ w_1\le|w|\le w_2).
\]
The output density has a positive compact lower bound, so
\[
 \boxed{\quad
 \int_{K_O}p(dO)
   \int_{w_1\le|w|\le w_2}
      c_\alpha(O,w)\delta^2_{(w,w)}u(O)\,\nu(dw)
             \ge c_4>0 .
 \quad}                                                   \tag{PCS11}
\]
This is a POSITIVE signed part of the exact PRC covariance, not
an absolute row distance. It uses an actual product birth with
the prescribed common velocity receiver. No coefficient or color
has been revealed to the observation.

The conclusion does not assert that the covariance integral over
ALL output points and marks is positive: cancellations elsewhere
remain available. The mark annulus is fixed and separated from zero,
so no posterior PV passage is needed.

## 4. The full local field work nevertheless vanishes

At either source position and every parent velocity,
\[
 |W_\alpha-I|\le C\alpha^2,\qquad
 \int|\delta_w^2W_\alpha|\,\nu(dw)\le C\alpha^2,
\]
\[
 \int|\Delta_wW_\alpha|^2q(w)\nu(dw)\le C\alpha^4
 \tag{PCS12}
\]
for every original even row with a fixed upper bound. These are
FULL physical-mark integrals. The cosine increments are bounded
by C min(|w|,1) and their centered increments by C min(w^2,1).

In the flat spatial color neighborhoods, W_alpha is time independent
and its kinetic transport vanishes. For a constant admissible original
row q_orig, the exact local original PDE source
\[
 h_\alpha=(\partial_t+v\partial_x)W_\alpha-L_{q_{\rm orig}}W_\alpha
\]
therefore has |h_alpha|<=C alpha^2 on those neighborhoods. This
uses the original target convention T W-L_q W=h. In CPB/GSM's
backward convention the local residual is T W+L_q W; it has the
same O(alpha^2) absolute bound here because T W=0.
Both branches obey this exact equation with their respective source
values; no one-sided source substitution is made. No small global
source through the intervening spatial transition is claimed.

Thus the right sides in PCS12 tend to zero even after conditioning
on O in the fixed box, while PCS11 does not. A pointwise/local
bound paying this signed covariance solely by those vanishing
selector-field quantities cannot follow from the selector formula
and the product geometry alone.

This does NOT contradict PRC's bounded product-source current:
the risk R on this frozen box is order one and can pay a C R term.
It also does not rule out absorption by the retained negative
physical forms or a signed spacetime cancellation.

## 5. Exact limits of the calibration

The original target is not refuted. In particular this construction
does NOT provide:
- a global near-bit two-anchor population propagated for the fixed
  NLA future interval;
- a SAME natural harmonic or Bellman reward field satisfying all
  the native fixed-future fidelity inputs;
- a small global original source through the spatial transition;
- an adverse sign for the full source-to-fine integrated current.

Those global chronology and communication premises may exclude the
local obstruction. They must be used explicitly by a proposed native
payment of PRC8; the scalar monotonicity of the folded selector and
small local work alone do not supply it.

Exact sources:
- PRC v1: bcc24c5be9d723a0ef1df376fb913221e30739fc.
- GSM v2: 56bc611c05c4d75045a0b37a1f0ff2e354fced1a.
- JBP v1: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- SOV: 4eaa97d5436f5d0e51a2960f9aecae2e14e30ee6,
  a distinct temporal row-distance calibration, not PCS11.
