# The critical pressure flux has no pointwise favorable sign

Date: 2026-10-29. Author: /root/receiver_trace.
Status: written exact diagnostic; independent audit requested.
This is not a counterexample to the Holder target or to an integrated trace budget.

## TFS1. Claim

For the actual bounded-jump stable kinetic class in dimension one, the
third-moment flux in TLP4.2 can have either sign even at a smooth compact
initial phase density and an additive, increment-even stable velocity
kernel. There is a sequence of such initial densities for which

    initial critical logarithmic entropy <= C,
    every fixed velocity moment <= C_m,
    integral b a_0 dx <= C,

but the positive instantaneous flux

    -integral b_x C3 dx >= c n-C                         (TFS1.1)

tends to infinity. Thus no estimate absorbing that flux pointwise in
time into a fixed multiple of the displayed actual quadratic production
plus a structural constant can hold for all smooth actual states.

This does not rule out a time-integrated bound. The high-frequency
state may persist only for a shrinking time. The construction identifies
the precise limitation of a proposed sign or instantaneous absorption
argument, not a failure of dynamic cancellation.

## TFS2. A smooth velocity family with independently prescribed variance and skewness

Choose one even C_c^infinity probability density eta on a sufficiently
small interval about zero, with variance kappa_2<1/100. Let
eta_c(v)=eta(v-c). For parameters theta in [0.19,0.21] and
|kappa_3|<=1/100, fix B=1/50 and put

    A=theta-kappa_2-4B,
    b_m=kappa_3/6,       a_m=-2b_m,
    w_(+1)=(A+a_m)/2,    w_(-1)=(A-a_m)/2,
    w_(+2)=(B+b_m)/2,    w_(-2)=(B-b_m)/2,
    w_0=1-A-B.

All five weights are strictly positive in the stated parameter range.
The smooth probability density

    rho_(theta,kappa_3)
       =w_0 eta_0+w_(+1)eta_1+w_(-1)eta_(-1)
                   +w_(+2)eta_2+w_(-2)eta_(-2)

has exactly

    mean 0,       variance theta,       third moment kappa_3. (TFS2.1)

Indeed its center mean is a_m+2b_m=0; its second moment is
A+4B+kappa_2=theta; and its third moment is
a_m+8b_m+3kappa_2(a_m+2b_m)=6b_m=kappa_3.
Its support and every velocity moment are bounded uniformly.

## TFS3. A compact smooth actual initial law

Take a smooth compact probability density p(x) which equals one on
a nonempty open interval U. Choose a nonzero nonnegative
a in C_c^infinity(U). Normalize a so 0<=a<=1. Fix
theta_0=1/5 and 0<epsilon,delta<=1/100, and set

    theta_n(x)=theta_0+epsilon a(x)sin(nx),
    kappa_(3,n)(x)=delta a(x)cos(nx),
    f_(0,n)(x,v)=p(x)rho_(theta_n(x),kappa_(3,n)(x))(v). (TFS3.1)

These are smooth compact probability densities. Their moment fields
satisfy u=0, P=p theta_n, and C3=p kappa_(3,n).

Let V be the additive pure-jump martingale with density
lambda 1_{|w|<=R}|w|^(-1-sigma), for any fixed R>0,
0<sigma<2; let X'=V and use f_(0,n) as the initial phase law.
This is an actual bounded-jump stable law with fixed positive quadratic
production

    a_0(x)=a_2 p(x),
    a_2=lambda integral_{|w|<=R} w^2 |w|^(-1-sigma)dw.

The smooth initial density makes its moment equations and the
instantaneous entropy identity legitimate at the initial time.
One can equivalently evaluate at sufficiently small positive times,
using continuity for each fixed n. No assertion of a time interval
uniform in n is needed.

## TFS4. Direct flux calculation

On U, p=1 and r=1/theta_n>2. The cutoff in TLP4 is therefore one, and

    b(theta)=theta^(-3/2)log(e+1/theta).

Its derivative is strictly negative:

    b'(theta)
       =-(3/2)theta^(-5/2)log(e+1/theta)
         -theta^(-5/2)/(e theta+1) <0.                 (TFS4.1)

There are fixed c,C>0 with -C<=b'(theta)<=-c throughout
[0.19,0.21]. Since C3 vanishes outside supp(a), the entire entropy
flux is

    -integral b_x C3
       =-epsilon delta n integral
             b'(theta_n)a^2 cos^2(nx) dx
         -epsilon delta integral
             b'(theta_n)a a' sin(nx)cos(nx) dx.        (TFS4.2)

The second term is uniformly bounded. The first is at least

    c epsilon delta n integral a^2 cos^2(nx)dx.

By the elementary Riemann--Lebesgue lemma, the last integral converges
to (1/2)integral a^2>0. This proves (TFS1.1). Replacing
kappa_(3,n) by its negative reverses the sign of the entire flux.

The entropy H=p Phi(p^2/theta_n) is uniformly integrable because
p is fixed bounded, theta_n has fixed positive lower and upper bounds,
and H vanishes where p^2/theta_n<=1. The source term integral b a_0
is uniformly bounded for the same reason. Thus the positive flux
cannot be controlled by these pointwise quantities with a structural
constant.

## TFS5. Compatibility with Gaussian smoothing and the exact limitation

The calculation used the smooth unsmoothed moment fields. For each
fixed n it also applies to all sufficiently small Gaussian spatial
scales s with the same sign and, for example, half the positive lower
bound in (TFS1.1). Here p_s,j_s,P_s,Q_s converge with their first
derivatives uniformly on compacts. Each conditional velocity law is
a mixture of the same compact velocity components with variance at
least 0.19; spatial Gaussian mixing therefore preserves a uniform
positive variance lower bound. The cutoff Phi'=0 for r<=1 forces
b_s=0 unless p_s is bounded below. Since p is compactly supported
and p_s has uniform tails as s decreases, these active sets lie in
one fixed compact interval. This supplies dominated convergence for
the whole flux and source integrals.

The obstruction is therefore relevant to the smoothed actual entropy
identity used in TLP. It does not rely on a zero-noise free law,
a monokinetic ansatz, or a nonadmissible asymmetric jump source.

What remains possible is an estimate of the time-integrated positive
flux using the original dynamics, with cancellations or dispersion
between different times. That is precisely the route left open by
this diagnostic.

Dependencies: TLP4 in trace_critical_log_pressure_criterion.md;
the moment equations in
research/2026-10-28-window/inverse_pressure_rank_trace_criterion.md.
All construction and flux calculations are given above.

