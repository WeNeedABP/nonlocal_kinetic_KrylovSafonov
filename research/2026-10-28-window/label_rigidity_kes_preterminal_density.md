# The explicit KES lift has densities before its singular endpoint

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: exact additional property of the explicit construction; audit requested.
Input read in full: `entropy_approximation_kinetic_endpoint_segregation.md`,
especially its KES3--5 construction. This note is conditional on that
antecedent's actual nonkinetic laws; it does not re-audit their existence.
For the strict positivity statement below, TFS1--3 in
`tagged_full_support_dense_covariance_degeneracy.md` were read in full;
their separate audit is `tagged_full_support_dense_covariance_audit.md`.

## KPD1. Statement

The two particular kinetic laws constructed in KES3--5 with common smooth
compactly supported product initial law h(x)g(v) have spatial densities at
EVERY deterministic time 0<=t<T. For every epsilon>0 their densities are
uniformly bounded on 0<=t<=T-epsilon. In particular both full projected
spacetime occupations on [0,T] x R are absolutely continuous with respect
to dt dx, although both endpoint laws at T are singular.

Moreover, the densities are jointly continuous on [0,T) x R, smooth in
x, and STRICTLY POSITIVE for every 0<t<T and every x. Thus the two
spatial laws before T are each equivalent to Lebesgue measure. Each
density has a positive lower bound on every compact subset of (0,T) x R.

This is a property of the specified lift and its independent initial
velocity sampling. It is not an assertion about arbitrary solutions of
the same Borel martingale problem, and it does not prove that arbitrary
kinetic stable laws have absolutely continuous spacetime occupation.

## KPD2. Exact conditional sampling and density formula

Write P for the scaled spatial period P_b in KES4--5, r for the unshifted
initial representative uniform on [0,P), and Y for the entire corresponding
unshifted nonkinetic path. For each tag, first sample (r,Y). Then sample
v with density g independently of this pair, and choose the integer N
with conditional probabilities

    P(N=n | r,Y,v)=P h(r+nP-Tv).

The right side is independent of the future Y path. It sums to one by
the exact periodic partition identity for h. This order is a literal
realization of the KES5 construction, not a new conditioning on future
accepted jumps.

For t<T put c=T-t, use the deterministic stable clock tau from KES3,
and define the measurable path functional

    A_t=Y_(tau(t))-c integral_0^t (T-u)^(-1) dY_(tau(u)).

The stochastic integral depends only on Y. On every interval ending
strictly before T it is also expressible by deterministic integration
by parts, so its path measurability causes no issue. The KES kinetic
position after the initial periodic translation is EXACTLY

    X_t=A_t+NP-cv.                                      (KPD2.1)

Indeed, translating Y by NP leaves its increment integral unchanged.
Consequently, for every nonnegative Borel test phi,

    E_i phi(X_t)
      =E_i sum_(n in Z) integral_R
           P h(r+nP-Tv) g(v) phi(A_t+nP-cv) dv.

Tonelli applies without integrability assumptions on Y or its large
jumps. Since c>0, the change of variables x=A_t+nP-cv gives the density

    p_i(t,x)=E_i sum_(n in Z) (P/c)
                   g(v_n(t,x)) h(r+nP-Tv_n(t,x)),
    v_n(t,x)=(A_t+nP-x)/c.                              (KPD2.2)

This formula concerns the actual tagged kinetic law, not an independent
convolution approximation. At t=0 it reduces to the prescribed density h.

## KPD3. Uniform bounds away from the endpoint

Choose bounded intervals containing the supports of h and g, of lengths
D_h and D_g. Whenever a summand in (KPD2.2) is nonzero,

    r+nP belongs to supp(h)+T supp(g).

That set lies in one interval of length D_h+T D_g. For any r there are
therefore at most

    N_0=2+ceil((D_h+T D_g)/P)

possible integers n, uniformly in t,x and the Y path. Hence

    0<=p_i(t,x)<= P N_0 ||h||_infinity ||g||_infinity/(T-t).   (KPD3.1)

The random path A_t is jointly measurable (indeed continuous on [0,T)
by cancellation of its jumps). Formula (KPD2.2) thus supplies a jointly
measurable density. For every epsilon>0, (KPD3.1) gives a finite uniform
bound on [0,T-epsilon] x R. Countably many such strips cover [0,T), and
the remaining endpoint has dt measure zero. Both projected spacetime
occupations are therefore absolutely continuous. Their density has
total integral T; no integrability of the coarse upper bound 1/(T-t)
at the endpoint is needed.

The possible n also lie in one fixed finite set because r lies in [0,P)
and the support intervals of h,g are fixed. Each summand in (KPD2.2) is
therefore smooth in x. Differentiation any finite number of times produces
bounded derivatives of h,g, factors T, and powers of 1/c. On each
preterminal compact time interval these have a deterministic integrable
bound, independently of the Y path. Since A_t is pathwise continuous,
bounded convergence gives joint continuity in (t,x) of p_i and every
one of its x derivatives. In particular p_i(t,.) is smooth.

## KPD4. Strict positivity from actual-law full support

The pair

    V_t^0=integral_0^t (T-u)^(-1) dY_(tau(u)),
    A_t=Y_(tau(t))-(T-t)V_t^0

is precisely the KES3 kinetic lift with initial position r and initial
velocity zero, before any integer translation. It is an actual
conservative stable-comparable kinetic law on [0,T], with the same
ellipticity constants. Thus the audited TFS1.2 applies to this pair,
including every positive-probability event in its initial sigma algebra.

Choose one v_0 where g(v_0)>0 and one r_0 strictly between 0 and P.
The partition identity for h supplies an integer n_0 such that
h(r_0+n_0 P-Tv_0)>0. Continuity gives open intervals R contained in
(0,P) and I about v_0, and a number eta>0, such that

    g(v) h(r+n_0 P-Tv)>=eta,        r in R, v in I.

The initial event {r in R} has probability |R|/P under both laws.
Fix any 0<t<T and any real x. Write the target interval as

    O_(t,x)=x-n_0 P+(T-t) I.

It is a nonempty open spatial interval. TFS1.2, applied with any nonempty
open velocity ball, gives

    P_i(r in R, A_t in O_(t,x))>0.

On this event the n_0 term in the density formula has v_n in I and
its product is at least eta. Consequently

    p_i(t,x) >= (P eta/(T-t))
                   P_i(r in R, A_t in O_(t,x)) >0.           (KPD4.1)

This uses a tagged support statement for an ACTUAL kinetic lift; it
does not infer a density from full support. The density was proved first
by exact independent initial-velocity integration. Its joint continuity
and pointwise positivity imply a positive lower bound on each compact
subset of (0,T) x R. Alternatively TFS1.3 gives a direct compact lower
bound once the fixed intervals and time margins have been chosen.

## KPD5. Consequence for the open label question

The singular endpoint in KES is created when the coefficient of the
independently sampled initial velocity in (KPD2.1) vanishes at t=T.
Before that time, the retained velocity randomization supplies a genuine
spatial density even though the focal nonkinetic coordinate can occupy a
singular carrier. Thus KES does not furnish a singular spacetime-occupation
example; the explicit construction has the opposite property.

Both explicit densities have a common positive component at every
preterminal time, and their spacetime occupations overlap on every compact
interior spacetime box. Thus this particular KES lift cannot support an
immutable spatial label on any positive-length preterminal interval.
General time-dependent immutable-label exclusion remains open. The general law
need not retain an independently sampled velocity under conditioning on
its future focal path, so this formula cannot be imported into that law
without an additional justified factorization.
