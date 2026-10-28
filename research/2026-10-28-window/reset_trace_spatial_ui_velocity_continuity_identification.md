# Spatial uniform integrability identifies velocity-continuous shell kernels

Date: 2026-10-28. Author: `/root/reset_trace`. Status: complete auxiliary
argument; fresh independent audit requested. This supplements LAR5 in
`counterexample_probe_lacunary_actual_response_recursion.md`, frozen blob
`99ad31d83f15277288aac5291f0271171cd9bf5d`. It does not modify that source
or assert the unrestricted target.

The additional continuity needed for its infinite-coefficient passage can
be confined to velocity. The coefficients may remain arbitrarily Borel
in time and position. The payment is the already proved strong L1
convergence of the spatial occupations, not a uniform phase entropy bound.

## SVI1. A mixed weak-convergence lemma

Let S=[0,T] times T^d with its finite Lebesgue/Haar measure ds. Let mu_n
be finite positive measures on S times R^d_v, with uniformly bounded
mass, converging weakly to mu. Suppose their S projections have densities
rho_n uniformly integrable with respect to ds, and their velocity tails
are uniformly tight. Then the projection of mu has a density rho, and
the family consisting of rho and all rho_n is uniformly integrable.

For every bounded Borel G(s,v) that is continuous in v for each s,

    int G dmu_n -> int G dmu.                           (SVI1.1)

The same conclusion holds when the continuity condition fails on a
ds-null set of s, since all the projected measures ignore that set.

Proof. Uniform integrability makes the projected measures weakly
relatively compact in L1(ds). Their weak measure limit is the projection
of mu, so that limit is a density in the same uniformly integrable weak
closure. Equivalently one can pass the common absolute-continuity modulus
to open-set approximations and then to all measurable sets.

Fix a velocity ball K and M=||G||_infinity. The map

    s -> G(s,.) restricted to K

is a bounded strongly measurable map into the separable Banach space
C(K). Indeed its evaluations on a countable dense subset of K are
measurable and determine the Borel structure and supremum norm of C(K).
It can therefore be approximated in L1(ds;C(K)) by finite-valued simple
functions. Approximate their measurable scalar indicators in L1(ds) by
continuous functions on S. Extend each continuous value from K to all
velocity space by composing it with the continuous radial projection
onto K. Finite sums give jointly continuous functions g(s,v).
Clipping the resulting real-valued g to [-M,M] preserves continuity and
cannot increase its pointwise error from G. Thus we may arrange

    |g|<=M,
    int_S sup_(v in K)|G(s,v)-g(s,v)| ds < eta.        (SVI1.2)

Write e(s) for the supremum in (SVI1.2), so 0<=e<=2M. Uniform
integrability gives, uniformly in n and also for the limit,

    int e rho_n ds
       <= L eta + 2M int_(rho_n>L) rho_n ds ->0

by first taking L large and then eta small. Outside K the error is at
most 2M times the uniformly small tail mass. For each fixed continuous
bounded g its integral passes by weak convergence. Removing the two
approximation errors proves (SVI1.1). Vector or complex functions follow
coordinatewise.

Only uniform integrability of the projected densities was used, not
their strong L1 convergence. The latter is a sufficient premise supplied
by LAR. The argument does not extend to arbitrary Borel velocity
dependence merely from spatial uniform integrability.

## SVI2. The corresponding martingale-passage lemma

Suppose kinetic path laws P_n converge weakly on the continuous-position,
cadlag-velocity path space, have uniformly tight velocity suprema, and
have no deterministic-time jumps in the limit. Let their occupation
projections onto S have a uniformly integrable family of densities.
For a bounded G as in SVI1, its time-integral error from the approximant
g constructed there is uniformly small in expectation under P_n and P.
Multiplying the error by any bounded past cylinder factor changes the
bound only by that factor's supremum norm.

For bounded jointly continuous g, its time integral is continuous under
the relevant path convergence: along a convergent cadlag sequence the
velocities remain in a common compact ball and converge at almost every
time; dominated convergence applies. Bounded continuous cylinder factors
at deterministic continuity times also pass. Consequently the same
martingale-identity passage works for G after removing its uniform
approximation error. This proves the required assertion with past
conditioning, rather than only an unconditioned occupation identity.

## SVI3. Application to the LAR infinite shell sequence

Use precisely the finite laws, common initial law, shell schedule, and
summable spatial-change budgets from LAR1--4. In addition assume, for
every fixed j,

    v -> B_j(t,x,v,w) is continuous

for every (t,x,w) on its shell. The coefficient is still jointly Borel
and uniformly bounded, increment-even, and stable-comparable after
addition to a0. No continuity in t or x is assumed. No uniform modulus
in velocity, in j, or over w is required.

For a compact smooth phase test phi, define the fixed-shell generator

    A_j phi(t,x,v)
       = int_(E_j) B_j(t,x,v,w)
           [phi(x,v+w)+phi(x,v-w)-2phi(x,v)]/2 nu(dw).

This is bounded Borel in (t,x,v), and continuous in v for each (t,x).
Indeed E_j has finite Levy mass, the bracket is continuous in v, and
boundedness gives dominated convergence for the integral. Its global
bound also satisfies

    ||A_j phi||_infinity
       <= C B_* ||D_v^2 phi||_infinity m_j^(sigma-2).  (SVI3.1)

The transport plus constant additive stable part is jointly continuous
and bounded for these tests. Time-dependent compact smooth tests can
equally be used by adding their continuous time derivative.

Take any weak subsequential path limit P of the finite-head laws. LAR
gives rho_(N,x) -> rho_(infinity,x) in L1(S), hence uniform integrability
of their spatial occupation densities. Stable upper characteristics
give the uniform tail and deterministic-time continuity conditions in
SVI2. For each fixed finite head J, its generator tests are finite sums
of the functions covered by SVI2. Thus they pass in martingale identities
even though they are Borel in time and position.

The remaining tail is bounded uniformly over all states and all N>=J by

    C B_* ||D_v^2 phi||_infinity
                         sum_(j>J) m_j^(sigma-2) ->0.

This follows from m_(j+1)>2m_j and sigma<2. First pass N to infinity for
the fixed head, then let J increase. The limit solves the martingale
problem with the SPECIFIED infinite multiplier

    k_infinity=a0+sum_j B_j 1_(E_j).

As in LAR5, localized smooth coordinate/exponential tests identify the
jump characteristics; uniform stable upper bounds supply localization,
compact containment, and the vanishing small-jump second-moment tail.
The latter also excludes creation of a continuous velocity martingale.
No uniqueness of this infinite martingale problem is claimed.

The conclusion remains valid if the velocity continuity assumption holds
for ds times nu-almost every (t,x,w), with each exceptional section
removed before the above argument: Fubini and finite shell mass make
A_j phi continuous in v outside a ds-null set, simultaneously for a
countable separating collection of tests. Spatial absolute continuity
pays that exceptional set under every finite law and its limit.

## SVI4. Scope

The simplest consequence is already useful: B_j may be arbitrary Borel
functions of (t,x,w) independent of v. The sufficiently separated LAR
construction then has actual subsequential laws for the specified
infinite measurable kernel, with the spatial L1 limit and tagged overlap
proved there. General velocity-continuous coefficients have the same
conclusion by SVI3.

This uses spatial uniform integrability obtained from the particular
recursion. It is not available for a general stable-comparable law, and
does not identify arbitrary Borel velocity-dependent coefficients. It
also does not make the old-head response modulus uniform over previous
coefficient shapes or permit an uncontrolled geometric shell schedule.
The unrestricted exact research target remains unresolved.
