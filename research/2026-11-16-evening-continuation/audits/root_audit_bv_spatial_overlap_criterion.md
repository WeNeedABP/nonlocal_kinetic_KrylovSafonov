# Independent review of BVO v2

CANDIDATE_VERSION: `challenge_one_dimensional_bv_spatial_overlap_criterion.md`,
Git blob `c2f63e22638f4746337e633e245c3c15ca99d6b8`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: `/root` independently reconstructed
the complete deterministic and mixed-time argument and its AJS interface.
The author was `/root/challenge_geometry`. This is a scoped written LLM
review, not formal verification or external expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: One-dimensional overlap conditional on
the stated ACTUAL spatial BV densities; quantitative dependence on that
BV bound; positive birth-age and Student endpoint-weight interface.
No actual density or BV premise is proved here for arbitrary target rows.
No identification of auxiliary live densities with actual terminal
populations, and no native fidelity/noise-rate transfer, is certified.

VERDICT: NO_GAP_FOUND at the stated conditional scope.

## Deterministic reconstruction

For an L1 BV density on (-R,R), a Lebesgue point of value no larger
than the average plus an arbitrarily small error and the total
variation bound give ess sup rho<=M/(2R)+L=B. The lower mass
condition implies B>=m/(2R), so a=m/(8R)<=B/4.

At every theta in [a,2a], at most m/2 of the density mass lies on
the low-level set. Thus its superlevel set has length at least
m/(2B). One-dimensional coarea supplies an almost-everywhere
finite-perimeter level in this band with perimeter <=L/a. A
finite-perimeter subset of an interval is, up to null sets, a finite
union of intervals; the number of its positive-length components
is at most 1+Per/2, since at most two endpoints lie on the ambient
boundary. The more generous N=2+L/a in the note is valid, also
when L=0. One component therefore has length at least
ell=m/(2BN). Its interior contains a radius ell/4 ball.

On that ball rho_0>=a a.e. and rho_1<=B a.e., so
min(rho_0,rho_1)>=(a/B)rho_1. The same original ball lower
bound for rho_1 pays the overlap. All constants use global
displayed bounds rather than a function-dependent density-point
radius. Endpoint conventions and modifications on null sets have
no effect.

## Time and quantitative power

If the integral of the SUM of the two variations is <=C_BV,
the choice L=1+2C_BV/|J| leaves at least |J|/2 times at which
both variations are <=L. The deterministic numerical lower bound
then integrates without choosing a measurable component in time.
The estimates B,N<=C(1+L) and a/B>=c/(1+L) give radius
r_*>=c(1+L)^(-2). Inserting kappa(r)>=c0 r^Q therefore
gives overlap >=c(1+C_BV)^(-(1+2Q)), with the fixed geometry,
mass and time-length dependence retained.

## Actual-law and ground interface

The AJS theorem applies conditionally to each compact original
birth phase at any age in the fixed positive strip. Integrating
that inequality over the specified positive birth measures gives
the lower ball bound for the weighted actual spatial marginals.
An endpoint lower weight <v>^(-m_g) changes its exponent to
Q=1+sigma+sigma m_g/(1+sigma). For the one-dimensional Student
order m_g=1+sigma this is 1+2sigma; consequently the BV cost
is 3+4sigma. The upper mass follows from bounded g and the stated
birth mass. There is no fixed-velocity confinement assertion.

Finally a theta^2+b(1-theta)^2 has minimum ab/(a+b), which is
at least min(a,b)/2. This proves the common decoder lower bound
with physical time retained. The subsequent native or reset
application still needs the exact laws, masses and fidelities
listed in the source.

ISSUES: The v1 assertion that BV was a weaker function-space
premise than C^alpha was corrected in v2. These classes are
incomparable for alpha<1. The audited note states an alternative
gate permitting jumps, and the correction does not alter its
proof. No other material gap found.

SOURCE_AND_HYPOTHESIS_CHECKS: AJS v1 blob
`c7761ef94efc1f0a1952a82d8d8e441931441966` was read and its
independent audit `b0a30a3c1d00b4090c2d5929433e40a31970e75e`
is available. The deterministic coarea step was reconstructed in
dimension one; it was not extended to higher-dimensional sets.
The latest auxiliary CBV bounds do not discharge BVO's actual-law
premise, as the candidate expressly acknowledges.
