# Independent audit: exact C1 piecewise-time source wrapper

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.

**Verdict: CHECKED / NO_GAP_FOUND in the stated exact one-profile certificate.**
No target countersequence, PDE semigroup theorem, or uniform asymptotic
estimate follows merely from the wrapper. No audited code was edited.

## Exact versions and inherited backend

The complete proof/interface note read was
`../notes/lag_piecewise_c1_time_profiles_and_exact_complete_source_certificates.md`,
blob `064358f24a4801d579e9579ce3df32b711bbc812`.
The complete wrapper read was
`../code/lag_cauchy_piecewise_time_support_certificate.py`, blob
`f73572c65751adf52bcf097202ca2db44beba5b1`.

It uses the unchanged local support engine
`../code/lag_cauchy_local_support_certificate.py`, blob
`38fe10c51cab7cbf7d18bd3e65a5aa83157622b6`, independently audited in
`alternate_audit_adaptive_full_cauchy_support_implementation.md`, blob
`d1649847394fc8a45fbf513b0f0e9f4d8e236e17`.
I reopened the full engine sections used by this subclass, including
time-derivative arrays, their coefficient norms, mixed derivatives,
physical v f_x differentiation, Taylor bounds, and leaf construction.
The prior FRC/IRC integer interval and full-tail symbol audits are
inherited unchanged; they are not rebranded as new results here.

## Exact matching and derivative scaling

`validate_time_pieces` rejects ambiguous top-level profiles, empty pieces,
nonpositive intervals, gaps/overlaps, incomplete [0,1] coverage, nonreal
Fourier controls, unequal endpoint values, and unequal first PHYSICAL
time derivatives. Comparisons use exact rational Fourier coefficients,
including missing coefficients as zeros. Degree-zero pieces correctly
have zero slopes. Supports and degrees can differ between pieces.

For interval [a,a+h], local s=(t-a)/h, the derivative-control array of
order j is multiplied by the outward exact enclosure of h^(-j), and is
then evaluated at s. The subclass clears the previously computed norm
cache and recomputes every Taylor remainder after this scaling. Thus
derivatives of f_t use h^(-j-1), and collision/transport derivatives use
h^(-j), with the physical t radii in Taylor's formula. No omitted chain
factor remains in either a center coefficient or a global remainder.

Every leaf is contained in one closed physical interval, so Taylor's
formula only differentiates a single polynomial extension. Continuity
of f and f_t across a knot makes the source and its exact optimal support
residual agree there. All x/v derivatives also match because the endpoint
Fourier polynomials agree. Global C1 in t and the required spatial and
velocity smoothness therefore hold, although higher t derivatives may
jump. The original target does not require those higher t derivatives.

## Complete cover, norm, and classical interface

The initial heap contains a complete partition of every time piece.
Each adaptive step removes one active box and replaces it by its two
exact midpoint children in the same piece. No stale parent remains in
the active set or heap. Every stopping rule takes the maximum over the
whole active cover, not merely the most recently refined piece. Exact
per-piece volumes equal 2h and the total volume equals 2; construction
also preserves nonoverlap and adjacency. A budget stop therefore retains
a valid, possibly wide, complete source upper bound.

The coefficient norm and optional Fejer norm take the maximum over all
Bernstein controls in all pieces. Their positivity bounds the profile
for every t in [0,1] and every receiving velocity. The two oscillation
points are checked against the true physical target interior, located
in their actual pieces, and evaluated at the correct local times. Exact
matching makes either choice at a shared knot equivalent. Distance is
rounded upward and oscillation downward, as in the inherited backend.

The inverse selector is the single measurable original-even full-mark
row determined by this one globally C1 profile. The explicit smooth-in-v
profile and its bounded exact residual directly provide a classical
target example. No weak-law approximation, postlimit row gluing, or
unproved existence bridge is used. The full [0,1] source cover includes
the complete prehistory, not just the target interior time strip.

## Independent checks

The wrapper's complete self-test was rerun successfully, including
unequal-piece transport/collision calibration, physical h^(-1) scaling,
rejection of value/derivative/gap defects, and identical one-piece
source/norm/oscillation/distance bounds with the frozen local engine.
The saved self-test version is
`../results/lag_piecewise_time_support_self_test.json`, blob
`797b28ec80adcb27dae51902415aa4317ba7cadf`.

To test the higher scaling factors separately, I represented the same
global function t^3 cos(2 pi x) by exact cubic Bernstein controls on
[0,1/7], [1/7,2/3], and [2/3,1]. At an interior point in each interval,
the wrapper's derivative arrays enclosed the exact rational values
t^3, 3t^2, 6t, 6, and 0 for orders zero through four. All fifteen exact
interval comparisons passed. This checks the factors that the first-
derivative-only calibration would not by itself exercise.

The mixed calibration input/result bind to blobs
`f1e4e3bfda9f9a8e013c92d3ef7331b0857e1e62` and
`340ce3b79d8f1f4b882ee8acf2209b145f0c446e` respectively. Their reported
M<=2, H<=7.49252029614526757656770 and oscillation lower
0.530330085889910643300633 are consistent with the independently derived
exact source supremum sqrt(1+4 pi^2)+pi/(4 sqrt(2)). The successful
self-test recomputes this complete calibration internally.
