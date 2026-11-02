# A full phase entropy balance from the forward--backward product rule

Date: 2026-11-02. Author: /root/signed_current.
Status: candidate auxiliary identity; independent audit requested.
This keeps the original state generator and the actual POSTphase at
every reverse dissipation event. It gives a normal physical threshold
current, but does not construct its required Minty lift or source-cohort
restriction.

## FPE1. Scope and a pair of compatible one-sided versions

Use the selected EOS scalar bounded-jump actual law, its genuine ASP
source, the whole ordinary graph, and RBE's fixed-h reverse projection.
Write Z=(X,V), mu_t=Law(Z_t), and a_h(t,Z_t)=E[T_h(t)|Z_t]. Set

       B_t=Phi(A_h(t+)),

where Phi is convex C2 on [0,infinity), has bounded second derivative
and at most quadratic growth. B is the physical RIGHT version of
the regulated reverse process. It agrees with Phi(a_h(t,Z_t))
dt dP-almost everywhere. Its physical left trace B_(t-) is recovered
from past time averages, so is forward predictable. These statements
do not require that B itself be a forward semimartingale.

In reverse time, the physical LEFT version is the usual cadlag
semimartingale. Its left integrand convention is the physical RIGHT
trace. All ordinary-time identities use the common dt version; choose
generic deterministic entropy endpoints as in RBE, or retain the
corresponding one-sided faces. Complete the two filtrations in their
own usual directions. No equality of exceptional-time conditional
expectations is inferred just from those completions.

## FPE2. The exact two-sided product formula

Let f(t,x,v) be a smooth bounded test with bounded kinetic generator
and a bounded velocity gradient; compactly supported smooth tests
suffice. The original forward martingale problem gives

 df(t,Z_t)=[partial_t f+v partial_x f+L_k f](t,Z_t)dt+dM_t^f,

with a uniformly bounded bracket rate on the retained horizon. The
last fact follows directly from the stable upper bound and the
bounded first velocity derivative, in the bounded-jump setting.

At deterministic partition points the algebra is EXACT:

 B_(t_(i+1))f_(t_(i+1))-B_(t_i)f_(t_i)
   =B_(t_i)[f_(t_(i+1))-f_(t_i)]
        +f_(t_(i+1))[B_(t_(i+1))-B_(t_i)].          (FPE1)

The partition points may all be chosen outside the countable set
of deterministic times having a nonzero expected reverse jump-square.
At every chosen point the two versions of B agree almost surely,
so the left coefficient is the forward-adapted past trace. This
avoids silently treating an exceptional right-germ value as an
ordinary forward predictable value. A deterministic dense set of
such good points and partitions of vanishing mesh suffice.

The first sum converges to the FORWARD stochastic integral with
integrand B_-. The bracket of M^f is bounded by a constant times dt;
regulated paths give pointwise convergence at all but their countably
many discontinuities, and the fixed-h supremum moments give L2
convergence of the integrands. Its finite-variation part passes in L1.

The second sum is minus the BACKWARD stochastic integral of f with
respect to the reversed B. Its predictable integrand is the physical
right trace f(t,Z_t). The actual phase path is cadlag, so the step
approximants converge to that trace at every interior time in the
backward-left convention, including simultaneous jumps. Boundedness
of f and finiteness of the reverse martingale bracket pay convergence
against that bracket. The finite-variation terms pass by domination.

Thus both martingale terms have zero expectation after bounded
localization and its fixed-h moment-controlled removal. There is no
additional quadratic cross term: it is already accounted for by the
RIGHT value of f in the second summand of FPE1. Inserting a separate
cross term, or replacing that right value by a prephase value at a
physical jump, would double count or change this exact algebra.

## FPE3. The reverse remainder is a positive phase measure

RBE's reverse Ito formula for B has the continuous convex remainder
and its full jump remainders. Remove the genuine A-source events,
and push the remaining pathwise nonnegative remainder through the
physical RIGHT phase:

 R_h^Phi(E)=E integral 1_E(t,X_t,V_t) dR_Phi,non(t). (FPE2)

It is a finite nonnegative phase measure on a fixed-h compact time
strip. At its continuous part any countable set of physical jumps
has zero mass; at its atoms FPE1 fixes the postphase convention.
The measure may include reverse information jumps that are not
physical velocity jumps. No unsupported restriction of that measure
to physical jump times is made.

At an actual source let a=a_h(t,Z_pre), g=g_h^src(t,Z_post), and
c=1/h. Its entire reverse jump remainder is D_Phi(a||g), including
the simultaneous reverse martingale jump. Define the finite signed
source phase measure

 S_h^Phi=E sum_source
       [Phi(a+c)-Phi(a)-D_Phi(a+c||g)]delta_(t,Z_post). (FPE3)

The equality with c Phi'(g)-D_Phi(a||g) is RBE6. All entries refer
to the actual source; a and g are its separately proved incoming
and receiving temporal traces.

## FPE4. The full phase equation and its tests

Let

             E_h^Phi(dt,dz)=Phi(a_h(t,z))dt mu_t(dz).

Applying FPE1 and the two martingale decompositions gives, with BOTH
endpoint faces retained,

 E[B_b f(b,Z_b)]-E[B_a f(a,Z_a)]
  =integral_(a,b) Phi(a_h)(partial_t f+v partial_x f+L_k f) dmu dt
    -c integral_(a,b) a_h Phi'(a_h)f dmu dt
    +integral_(a,b) f dS_h^Phi-integral_(a,b) f dR_h^Phi. (FPE4)

Consequently the full distributional forward equation is

 (partial_t+v partial_x)E_h^Phi
       =L_k^* E_h^Phi-c a_h Phi'(a_h)mu dt
                            +S_h^Phi-R_h^Phi.        (FPE5)

The operator is the ORIGINAL deterministic feedback row. This is
not a backward generator identification. The term L_k^* E_h^Phi
is retained as the nonlocal velocity distribution it actually is;
it has not been called a finite phase measure.

For Phi=psi, the remainder source

             Q_h^psi=-c a_h psi'(a_h)mu dt
                                  +S_h^psi-R_h^psi

is a finite signed phase measure. It has the useful decomposition

 Q_h^psi = E sum_source [psi(a+c)-psi(a)]delta_post
             -c a_h log(1+a_h)mu dt
             -E sum_source D_psi(a+c||g)delta_post
             -R_h^psi.                             (FPE6)

The first term is nonnegative and all remaining terms are
nonpositive. Their magnitudes are finite for each fixed h; no
uniform-in-h estimate is inferred. Projecting FPE5 to the base
recovers LRE exactly. Taking Phi(r)=r recovers ASP's ordinary recent
phase equation, which is a useful independent sign check.

## FPE5. A finite physical threshold current in the full stable range

This corollary uses Phi=psi>=0. Under the whole graph,
E_h^psi=psi(a_h)dt M_t(dx)delta_(u(t,x))(dv). Use the negative hinge
eta_c(v)=(c-v)_+.

The hinge passage has its own moment payment. On each fixed-h reverse
window, the terminal variable of M has every finite moment. The
martingale maximal/bracket inequality therefore gives every finite
fixed moment of [M]. Bounded Phi'' bounds the full convex remainder
by a constant times [Y]; RBE's bound on [Y] then gives its finite
second moment, and higher fixed moments if needed. Holder with H6
in particular pays E[(sup|V|) R_total]. The actual source and death
terms have the same first-velocity-moment payment by the Poisson tag
and count moments together with H6. Thus the linear growth of the
hinge does not rely on finite TOTAL mass of Q alone.

Alternatively, for a compact smooth threshold test zeta(c), one can
use the bounded primitive f(v)=integral_(c>v) zeta(c)dc directly in
FPE5, with ordinary velocity cutoffs. Its kinetic growth is paid by
the entropy times velocity moment, and its velocity derivatives are
compactly supported. This proves the threshold distributional formula
without first inserting an unbounded hinge test. Define

       W_h(t,x,c)=psi(a_h(t,x)) L_k eta_c(u(t,x)).

Convexity and increment evenness give W_h>=0 for almost every c.
The exact integrated hinge identity yields

 integral_R L_k eta_c(v)dc=(1/2)integral w^2 k(t,x,v,w)dw.

Thus W_h dt M dc is a locally finite positive measure, even when
L_k eta_c(v) is infinite at the single threshold c=v. No pointwise
finite hinge-generator value at that threshold is required.

Define the measure-valued vector current on physical (t,x,c) space

 T_h^psi = (psi(a_h)1_(u<c),
                u psi(a_h)1_(u<c), -W_h) dt M_t(dx)dc. (FPE7)

Its mass is locally finite: the first two components use the actual
fixed-h entropy/velocity moments; the third uses the integrated
quadratic jump bound. Differentiating the hinge-tested form of FPE5
in c, or directly testing with smooth threshold primitives, gives

        div_(t,x,c) T_h^psi = Q_h^psi(v<c) dc.       (FPE8)

The right side denotes the cumulative velocity measure of the finite
phase measure Q_h^psi; it is locally finite on each compact threshold
interval. Therefore T_h^psi is a locally finite NORMAL physical
current after ordinary compact cutoff, for every 0<sigma<2 in the
inherited bounded-jump scope. No unweighted crossing count or
finite first jump-variation assumption was used.

For a buffered time origin with t<=0, the physical Galilean map

                   (t,x,c)->(t,x-c t,c)

puts its components, before the smooth change of variables, in
the cone

 (psi(a_h)1_(u<c),
        (u-c)psi(a_h)1_(u<c)+t W_h, -W_h),

whose signs are nonnegative, nonpositive, nonpositive. Its signed
boundary remains the ACTUAL cumulative phase source Q_h^psi from
FPE6; it is not replaced by a positive artificial source.

## FPE6. What is still missing for the Minty/TEC argument

FPE7 is a normal current in PHYSICAL coordinates. It does not yet
give a normal lift through the inverse of the physical Minty map.
That inverse direction is not known Lipschitz, and its collapsed
pressure fibers may carry additional current invisible to the
physical projection. The old TTC tag-pressure mismatch and the
unpaid receiving derivative are not removed just by having this
physical boundary measure.

For the linear tag Phi(r)=r an analogous physical threshold current
already follows from the actual tagged phase equation. The new
content here is the rigorous nonlinear POSTERIOR-ENTROPY phase
balance and its specified signed boundary. It is not a claim that
the general physical-current construction was previously unavailable.

To use TEC's compact-entropy chain rule, one must still produce a
paid normal current in its chart, or identify an actual source
cohort as a positive subcurrent with the necessary normal boundary.
An arbitrary restriction of FPE7 by the Borel velocity graph or a
recent-source history is not automatically normal. The favorable
cone and finite physical boundary alone do not supply that restriction.

Dependencies: EOS/ASP, RTP/RCT/SRG, RBE and LRE, the original bounded
forward martingale test estimates, and the exact integrated hinge
identity already used in MEC/TNC. All constructions stay on one
actual selected law with its original row and source chronology.

The core version 828671393631bddb7279fb77b52072ec06790f63 passed
the independent direct audit 367d740c7a5bf673a4f2e78a368757442da57729.
The explicit hinge moment and bounded-primitive payment above is a
clarification added after that audit and /root's reconstruction.
