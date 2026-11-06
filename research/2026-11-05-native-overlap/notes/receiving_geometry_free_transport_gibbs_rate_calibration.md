# A large instantaneous Gibbs expansion can have zero receiving transport

Date: 2026-11-05. Author: `/root/receiving_pressure`.
Abbreviation: FGR.

Claim status: **WRITTEN METHOD CALIBRATION; independent audit requested.**
The fields below are bounded smooth classical examples for the actual
constant stable kernel, with a uniformly bounded original source. They
are not a sharp two-anchor native failure family and do not refute the
target Hölder estimate. They refute a proposed pointwise interface from
large Gibbs expansion to a positive receiving-transport gap. Their
integrated signed expansion is small.

## 1. The interface being tested

SSI, `../../2026-11-04-window/core_soft_minimum_transport_jacobian.md`,
blob `29b5127ee3b9df25b56830d5b89b03ddf6d14a24`, gives the exact
soft-envelope transport/Jacobian identity. RTD,
`../../2026-11-04-window/challenge_receiver_transport_damping.md`,
blob `6b718381b30b4df004498e1ee05b8ea7f5f74e85`, pays a receiving ball
on which the actual transport derivative is large and positive.
It does not assert that every large Gibbs expansion supplies such a
ball. NWC, blob `4ea4954f754ef893522e0df27f6987bc28d76a57`, and VWS,
blob `15f78a35581ffa72d5fdcb5153173ce6ed1be332`, likewise retain their
fixed/local well-shape premises and transport-invariant exceptions.

The calculation below tests the unsupported extension

> Large instantaneous Gibbs expansion, with bounded height, contact
> curvature and original source, forces a positive receiving-velocity
> transport gap of comparable size.

That extension fails already at an interior time for a constant row.
A spacetime-integrated argument with the correct signed cancellation
is not contradicted.

## 2. Exact bounded classical fields and full original source

Work in dimension one and fix `0<sigma<1`. Use the single unchanged
kernel

\[
 K(v,v+w)=|w|^{-1-\sigma},\qquad \lambda=\Lambda=1.
\]

Write

\[
 L\varphi(v)=\operatorname{P.V.}\int
       [\varphi(v+w)-\varphi(v)]|w|^{-1-\sigma}dw,
 \qquad
 c_\sigma=\int(1-\cos w)|w|^{-1-\sigma}dw\in(0,\infty).
\]

The Fourier identity is
`L cos(eta-xi v)=-c_sigma |xi|^sigma cos(eta-xi v)`.
It follows directly by even pairing and scaling; every far mark is
retained. Put `t_*=1/2`, `tau=t-t_*`, and, for integers `N>=1`,

\[
 a_N=(1+N)^{-\sigma},\qquad
 h_N(t,x,v)=2-a_N\sin(N(x-\tau v))\sin v.             \tag{FGR1}
\]

These functions are smooth and bounded on the full space, with
`1<=h_N<=3`. Their transport is exactly zero:

\[
 T h_N=(\partial_t+v\partial_x)h_N=0.                 \tag{FGR2}
\]

The exact two-frequency expansion is

\[
 h_N=2-\frac{a_N}{2}\cos(Nx-(N\tau+1)v)
           +\frac{a_N}{2}\cos(Nx-(N\tau-1)v).
\]

Consequently,

\[
 Lh_N=\frac{c_\sigma a_N}{2}|N\tau+1|^\sigma
                       \cos(Nx-(N\tau+1)v)
       -\frac{c_\sigma a_N}{2}|N\tau-1|^\sigma
                       \cos(Nx-(N\tau-1)v).            \tag{FGR3}
\]

For `0<=t<=1`, both frequencies have magnitude at most `N/2+1`.
Thus

\[
 \|Lh_N\|_{L^\infty([0,1]\times\mathbb R^2)}
 \le c_\sigma a_N(N/2+1)^\sigma\le c_\sigma.           \tag{FGR4}
\]

In the target sign convention, `f_N=h_N` is a classical solution of
`T f_N=L f_N+q_N` with `q_N=-Lh_N` and uniformly bounded source.
In the native-plus-generator convention it satisfies
`T h_N+Lh_N=Lh_N`, again with a uniformly bounded source. The kernel,
source dependence and full receiving exterior are literal, not fitted
only on a selected path. At `(t_*,x)=(1/2,0)`, the entire receiving
fiber is the constant two, so

\[
 h_N(t_*,0,v)=2,\qquad
 Lh_N(t_*,0,v)=0,\qquad
 \delta_w^2h_N(t_*,0,v)=0                              \tag{FGR5}
\]

for every velocity and every mark. In particular an actual quadratic
lower contact at center zero has zero original paired curvature.

## 3. The instantaneous expansion diverges

Fix once a smooth even compactly supported probability density `chi`,
positive on `(-1,1)` and zero outside `[-1,1]`, and numbers `b,theta>0`.
Neither these parameters nor the row depend on `N`. Set

\[
 Z_N(t,x,c)=\int\chi(v)
       e^{-[h_N(t,x,v)+b(v-c)^2]/\theta}dv,\qquad
 H_N=-\theta\log Z_N,\qquad \beta_N=E_N[v].            \tag{FGR6}
\]

At `(t_*,0,0)` the Gibbs distribution is the fixed even probability

\[
 \pi(dv)=\frac{\chi(v)e^{-bv^2/\theta}dv}
                    {\int\chi(u)e^{-bu^2/\theta}du}.
\]

Here `partial_x h_N=-a_N N sin v`. SSI1 therefore gives the exact
positive rate

\[
 \theta\partial_x\beta_N(t_*,0,0)
  =a_NN\operatorname{Cov}_\pi(v,\sin v)
  =a_NN\int v\sin v\,\pi(dv).                        \tag{FGR7}
\]

The last integral is a fixed strictly positive constant: the two means
vanish by evenness, and `v sin v>0` for `0<|v|<1`. Since `sigma<1`,
`a_NN` tends to infinity. Thus the expansion rate diverges while the
full source bound, height bound, and actual contact curvature in
(FGR4)--(FGR5) stay bounded. Every actual receiving transport derivative
is zero by (FGR2). No receiving ball with a positive transport gap
exists, however small it is chosen.

The same calculation also rules out a uniform pointwise estimate of
`theta (partial_x beta_N)_+` by a fixed combination of these bounded
quantities. It does not rule out an estimate with an additional paid
spatial derivative or a time-integrated signed term.

## 4. The full signed Jacobian debit is nevertheless small

For any fixed center `c`, let `X'=beta_N(t,X,c)` be the smooth Gibbs
flow, and let `J` be its positive initial-position Jacobian, normalized
to one at its starting time. Since `T h_N=0`, SSI3 and SSI5 reduce
exactly to

\[
 (\partial_t+\beta_N\partial_x)H_N
       =\theta\partial_x\beta_N,
 \qquad
 \theta\log J_t
       =H_N(t,X_t,c)-H_N(t_0,X_{t_0},c).               \tag{FGR8}
\]

Let `Z_b(c)=int chi(v)exp[-b(v-c)^2/theta]dv`.
The uniform amplitude in (FGR1) gives

\[
 \left|H_N(t,x,c)-[2-\theta\log Z_b(c)]\right|\le a_N.
                                                               \tag{FGR9}
\]

Hence `|theta log J_t|<=2a_N` for any such flow segment. Starting at
`(t_*,0)` improves the bound to `a_N`, because the initial soft height
is exactly the bracketed reference value. The positive logarithmic
Jacobian appearing in SSI's height debit is therefore small, despite
the unbounded instantaneous positive derivative in (FGR7).

All these flow identities concern a fixed smooth field. The velocity
support gives `|beta_N|<=1`, so from `x=0,t=1/2` the flow remains in
the target spatial interval for the remaining half unit of time.
No undefined flow limit or contact selection is used.

## 5. Consequence for the current coverage investigation

The instantaneous RTD gap test cannot be a general necessary condition
for Gibbs expansion. Free kinetic transport can produce a large
instantaneous spatial covariance while its later signed transport and
height identity cancels the apparent debt. This feature is compatible
with a bounded true original source and full stable tails.

The useful next obligation is to control the **integrated** original-row
Gibbs mean together with the signed Jacobian/height identity, retaining
receiving values and endpoint terms. Merely integrating a proposed
pointwise domination that is false in (FGR7) cannot provide that payment.

These examples have spatial oscillation amplitude `O(N^(-sigma))`.
They do not defeat every positive Hölder exponent at a fixed tuple,
and they do not carry the sharp two-color complementary native failure
structure. The exact target and the native overlap theorem remain open.
