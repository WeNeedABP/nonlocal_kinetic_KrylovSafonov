# Audit of the positive compact-velocity source inequality

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in PCS's original-law bump/current statement.**

Frozen source read fully:
`coupling_positive_velocity_cone_source.md`,
`699bb4c800327d3802749ad75c76b93ff5de3e9c`.

For psi=(1-|v|^2)_+^m, m>=4, the centered negative part at
interior boundary distance delta is bounded by
C delta^(m-sigma). On |w|<delta/2 this follows from the
C delta^(m-2) Hessian bound and the stable second moment;
outside that ball the negative second difference is at
most 2psi(v)<=C delta^m, and the tail has mass Cdelta^-sigma.
A fixed set of marks landing in the inner core contributes
a uniformly positive amount by the lower stable bound.
Since m>sigma, it dominates the complete negative part
in a sufficiently thin boundary collar.

This argument is valid in every dimension and does not
assert tangential convexity of a radial bump. At and
outside the boundary, psi(v)=0 and evenness converts
the centered expression into the nonnegative incoming
integral. Core marks give a lower bound comparable to
(1+|v|)^(-d-sigma). Far outside the support the entire
integral has the same upper bound. Inside a bounded
region the global C2 estimate gives a uniform upper
bound; on the remaining interior core a fixed positive
multiple of psi pays any negative part. These steps
establish both sides of PCS2.1.

Changing variables v=c+r y gives the exact r^-sigma
factor and preserves the original row bounds/evenness.
Compact C2 tests are legitimate by smooth C2 approximation;
the operator errors converge uniformly. Their far tails
are also bounded by the same polynomial weight if a
strict-margin approximation is desired.

The actual weak moment identity has no velocity-moment
requirement, since v psi is compactly supported and
L_k psi is uniformly bounded with the full receiving tail
retained. Adding C0 r^-sigma p makes its source positive
and comparable to the strictly positive weighted
projection nu_(c,r). Since the weight is positive at
every finite velocity, that projection and the original
spatial occupation have exactly the same null sets.
No quantitative uniform reverse density is inferred.

Initially measurable tag weights retain the martingale
identity and compensator. Future-dependent weighting
does not have that property and is not asserted.
The current's divergence can still charge a set where
the current itself vanishes. Thus equivalent positive
sources for two different velocity cones do not alone
make their OCCUPATIONS equivalent or remove a singular
crossing defect. The source proof and its stated
remaining obligation are consistent with RCO's earlier
one-way emission result.
