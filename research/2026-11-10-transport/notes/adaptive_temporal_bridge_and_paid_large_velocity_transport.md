# A smooth adaptive bridge avoids the short-time cost of the two canonical continuations

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **ATB**.
Status: new actual short-horizon construction; independent audit requested.

DTE correctly proves order p_tau transport or collision cost for two
particular continuations of DNC. Such a lower bound cannot be extended
to every time-dependent continuation on the same vanishing horizon.
The field below rotates its encoding from the old spatial orientation
through velocity and back to the reversed spatial orientation. Its full
actual transport and collision work up to sqrt(8 tau) are O(sqrt(tau)).
A bounded adjoint test pays the large-velocity transport term; no first
velocity moment or omitted jump tail is used.

The result is expressly short-horizon. It gives no small residual for
the target PDE, no ancient extension, and no fixed structural future
with O(alpha) work.

## 1. Exact data and assertion

Use DNC's d=sigma=1 normalization nu(dw)=dw/(pi |w|^2), compact initial
velocity supports near -1 and +1, active correlation
X_0=-tau V_0+tau^2 Z_I with |Z_I|<=2 tau^(-1/2), and far smooth
backgrounds near x=+6 and x=-6. Keep the immutable bit and the active
mass p_tau=1/log(e/tau).

Let b=b_(alpha,tau) be DNC's globally decreasing spatial profile, and put
\[
 \delta=\alpha/2,\qquad
 a_{\alpha,\tau}=(\tau/C_0)^\delta,\qquad
 e_{\alpha,\tau}=(1-a_{\alpha,\tau})/2.
\]
Thus on[-3,3], b(x)=e+a S(x/tau), where S decreases from one to zero
on[-1/2,1/2]. Outside that central transition the only derivatives of b
are its fixed-scale monotone joins on[-4,-3] and[3,4], bounded by one.
Its extreme values leave the DNC alpha^2 margin. Increase the fixed
constant C_0 once if necessary to dominate the fixed cutoff constants
below. This is an allowed fixed choice in DNC's construction.

Write h_tau=sqrt(8 tau), and assume tau is small enough that
20(h_tau+tau)<1. We construct a bounded smooth field F(t,x,v),
0<=t<=h_tau, satisfying
\[
 F(0,x,v)=b(x)+\alpha^2\phi(v)/\sqrt5,\qquad
 0\le F\le1,\qquad [F(t,\cdot,v)]_{C^{\alpha/2}}\le1. \tag{ATB1}
\]
For ANY actual common original increment-even continuation with the
fixed DNC row bounds, the field has
\[
 \sup_{t\le h_\tau}E|F(t,Z_t)-I|
       \le C\alpha+C h_\tau,                         \tag{ATB2}
\]
\[
 E\int_0^{h_\tau}
       \big(|TF|+A_F+\Gamma_qF+|L_qF|\big)(t,Z_t)\,dt
       \le C h_\tau,                                \tag{ATB3}
\]
where T=partial_t+v partial_x,
A_F=int|delta_w^2 F|nu(dw), and
Gamma_qF=int|Delta_w F|^2 q nu(dw).
Every mark in the original generator is retained.

In particular the continuation can be the exact time-dependent common
FPR row formed from F, with its prescribed positive regularizer. ATB
does not assert CPB's small original-equation residual or its pointwise
folded comparison for this constructed field.

## 2. The rotation and its geometric margin

Choose a fixed smooth angle theta:[0,2]->[0,pi], constant zero near zero
and constant pi near two, symmetric about one, and uniformly within
1/100 of pi s/2. Such a smooth endpoint flattening is elementary.
For 0<=t<=2 tau, s=t/tau, set
\[
 A(t)=\cos\theta(s),\qquad B(t)=-\tau\sin\theta(s),
\]
\[
 R(t,x,v)=e+a S\big((A(t)x+B(t)v)/\tau\big).          \tag{ATB4}
\]
All letters a,e in this note abbreviate the fixed DNC heights.

The following uniform free-path margin is useful:
\[
 (s-1)\cos\theta(s)-\sin\theta(s)\le-.98,
             \qquad 0\le s\le2.                    \tag{ATB5}
\]
For the unsmoothed angle, symmetry reduces the claim with constant one
to x=pi s/2 in[0,pi/2]:
(1-2x/pi)cos x+sin x>=1.
Indeed (1-sin x)/cos x=tan(pi/4-x/2), and convexity of tan on[0,pi/4]
puts it below the chord 4y/pi. Endpoint values follow by continuity.
Changing the angle by at most 1/100 changes the displayed expression
by at most .02.

Thus on the active free path x=(t-tau)v_0+tau^2 Z, the argument in ATB4
has sign opposite to v_0 and magnitude at least .98 tau |v_0|-2 tau^(3/2).
It remains on the correct flat side under a small fixed perturbation
of velocity throughout[0,2 tau].

For t>=2 tau choose one smooth width d(t) which equals tau near 2 tau,
has bounded derivative, and satisfies
\[
 \tfrac14(t+\tau)\le d(t)\le\tau+(t-2\tau)/4.
                                                               \tag{ATB6}
\]
One obtains it by smoothly turning on(t-2tau)/4 after 2 tau.
Define
\[
 R(t,x,v)=e+a S(-x/d(t)),\qquad t\ge2\tau.             \tag{ATB7}
\]
The definitions join smoothly because theta is constant pi near the
joining time and d is initially constant. This reversed spatial step
broadens at a controlled rate.

## 3. Localize the change and verify its deterministic bounds

Take an even smooth velocity cutoff chi_v, equal to one on |v|<=1.2
and zero on |v|>=1.5. Let chi_x(t,x)=chi(x/[10(t+tau)]), where chi is
smooth, one on |z|<=1 and zero on |z|>=2. Put
\[
 F(t,x,v)=b(x)+\chi_x(t,x)\chi_v(v)[R(t,x,v)-b(x)]
                         +\alpha^2\phi(v)/\sqrt5.    \tag{ATB8}
\]
At t=0, R=e+aS(x/tau)=b wherever chi_x is nonzero, proving the exact
initial condition. The modification stays inside |x|<1 for the whole
short horizon. There b and R both lie in[e,1-e]. Their convex mixture,
together with DNC's global alpha^2 margin, proves 0<=F<=1.

All velocity derivatives through order two of F are bounded by fixed
constants: during rotation |B|/tau<=1, and afterward R is independent
of v. The cutoff derivatives and phi are fixed. Since F is bounded,
\[
 A_F+\Gamma_qF+|L_qF|\le C                            \tag{ATB9}
\]
pointwise for every admissible original row. This uses the Hessian at
small marks and bounded values at all large marks.

For the normalized spatial seminorm, all modified derivatives lie in
[-1,1], with spatial Lipschitz bound C a/tau and range at most a on the
central region. Hence a central increment has size at most
a min(1,C|x-y|/tau), whose C^(alpha/2) seminorm is at most
(C/C_0)^(alpha/2)<=1. The only remaining derivatives are the original
outer joins, with Lipschitz bound one and distance at least two from
the modified region. An interval of length less than one cannot meet
both types. For length at least one use the global range bound.
The additive velocity term is constant in x. This proves ATB1.

The only issue in ATB3 is therefore absolute transport, including
unbounded incoming velocities. It is handled next.

## 4. Good paths and the compact transport terms

Let
\[
 E_t=\{\sup_{u\le t}|V_u-V_0|\le\varepsilon_0\},
 \qquad \varepsilon_0=1/100 .
\]
The original stable maximal estimate gives, uniformly in the actual
common predictable row and the starting phase,
\[
 {\mathbb P}(E_t^c)\le C t,\qquad t\le h_\tau.         \tag{ATB10}
\]
On E_t every active path has |X_t|<=2(t+tau), so chi_x=1 and chi_v=1.
The initial relation for X_0 and the bound on Z give, during the rotation,
an error at most 3 epsilon_0 tau+2 tau^(3/2) from the argument of the
free path in ATB5. Since |V_0|>=.95, the field remains on its correct
flat side. For t>=2 tau, the active distance from zero is at least
.94t-1.25tau. By ATB6 this exceeds d(t)/2. Thus the broadened reversed
step remains on the correct flat side as well.

On a background good path, X stays near its original support at +-6.
The modification and all spatial derivatives vanish there. Consequently
the transport derivative of F is zero on every good path, apart from
no terms: the added phi(v) has zero classical transport derivative too.

A useful exact decomposition is
\[
 TF=(1-\chi_x\chi_v)v b'
       +\chi_x\chi_v\,TR
       +\chi_v(T\chi_x)(R-b).                       \tag{ATB11}
\]
The last two terms are bounded by C/(t+tau) and vanish on E_t.
During rotation, the cutoff restricts |x| to C tau and |v| to1.5,
so even the coefficient A'(t)x/tau is bounded by C/tau.
After rotation, ATB6 and the support of S' give the same bound.
Also |T chi_x|<=C/(t+tau) on the velocity cutoff.

The central derivative of b is always inside chi_x=1, while its outer
joins are outside chi_x. Thus
\[
 |(1-\chi_x\chi_v)v b'|
 \le (1-\chi_v)|v|\,|b'|+C\,1_{\{3\le|x|\le4\}} .
                                                               \tag{ATB12}
\]
The constant uses the velocity cutoff for the second term. Integrating
the last term costs at most C h_tau. ATB10 pays the compact terms by
\[
 C\int_0^{h_\tau}\frac{t}{t+\tau}\,dt\le C h_\tau.    \tag{ATB13}
\]
This argument has not estimated E|V_t|, which need not be finite.

## 5. A bounded adjoint test pays the full large-velocity remainder

Define the bounded smooth odd function
\[
 \psi(v)=\operatorname{sgn}(v)[1-\chi_v(v)] .
\]
It is smooth because the bracket vanishes near zero, and
v psi(v)=|v|(1-chi_v). The bounded test Phi(x,v)=b(x)psi(v) satisfies
\[
 T\Phi=-|v|(1-\chi_v)|b'(x)|,\qquad
 L_q\Phi=b(x)L_q\psi,\qquad |L_q\psi|\le C.            \tag{ATB14}
\]
Here b'<=0 on the ENTIRE line, including both outer joins.
The generator bound uses the whole symmetric stable row and the
bounded smooth function psi.

Initially psi(V_0)=0. At time t, |Phi_t| can be nonzero only if
|V_t|>1.2, whose probability is at most C t by the original maximal
estimate. Bounded Dynkin, first localized if necessary, gives
\[
 E\int_0^t |V_u|(1-\chi_v(V_u))|b'(X_u)|\,du
       \le E|\Phi_t|+Ct\le Ct.                      \tag{ATB15}
\]
The nonnegative transport integral permits the localization limit;
the bounded terminal test and bounded full collision generator give
the uniform estimate. This is a paid adjoint identity on the actual
occupation, not a ballistic receiver substitution.

Equations ATB9 and ATB11--15 prove ATB3.

## 6. Fidelity, receiving work, and an optional native count

On a good active path, |F-I|<=e+C alpha^2. On a good background path,
|F-I|<=C alpha^2. DNC's p_tau e<=C alpha and ATB10 prove ATB2.
For any fixed probability velocity receiver eta,
\[
 E\int_0^{h_\tau}\int
       |F(t,X_t,y)-I|\eta(y)\,dy\,dt\le h_\tau.       \tag{ATB16}
\]
This elementary estimate is relevant because the native spatial
receiving hypothesis is time integrated. It is not asserted pointwise
uniformly small at each time through the encoding layer.

If desired the same estimates hold with the native original product
count weight 1+N_t, provided its actual intensity is uniformly bounded
and N_0=0. This is exactly the original reserved source count scope.
Indeed E N_t^2<=Ct on this short horizon, so Cauchy-Schwarz and ATB10 give
E[N_t 1_(E_t^c)]<=Ct. These bounds pay the compact transport terms and
the uniformly bounded velocity work.

For the remaining adjoint integral apply the jump product formula to
N_t Phi_t. Its count/jump cross term is the literal postjump source
value of Phi, bounded by one, and has expected total at most Ct.
The N L_q Phi term is O(t^2), while
E|N_t Phi_t|<=sqrt(E N_t^2)sqrt(P(|V_t|>1.2))<=Ct.
This proves the count-weighted analogue of ATB15. No source velocity
is replaced by the incoming one.

The weighted phase error is at most C alpha+Ct as well: on the good
active population use the conditional bound E[N_t|initial phase]<=Ct,
and on the bad event use the preceding Cauchy bound. The weighted
receiving work is at most Ct. These are estimates on the original law
with its actual count and receiving marks.

The natural Doob continuation started from the SAME compact-velocity
prior has a uniformly bounded per-state likelihood on this prefix.
Thus every explicitly listed nonnegative path/count work transfers
by that bound. Its own full small-mark estimates and large-mark rate
also give Gamma_Q F+|L_Q F|<=C from the uniform velocity derivatives.
This compact-start comparison uses GSR2, not a product-birth identity.
It does not make the initial DNC prior a genuine native product source.

Finally the crude full receiving entropy estimate with denominator
G+G_y+alpha is at most C h_tau/alpha, since its numerator bracket is
uniformly bounded. Choose a permitted diagonal with h_tau<=alpha^2,
for example tau=exp(-alpha^(-1/2)) for small alpha. Then all phase,
transport, full curvature, bracket, time-integrated spatial receiving,
and this crude entropy work are O(alpha) on[0,h_tau]. Yet
p_tau/alpha tends to infinity.

## 7. Consequence and the remaining temporal gate

For the very same initial DNC field and prior, the static continuation
spends order p_tau by time3tau, and the free-transport continuation
spends order p_tau by time h_tau, as DTE proves. The adaptive continuation
above spends only O(h_tau) transport and raw collision work and retains
O(alpha+h_tau) bit fidelity there. Therefore those two canonical lower
bounds cannot be promoted to a universal lower bound for arbitrary
time-dependent fields on that vanishing interval.

The construction does NOT supply any of the following:

- a cheap continuation up to one fixed structural future time;
- a small residual for the target kinetic equation or its Pucci
  comparison at every phase point;
- an ancient sharp-field extension or a normalized full spacetime
  sharp-field modulus;
- the genuine product birth or a positive-age realization of DNC,
  already excluded by DTE's PTC transfer.

No universal temporal obstruction has been disproved under those
stronger full native premises. The next substantive obligation is
precisely the fixed-horizon common-law constraint, rather than another
short-time comparison with either canonical field.

Exact dependencies:
DNC 33a3ec774873e748fc2344ae209a381696b9b25a;
DTE 796e3062c681ca3af1b1ebdfe50ec99437fca374 and matching audit
e9b297d11e18545a6d49d4cd17b2d93f5894aaaf;
GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d for the distinction
between actual occupation work and the stronger original-equation input.
The original maximal estimate is the same complete-row estimate used
in FCR 775a04e4550b65c10e010bb23cd901c08bf592b7 and PTC.

Written and preserved through the functioning GitHub connector after
the local executor outage. No numerical test or local execution is claimed.
