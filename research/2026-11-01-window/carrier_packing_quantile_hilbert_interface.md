# Actual quantile velocity: continuity and the exact Hilbert-force gap

Date: 2026-11-02. Author: `/root/carrier_packing`.
Status: complete auxiliary regularity statements, followed by an unpaid
force-identification gate. The unrestricted target remains unresolved.

## QHI1. Scope and actual quantile variables

Use the bounded-jump finite-moment actual law of MAP1. On a finite time
strip assume that V is L2-continuous at deterministic times, X'=V, and
sup_t E|V_t|^2<infinity. The intended even bounded-jump rows have these
properties: the predictable quadratic variation has a bounded density.
Assume every spatial law mu_t is non-atomic, as paid by PTC.

Let F_t be its continuous cumulative distribution and Q_t its generalized
inverse, and put

    R_t=F_t(X_t),
    u_t(m)=E[V_t | R_t=m].

Each R_t is uniform on (0,1). These are the actual ranks, not a coupling
chosen independently of the kinetic process. No whole-graph hypothesis
is imposed until QHI3.

On any strip with finite second position moment, Q is an H1 path with
values in L2(0,1), and

    partial_t Q_t=u_t                 for a.e. t.       (QHI1)

Indeed the actual coupling and Cauchy--Schwarz give

    ||Q_t-Q_s||_2^2=W2(mu_t,mu_s)^2
          <=E|X_t-X_s|^2
          <=|t-s| integral_s^t E|V_a|^2 da.

The usual absolute-continuity criterion follows directly by summing this
bound over disjoint time intervals. To identify the derivative, test the
continuity equation against a smooth compactly supported spatial phi:
the H1 chain rule gives integral phi'(Q_t) partial_t Q_t dm, while the
actual path formula gives E[phi'(X_t)V_t]=integral phi'(Q_t)u_t dm.
Since Q_t is injective apart from irrelevant endpoint conventions,
these tests identify the two L2 functions. Equivalently one can first
use bounded spatial intervals and then exhaust them. Bounded initial
phase and the bounded-jump law supply the stated second position moment.

## QHI2. Weak continuity holds at every deterministic time

As s tends to t, weak convergence of the non-atomic spatial laws gives
uniform convergence F_s to F_t. Continuity of X and uniform continuity
of F_t then imply

    R_s -> R_t in probability.                          (QHI2)

For bounded continuous phi on [0,1],

    <u_s,phi>=E[V_s phi(R_s)] -> E[V_t phi(R_t)].

Use L2 continuity of V and bounded convergence in probability for phi.
The uniform L2 bound for u then extends this convergence by density to
every phi in L2(0,1). Thus the canonical barycentric quantile velocity
u_t is weakly continuous in L2 at EVERY time in the strip.

This conclusion is stronger than merely selecting a weakly continuous
representative of an a.e.-defined velocity. It identifies that
representative with the actual conditional velocity at exceptional
times as well.

## QHI3. Strong continuity at each actual monokinetic time

Suppose that at one deterministic time t,

    V_t=u_t(R_t) almost surely.                          (QHI3)

No graph assumption is required at neighboring times. Conditional
Jensen, with R_s uniform, gives

    ||u_s-u_t||_2^2
      <=E|V_s-u_t(R_s)|^2
      <=2 E|V_s-V_t|^2
            +2 E|u_t(R_t)-u_t(R_s)|^2.                  (QHI4)

The last expectation tends to zero. To see this for the possibly
unbounded Borel function u_t, approximate it in L2(0,1) by a bounded
continuous function. Both ranks have the SAME uniform marginal, so
the two approximation errors have their ordinary L2 sizes; QHI2 handles
the continuous approximation. Hence u_s tends strongly to u_t.

Under a whole occupation graph, QHI3 holds for a.e. t. Consequently u
is strongly continuous at every such time. Also

    ||u_t||_2^2=E|V_t|^2                 for a.e. t.      (QHI5)

The right side is an absolutely continuous function in the intended
bounded-jump martingale law, with derivative E integral |w|^2 K_t(w)dw.
Its derivative is strictly positive under the retained lower floor.

Neither QHI4 nor QHI5 proves that u has bounded variation in L2, or that
its distributional time derivative is an L2-valued measure. A strongly
continuous L2 velocity can still have a derivative only in a negative
spatial Sobolev space. The source problem is precisely sensitive to
that distinction. At exceptional non-graph times the canonical
barycenter may also have a smaller norm; weak continuity alone does
not remove such exceptional losses.

## QHI4. The actual L2 normal cone has no force at a non-atomic quantile

Let C be the closed convex cone of nondecreasing functions in L2(0,1).
For Q in C, define its outward normal cone by

    N_C(Q)={n in L2: <n,Z-Q><=0 for every Z in C}.

If Q is strictly increasing, then

    N_C(Q)={0}.                                         (QHI6)

Here strict increase is equivalent to having no flat interval; it is
available whenever mu is non-atomic. Spatial gaps can create jumps of
Q, but do not create flat intervals of Q.

For completeness, take n in the normal cone. Translation of Q by any
constant gives integral n=0. Taking Z=0 and Z=2Q gives <n,Q>=0. Let
p(m)=integral_0^m n(r)dr. Step-function tests Z=1_(a,1) show p(a)>=0.
Thus p is a nonnegative continuous H1 function with p(0)=p(1)=0.
Integration by parts, first against clipped Q and then by monotone
convergence of its Stieltjes derivative, gives

    integral p dQ=-<n,Q>=0.

Since strict increase makes dQ charge every open mass interval,
continuity and nonnegativity force p=0 everywhere. Hence n=0.

In particular, saying that a rough pressure is supported where the
ORDINARY derivative Q_m vanishes is not enough to call its derivative
an L2 normal force. The correct normal-cone complementarity is with
the full Stieltjes measure dQ and a continuous H1 primitive p. A
singular strictly increasing quantile may satisfy Q_m=0 at almost every
mass point, while its L2 normal cone is still trivial.

## QHI5. Exact placement relative to the MAP pressure

MAP gives the cumulative momentum A=H_t with A_m=u, and a positive
measure Pi=-A_t. Thus

    partial_t u=-partial_m Pi                             (QHI7)

in distributions. This provides an acceleration in a negative spatial
Sobolev sense. It does NOT supply an L2-valued normal force. Neither
the positivity of Pi, its time-Frostman bounds inherited from the pair
trace, nor Holder regularity of Q supplies the missing H1 regularity
of the force primitive.

A valid sufficient closure would be an L2-valued finite-variation
acceleration du whose density with respect to its variation measure
belongs to -N_C(Q_t). Then QHI6 would give du=0, so u would be constant
and QHI5 would contradict the strictly positive actual quadratic-energy
source under whole monokineticity. This is only a conditional statement:
neither that force regularity nor the normal-cone identification has
been proved for the arbitrary measurable stable row.

This formulation avoids applying a Hilbert-space work chain rule to a
force that is only a mass derivative of a measure. It also identifies
why ordinary critical-set support and absence of time atoms are not the
needed regularity: they do not upgrade QHI7 into the L2 normal cone.
