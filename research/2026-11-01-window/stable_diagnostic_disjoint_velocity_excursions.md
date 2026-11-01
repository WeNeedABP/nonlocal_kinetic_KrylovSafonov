# Disjoint stable excursions exclude velocity occupation atoms

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: complete auxiliary candidate; independent audit requested.
This is a same-law occupation estimate for actual predictable rows.
No Markov selection, initial moment, endpoint density, or path translation
is assumed. It pays the zero-speed premise left open in SPC.

## DSE1. Statement and exact characteristic assumptions

Let V be an R^d-valued cadlag semimartingale on an open time interval I.
Its continuous martingale characteristic and canonical drift are zero,
and its jump compensator is K_t(w)dw dt, with predictable K satisfying

    K_t(w)=K_t(-w),
    K_t(w)<=Lambda |w|^(-d-sigma),  w!=0,
    K_t(w)>=lambda |w|^(-d-sigma),  0<|w|<R_*,

where 0<sigma<2 and lambda,Lambda,R_*>0. Canonical drift zero means
the drift for truncation w 1_(|w|<=1) is zero. These assumptions
include the target's actual symmetric pure-jump laws and their
usual uniformly upper-controlled lower-active truncations whenever
the displayed local floor is retained.

Fix compact I0=[a,b] inside I and a fixed future margin eta>0 with
[a,b+eta] inside I. There are r0,c,C>0 depending only on d,sigma,
lambda,Lambda,R_*,eta such that, for every fixed velocity center z
and 0<epsilon<r0/4,

    E integral_(I0)1_(|V_t-z|<=epsilon)dt
       <= C |[a,b+eta]| /
                 [1+floor(log_2(r0/(4epsilon)))].        (DSE1)

The length notation means b+eta-a. In particular,

    E integral_(I0)1_(V_t=z)dt=0                         (DSE2)

for every fixed z. Constants are independent of the initial law,
the actual history-dependent row, and any phase-state dependence.
The logarithmic modulus is a proved bound, not a claim of optimality.

## DSE2. Uniform post-stopping-time maximal estimate

For every bounded stopping time tau, and deterministic r in (0,1],
delta>0 with tau+delta inside I, the actual future increments satisfy

    P(sup_(0<=u<=delta)|V_(tau+u)-V_tau|>r/4 | F_tau)
        <= C_* delta r^(-sigma).                       (DSE3)

Here and below it suffices to apply the statement to stopping times
confined to I0. To prove it, split future jumps at radius r/8.
The conditional expected number of larger jumps is at most
C delta r^(-sigma). The compensated smaller-jump martingale M has

    E[|M_(tau+delta)-M_tau|^2 | F_tau]
        <= C delta r^(2-sigma).

Conditional Doob inequality pays its maximal displacement r/4 at
cost C delta r^(-sigma). On the event with no larger jump, the
actual increment equals this small-jump martingale. There is no
annular compensator drift: the row is even, and its integral of w
on r/8<|w|<=1 vanishes. The integral of large jumps is uncompensated;
only its count is estimated, so a first moment of large jumps is
not required. This proves DSE3 without a Markov property.

Choose c0>0 so that C_* c0<=1/2, and let

    delta_r=c0 r^sigma.

Reduce r0 if necessary so r0<=1, 2r0<R_* and delta_(r0)<=eta.
After any stopping time tau in I0, the event

    G_(tau,r)={sup_(0<=u<=delta_r)
                         |V_(tau+u)-V_tau|<=r/4}

therefore has conditional probability at least 1/2.

## DSE3. Selected jumps start successful intervals away from the source ball

Fix epsilon>0 and finitely many dyadic radii r_j=r0 2^(-j),
j=0,...,J-1, each at least 4epsilon. Their disjoint annuli are

    A_j={w:r_j<=|w|<2r_j}.

Use the predictable source indicator

    H_t=1_(t in I0)1_(|V_(t-)-z|<=epsilon).

A jump tau counted in H_t at annulus A_j has
|V_tau-z|>=r_j-epsilon>=3r_j/4. On G_(tau,r_j),

    |V_u-z|>=r_j/2>=2epsilon
           for tau<=u<=tau+delta_(r_j).               (DSE4)

Call its interval [tau,tau+delta_(r_j)) successful.

All these successful intervals, across ALL the chosen scales, are
pairwise disjoint up to endpoints. Indeed, if a second selected jump
time lay inside a previous successful interval, its prevelocity,
by the left limit in DSE4, would be at distance at least 2epsilon
from z. Its defining source condition requires distance at most
epsilon, a contradiction. A single actual jump belongs to at most
one of the disjoint annuli. The half-open endpoint convention
removes irrelevant endpoint overlaps.

Consequently the sum of their lengths is pathwise at most
b+eta-a. This is stronger than disjointness separately within each
scale, and is the reason summing scales yields a vanishing bound.

## DSE4. Conditional success is used after compensation, not inserted into it

For each fixed annulus, enumerate its actual jumps in I0 by stopping
times; its annular count has finite expectation by the upper bound.
The source condition and the annulus membership are known at that
jump time. Applying DSE3 conditionally on F_tau and then summing gives

    E[number of successful selected A_j jumps]
        >=(1/2) E[number of selected A_j jumps].

The future-dependent success indicator has NOT been treated as a
predictable compensator integrand. Only the selected source count
uses compensation. The lower floor gives

    E[number of selected A_j jumps]
      >=lambda c_(d,sigma) r_j^(-sigma)
                   E integral_(I0)1_(|V_(t-)-z|<=epsilon)dt,

where c_(d,sigma)=|S^(d-1)|(1-2^(-sigma))/sigma>0.
Multiplying by delta_(r_j)=c0 r_j^sigma and summing J scales yields

    b+eta-a
       >=(c0 lambda c_(d,sigma)/2) J
                   E integral_(I0)1_(|V_(t-)-z|<=epsilon)dt.

The countable jump set does not affect the time integral, so V_-
may be replaced by V. Taking
J=1+floor(log_2(r0/(4epsilon))) proves DSE1. Letting epsilon
decrease to zero proves DSE2 by monotone convergence.

Equivalently, for the exact point source epsilon=0 one may take
arbitrarily many scales directly and obtain DSE2 without a limit
of endpoint laws.

## DSE5. Projection, source-law scope, and the SPC corollary

For any fixed unit vector e, e.V has the same zero-drift pure-jump
structure. Its projected density is the integral of
K_t(u e+w_perp) over w_perp. The full upper bound gives
C Lambda |u|^(-1-sigma); integrating the lower bound only over
|w_perp|<=|u| gives c lambda |u|^(-1-sigma) when |u|<R_*/sqrt(2).
Evenness makes the projected canonical truncation correction zero.
Applying the scalar theorem therefore proves zero occupation of
every fixed velocity hyperplane {v:e.v=a}, with the same type of
uniform logarithmic slab estimate.

The estimate is applied under the SAME actual source/ordinary law
whose characteristics obey DSE1. It does not transfer through weak
convergence merely from atomlessness of approximations. Nor does
it require a phase-only Markov version of a limiting law.

SPC3 already proves that the occupation of its separately factored
partial carrier E is concentrated at V=0. Under the present actual
target-law assumptions, DSE2 at z=0 removes that remaining part.
Thus

    E integral_(I0)1_E(t,X_t)dt=0

for the exact carrier/graph class stated in SPC. This is a proper
class of carriers and does not exclude an arbitrary jointly Borel
spacetime singular carrier. Inherited velocity_slab.md supplies a
stronger power estimate under its own proved hypotheses; DSE gives
an independent elementary logarithmic route with explicit same-law
stopping-time bookkeeping and no endpoint moment.

