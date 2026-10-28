# Independent audit of the nonlinear singular variance-flux probe

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `weighted_variance_singular_flux_probe.md` (VSF1--VSF5),
Git blob `bff03d0a61fee5a60651651dcf960dbbc6482cf9`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct reconstruction from the finite
Poisson reset process, including every reset-count population, its moment
asymptotics, nonlinear quotient flux and singular source. No formal verifier
or outside independent peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: an exact finite-reset kinetic model with
NO original stable lower-bound component. It demonstrates a nonzero
normal-trace term missed by restricting a nonlinear variance balance to
the projected singular carrier. It is not an admissible counterexample
to the stable target, LSP, or any rigidity theorem using that lower bound.

VERDICT: NO_GAP_FOUND in this scope.

ISSUES: none requiring repair. The phrase "delta normal-trace term" is
understood through the local distributional splitting in Section 4 below;
no unproved global bounded-variation assertion for the whole flux is needed.

MOST_FRAGILE_STEP_RECONSTRUCTED: all populations with at least two resets
have continuous moment densities at the carrier, despite clocks whose
first reset approaches the observation time. Their integrated Gaussian
density bound is summable; consequently they do not change the one-reset
odd-moment jump producing the exact nonlinear variance-flux trace.

SOURCE_AND_HYPOTHESIS_CHECKS: read the complete primary repository RSF note,
`reset_source_singular_flux_obstruction_20261027a.md`, blob
`62e701983a58718ca3a50f68ba0b96979c54b995`, fetched through the repository
connector and materialized with that exact blob. Inspected the relevant
definitions in WVP source `27e52adeddb792386f171ec2e2f4fda440e605af`; its
full production proof was independently audited in the separate WVP audit.
The present calculation uses only its compact even velocity weight and
variance/flux definitions, not its stable production inequality.

## 1. The singular component is exactly the no-reset sublaw

At fixed t>0 the no-reset state is (0,0), with mass exp(-qt). Conditional
on any fixed positive reset count and strictly ordered reset times, X_t
is a nontrivial Gaussian linear combination: the last receiving velocity
has positive flight length before t. Thus its spatial law has a density.
Countable mixing over positive reset counts preserves spatial absolute
continuity. Integrating t shows that the spacetime singular occupation is
exactly `exp(-qt)dt delta_0(dx)`.

At this atom the conditional velocity is zero. Hence the weighted centered
second moment and weighted variance flux vanish on the atom; U and F have
no singular measure parts there. A reset sends this path into the spatially
absolutely continuous population. The singular carrier is not an invariant
subprocess, and its moment equations cannot be obtained by simply discarding
the other population.

## 2. Higher reset populations really have continuous moments at zero

Condition on m>=2 ordered reset times. Write h=t-s_1 and flight lengths
a_1,...,a_m>0 with sum h. With independent centered Gaussians of fixed
variance nu>0,

    X_t=sum a_j G_j,       V_t=G_m,
    Var(X_t)=nu sum a_j^2>=nu h^2/m.

For a bounded velocity test f, the absolute weighted spatial density is
at most `||f||_infinity C sqrt(m)/h`. Also (X_t,V_t) is a nondegenerate
Gaussian pair: its covariance determinant is

    nu^2 sum_(j<m) a_j^2>0.

Consequently its f-weighted spatial density is continuous in x. This last
fact follows directly by integrating the joint Gaussian density against
bounded f; on compact x intervals its conditional Gaussian integrals have
an integrable dominating envelope.

For fixed s_1 the remaining clock simplex has volume
`h^(m-1)/(m-1)!`. Integrating the bound in s_1 gives, before the factor
exp(-qt) q^m,

    C ||f||_infinity sqrt(m) t^(m-1)
                              /[(m-1)!(m-1)].

This is finite for every m>=2 and summable over m, uniformly for t in a
compact positive-time interval. Dominated convergence first in the clocks
and then in m proves continuity of the full at-least-two-reset density at
x=0. Normalizing the clocks by t gives the corresponding joint continuity
and uniform bounds on compact positive-time intervals if required.

The tests `f(v)=w(v)v^j`, j=0,1,2,3, are bounded because w is compactly
supported. Simultaneous sign reversal of every receiving Gaussian changes
(X,V) into (-X,-V), and w is even. The higher-reset odd moment densities
are therefore odd continuous functions of x and vanish at zero. Their
second moment has a finite nonnegative value h_2(t).

## 3. One reset fixes the asymptotics of all four moments

For exactly one reset, integrate its time s in
`X_t=(t-s)v`. The Jacobian |v| gives precisely

    m_j^(1)(t,x)=q exp(-qt)
      integral_(sign(v)=sign(x), |v|>|x|/t)
                              w(v)v^j gamma(v)/|v| dv.

For j=0, the one-sided integral diverges logarithmically with coefficient
`c_0(t)=q exp(-qt)w(0)gamma(0)>0`. Subtracting the value at zero leaves an
integrable quotient, and log t enters the bounded remainder. For j>=1,
the quotient is integrable at zero, so its one-sided limits are A_j with
the parity stated in VSF. Adding Section 2's continuous terms yields

    m_0=c_0 log(1/|x|)+O_t(1),
    m_1=sign(x)a_1+o_t(1),
    m_2=B_2+o_t(1),             B_2=a_2+h_2>0,
    m_3=sign(x)a_3+o_t(1).

The positivity B_2>0 already follows from a_2>0. Thus

    b=m_1/m_0 ->0,
    C_v=m_2/m_0-b^2 ~ B_2/[c_0 log(1/|x|)],
    U=m_2-m_1^2/m_0 ->B_2.

In the flux

    F=m_3-2b m_2+b^2m_1,

both correction terms tend to zero, whereas m_3 has distinct one-sided
limits. Therefore

    F(t,0+)-F(t,0-)=2a_3(t)
      =q exp(-qt) integral_R w(v)v^2 gamma(v)dv>0.

The covariance collapse concerns the normalized conditional covariance;
it does not force the unnormalized variance density U or its flux trace
to vanish.

## 4. Exact meaning of the singular normal trace

Locally in x, subtract `a_3(t) sign(x)` from F. The remainder has the same
zero one-sided limit at x=0. In distributions this splits the derivative as

    partial_x F=2a_3(t) delta_0
           +partial_x [F-a_3(t) sign(x)].

A spatial cutoff equal to one near zero can be included to make the split
compactly supported; its derivative is away from the carrier. The remainder
has zero normal trace across the carrier. In particular, testing its
derivative against cutoffs of shrinking intervals around zero gives zero
in the limit, by continuity there and the bounded L1 size of the cutoff
derivatives. The compact-positive-time uniformity from Section 2 justifies
the same statement after integrating against a smooth time test.

This identifies the displayed delta normal-trace contribution without
requiring an independent global BV theorem for F. It is a flux of the
absolutely continuous variance population; F itself remains an absolutely
continuous measure and acquires no mass at x=0.

## 5. The singular variance source matches that trace exactly

For any weighted moment test f_j(v)=w(v)v^j, the reset generator is

    q [integral f_j(u)gamma(u)du-f_j(v)].

On the no-reset singular mass its source is therefore

    q exp(-qt)[integral w(v)v^j gamma(v)dv-w(0)0^j]delta_0.

All other populations have absolutely continuous spatial source measures,
since resetting does not change x. On the singular component b=0. Thus
the singular part of `s_2-2b s_1+b^2 s_0` is exactly

    q exp(-qt)[integral w(v)v^2 gamma(v)dv]delta_0,

the same positive coefficient as the flux jump in Section 3. The products
on the atom are unambiguous because its posterior b is zero; its limit
from either spatial side is also zero. No receiving variance source has
been discarded.

Finally,

    m_0 m_2-m_1^2 ~ c_0 B_2 log(1/|x|),

which is locally integrable. Thus the singular graph, covariance collapse
near it, positive receiving source and locally integrable determinant
density coexist in this exact model. None alone forbids the normal trace.

## 6. What remains available for the stable problem

VSF rigorously blocks the shortcut that first restricts a moment/variance
balance to the singular projected carrier and then treats its positive
source as a contradiction. An absolutely continuous complementary flux
can have the required singular divergence.

The example has no infinite-activity stable lower component and no immutable
nontrivial spatial label. A proof that the original stable dynamics control
this normal trace, or forbid its occurrence on the solution-selected
carrier, remains possible and is not answered by the example. No claim of
an admissible target counterexample or complete target resolution follows.
