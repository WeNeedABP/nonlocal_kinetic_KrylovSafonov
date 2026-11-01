# A proper carrier with regulated spatial sections is impossible

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: complete candidate; independent audit requested.
This is a proper-carrier extension of SCG, not the arbitrary Borel
carrier conclusion needed by the main research problem.

## RPC1. Statement and inputs

Work in one spatial and one velocity dimension. Let X be continuous,
V cadlag, and suppose the velocity jumps have a predictable density
K(t,X_t,V_(t-),w) dw dt with a strictly positive stable lower bound
and finite stable upper bound on each fixed nonzero annulus. Assume
also

    Law(X_t) has no atoms for Lebesgue-a.e. t>0.       (RPC1)

The actual kinetic stable class in this repository satisfies RPC1 by
the inherited terminal projection power estimate; no density of X_t
is being assumed. The conditional-clock extension is recorded in
`lower_activity_clock_conditional_power_concentration.md`, and the
unconditioned result in the inherited SPC/PTC source files.

Let E be a deterministic Borel subset of time-position space and b
a finite Borel function there. Suppose

    1_E(t,X_t) [V_t-b(t,X_t)]=0
                                      for dt dP-almost every point, (RPC2)

and, for Lebesgue-a.e. t, both functions

    x -> 1_E(t,x),       x -> b(t,x)

have finite left and right limits at every x locally in the spatial
domain. Their values at individual discontinuities need not equal
either limit, and their dependence on time is otherwise arbitrary
Borel. Then

    E integral 1_E(t,X_t) dt = 0.                    (RPC3)

In particular, the graph identity is only required on a proper
carrier, not at all occupied times. The extra restriction here is
spatial regularity of that carrier's indicator as well as of b.

## RPC2. Compact spatial graph fields

Localize to a compact spatial interval J, with sources in its interior,
and a compact time interval away from zero. Let theta(v)=2 arctan(v)/pi.
For each t consider the two compact graph closures

    A_t=closure{(x,1_E(t,x)):x in J},
    B_t=closure{(x,theta(b(t,x))):x in J}.

They take values in compact hyperspaces equipped with Hausdorff
distance. As in SCG, an open-hit preimage is the projection of a
Borel set, hence universally measurable. Each field therefore has a
Borel version outside one deterministic null set of times. The
Borel versions are approximately Hausdorff continuous for almost
every time. Fix their exceptional time set once and enlarge it to
include the times when the stipulated spatial regulation fails.
All actual jumps avoid that deterministic time set by compensation.

No pointwise representative of E or b has been replaced at an
uncontrolled set: at every retained time the compact graphs above
are the graph closures of the given representatives themselves.

## RPC3. The carrier boundary has zero occupation

For every retained time t, define

    D_t={x in interior J:(x,0) in A_t and (x,1) in A_t}.

For a regulated {0,1}-valued function this is precisely its spatial
discontinuity set, hence countable. For completeness, a regulated
function on a compact interval has a step-function approximation
within 1/4, obtained from its one-sided limits and a finite subcover;
the {0,1}-valued function must be constant on each open step interval.
Thus in this particular indicator case D_t is even finite on compact
subintervals, and countability is more than enough.

The set {(t,x):x in D_t} is Borel for the chosen hyperspace versions:
membership is the simultaneous vanishing of the two distance
functions to A_t. By RPC1 and Fubini,

    E integral 1_(D_t)(X_t) dt=0.                    (RPC4)

Compensation on countably many finite annuli implies that no actual
jump with source in the localized carrier occurs at such a boundary,
outside one probability-zero event.

## RPC4. Every retained source jump has immediate carrier return

Fix an actual jump time tau with source x=X_tau in E_tau, outside
D_tau and the exceptional times. Since the fiber of A_tau at x is
the singleton {1}, compactness gives delta>0 such that no point of
A_tau with spatial coordinate within 2 delta of x has label zero.

Approximate Hausdorff continuity at tau supplies a set of future times
u having right density one at tau for which A_u is arbitrarily close
to A_tau. Continuity of X then implies

    1_E(u,X_u)=1

on such a density-one set near tau: otherwise (X_u,0) in A_u would
stay a fixed positive distance from A_tau. Consequently the actual
carrier return has right density one at this specific source jump.
This is a pathwise conclusion from the compact graph fields; it is
not obtained by compensating a nonpredictable future-density event.

Intersect the good times with the density-one times where B_u is
Hausdorff-close to B_tau, and with the full-measure set on which RPC2
holds along the path. Choose u_n down to tau in that intersection.
Then

    (X_(u_n),theta(V_(u_n))) belongs to B_(u_n),

and continuity of X, right continuity of V, and Hausdorff convergence
give

    (x,theta(V_tau)) belongs to B_tau.               (RPC5)

The fiber of B_tau at x is contained in the three-point set formed
by the actual value and the two one-sided limits of theta(b(tau,.));
all are finite-velocity values under the hypothesis.

## RPC5. Compensation gives the contradiction

The set-valued fiber in RPC5 is Borel through its distance-to-B_t
description. For each source (t,x,v), the set of marks w such that
(x,theta(v+w)) lies in B_t is finite and thus has Lebesgue measure
zero. Therefore the expected number of source jumps in the localized
carrier whose postvelocity satisfies RPC5 is zero on every fixed
nonzero annulus.

RPC4 says every source jump, except the null time and boundary cases
already removed, must satisfy exactly that condition. Hence the
expected number of all such source jumps is zero. The stable lower
bound on the chosen annulus makes this count at least a positive
constant times the localized carrier occupation. Its occupation is
therefore zero. Exhausting time and space by countably many compact
localizations proves RPC3.

## RPC6. Scope and representative issues

This covers arbitrary Borel temporal motion of locally finite unions
of spatial intervals or points as carriers, provided b has regulated
spatial sections at almost every time. There is no temporal modulus,
BV bound, or continuous separable factorization assumption.

For an arbitrary Borel carrier, A_t can have both labels above every
x even while 1_E(t,x)=1. Then RPC3--4 fail: absence of atoms in X_t
does not remove an uncountable dense spatial boundary, and its graph
closure does not force future carrier return. Likewise a general b
can have a whole interval of spatial cluster values. Those are the
exact additional cases left open, and no conclusion for them is
asserted here.

