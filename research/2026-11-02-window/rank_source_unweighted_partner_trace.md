# A small inverse-gap clock removes source chatter at positive quantile slope

Date: 2026-11-02. Author: /root/rank_source.
Status: new proper-CIE auxiliary estimate and trace; audit requested.
The conclusion remains an incoming source trace, not a later ordinary
receiving graph substitution.

## UPT1. Scope and conclusions

Use FRC's actual bounded-jump martingale law, bounded bracket, genuine
bounded-density annular source, and a fixed proper CIE/PRC class.
Choose one admissible CIE negative exponent a_0 with 0<a_0<1, retaining
all CIE profile and contrast restrictions. No assumption sigma<1 is
needed below. All subsequent expectations are under the actual law.

At a source tau let K_a(tau,h) denote the independent-partner average

    K_a(tau,h)=E'[sum_(tau<r<=tau+h, meetings)
                         |V_r-V'_r|^(-a) | first path].

Retain the pre-source cohorts of FRC1: incoming velocity bounded by
B_0 and the centered maximal density of the second-velocity-moment
spatial measure bounded by L. For any fixed integer p>=1 and

    0<a<a_0/(2p),

the full inverse-gap clock has the linear-age bound

    E sum_(retained tau) K_a(tau,h)^p
                                      <=C_(a,p) |I| (Lh)^p. (UPT1)

In particular, choose one a<a_0/2. If K_(<=epsilon) is the unweighted
conditional count of crossings with |V-V'|<=epsilon, then

    E sum_tau K_(<=epsilon)(tau,h)/h
                                           <=C epsilon^a. (UPT2)

Now impose PSP's whole graph, H6 moment and positive-q source
localization, including q>=c_0 and the fourth-moment spatial maximal
density. These imply FRC's localization. Write u_0=V_(tau-),
w=Delta V_tau, and q_0=q(tau,R_tau). Define the UNWEIGHTED partner
velocity measure

    Y_(tau,h)(dv')=E'[sum_(tau<r<=tau+h, meetings)
                                      delta_(V'_r)(dv') | first path].

For every bounded continuous phi and every finite r>=1,

    h^(-1) integral phi(v') dY_(tau,h)
                         ->(|w|/q_0) phi(u_0)          (UPT3)

in the finite source-Palm Lr space. In particular

    K_N(tau,h)/h ->|w|/q_0,
    TV(R;[tau,tau+h])/h ->|w|/q_0.                  (UPT4)

The count of crossings whose sign is opposite to w, divided by h,
tends to zero in every such Lr space. The negative variation of
sign(w)(R_t-R_tau), divided by h, tends to zero as well. Thus there
is no hidden first-order small-speed chatter on these finite-slope
source cohorts.

## UPT2. Interpolate the conditional inverse clock before using the tail

For one actual pair on the full available future horizon write

    N=number of meetings,
    B_b=sum_meetings |V-V'|^(-b).

CIE4 and CIE9 give, at the true post-source state (D,Y),

    E[B_(a_0)|F_tau]<=C W(D,Y),
    E[N^s|F_tau]<=C_s W(D,Y) for every finite s>0, (UPT5)

with W the same source weight as FRC, enlarged harmlessly by a
constant. All meetings are transverse; CIE excludes accumulation and
the initial joint-origin exceptional mark is null under the source
mark density.

Put theta=a/a_0. Holder in the finite crossing sum gives

    B_a<=N^(1-theta) B_(a_0)^theta.

For any r with r theta<1, conditional Holder then yields

    E[B_a^r|F_tau]
      <=(E[B_(a_0)|F_tau])^(r theta)
        (E[N^(r(1-theta)/(1-r theta))|F_tau])^(1-r theta)
      <=C_(a,r) W(D,Y).                             (UPT6)

The powers of W add to ONE. This is the needed point: squaring a
small inverse clock does not require a second moment of B_(a_0).
Choose r=2p in UPT6, which is legal by UPT1's strict exponent choice.

## UPT3. Repeat FRC's actual common-mark cone argument

Introduce p independent partners. On the dyadic bin of their and the
first particle's future velocity-increment suprema used in FRC2,
every nonzero B_a,i over (tau,tau+h] forces the same initial cone

    |D_i|<=C_(B_0) h(1+|v_i|+2^k).

Conditional Cauchy--Schwarz for the responding future bin, followed
by Holder across partners and UPT6 with r=2p, gives

    E[product_i B_a,i 1_(future bin k)|F_tau]
          <=C_N 2^(-kN) product_i W(D_i,Y_i)^(1/(2p)). (UPT7)

This is exactly FRC7's deterministic upper bound, now obtained for
the inverse clock. The bounded-jump conditional future-increment
tail is unchanged. One now integrates the SINGLE actual source mark
w, with Y_i=V_(tau-)-v_i+w. FRC8's common-mark Holder estimate applies:
the negative source factor has exponent a_0/2<1 and is integrable
uniformly under the bounded annular mark density. All remaining
quantities are pre-source, so the same ordinary source compensation
is legal.

Finally FRC9 charges each independent initial cone to Lh, with its
same sublinear positive velocity weight. Summing k proves UPT1.
No future meeting event is inserted into a jump compensator, and
the first source is not assigned a separate mark for each partner.

For |W|<=epsilon, 1<=epsilon^a |W|^(-a). Apply the p=1 version of
UPT1 to obtain UPT2. This order matters: the full conditional inverse
clock is estimated first, and only then is the small-speed cutoff
removed.

## UPT4. Convert PSP's positive weighted trace to an unweighted trace

Let Z_(tau,h) be PSP's |V-V'|-weighted partner measure. PSP gives

    Z_(tau,h)/h ->(w^2/q_0) delta_(u_0)

against every bounded continuous velocity test in every finite Palm
Lr space. This also permits bounded continuous tests of (u_0,v'):
on the compact incoming-velocity range use a finite partition in u_0
and uniform approximation, with PSP's total-mass bound paying the
error. Consequently the weighted partner mass outside a fixed
delta-neighborhood of u_0, divided by h, tends to zero in L1; use a
continuous two-variable cutoff vanishing near v'=u_0.

Split the corresponding unweighted outlier count at speed epsilon.
Above epsilon it is at most epsilon^(-1) times the weighted outlier
mass. Below epsilon, UPT2 bounds its expectation by C epsilon^a h.
First send h to zero for fixed epsilon and then epsilon to zero.
Thus

    E sum_tau h^(-1) Y_(tau,h)({|v'-u_0|>=delta})->0. (UPT8)

The actual first velocity remains close to v_+=u_0+w on the short
source interval in Palm probability, with all needed increment
moments. On the event that this deviation and |v'-u_0| are at most
delta, the crossing speed differs from |w| by at most 2 delta.
The complementary partner counts are paid by UPT8, their weighted
versions by PSP, and the bad first-path event by the uniform Lr
bounds for K_N/h and K_W/h. Hence

    [K_W(tau,h)-|w| K_N(tau,h)]/h ->0 in Palm L1.  (UPT9)

Since |w| is bounded below on the source category, PSP's weighted
mass limit proves K_N/h ->|w|/q_0 in L1. FRC supplies moments of
every larger finite order for K_N/h, so ordinary uniform
integrability upgrades this to every finite Palm Lr. The same
outlier argument proves UPT3, first for uniformly continuous tests
on a fixed compact neighborhood of the incoming velocities and
then for arbitrary bounded continuous tests using UPT8.

## UPT5. Rank variation and orientation

If the first velocity stays within a fixed fraction of the minimum
source mark and the partner stays equally close to u_0, the relative
crossing velocity has the sign of w. Thus the opposite-orientation
count divided by h tends to zero in L1 by UPT8 and the first-path
increment bound. FRC again upgrades to each finite Lr.

The exact rank identity is

    R_(tau+h)-R_tau=E' sum_meetings sign(V-V').

PRC gives

    |R_(tau+h)-R_tau|<=TV(R;[tau,tau+h])<=K_N(tau,h).

PSP's all-age source geometry gives the left endpoint divided by h
tending to |w|/q_0. The already proved unweighted mass limit gives
the same limit for the right endpoint. The squeeze and the FRC
moment bound prove the variation assertion in UPT4. The one-sided
variation formula then gives the asserted asymptotic absence of
reverse rank motion.

## UPT6. A signed source cancellation, and the remaining receiving gate

If the retained cohort is chosen by pre-source quantities and the
chosen mark channel is even, the leading signed rank response w/q_0
averages to zero. For a bounded continuous test phi(t,m), freezing
phi at the birth is legitimate by continuity of rank and the FRC
linear-age variation bound. Therefore

    h^(-1) E sum_tau integral_tau^(tau+h)
                                      phi(t,R_t) dR_t ->0. (UPT10)

The positive weighted pressure on the same cohort has the nonzero
leading mass E[w^2/q_0]. This separates the even-mark cancellation
of signed rank flux from the genuine positive pressure.

UPT3--10 still concern the incoming value u_0. They do not identify
the ordinary velocity at the later receiving pressure point. They
also do not allow the bounded continuous test in UPT10 to be replaced
by the scale-dependent derivative of BCR's nonlinear receiving ratio.
On the critical q=0 source part, the present finite-density argument
does not give a linear inverse clock; no analogous unweighted trace
is asserted there.

## Supporting arguments

- CIE4 and CIE9: conditional negative clock and exponential count.
- FRC2--4: actual future tails, one common source mark, independent
  initial kinetic cones and weighted spatial-density localization.
- PSP1--6: positive weighted partner trace and first-source geometry.
- PRC: exact rank crossing representation and variation domination.
