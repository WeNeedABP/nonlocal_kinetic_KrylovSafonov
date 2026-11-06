# Independent audit of the curved-quadrant global inverse-moment addendum

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Frozen sources and provenance

The complete addendum `curved_quadrant_inverse_moment_addendum_20261025c.md`
was read and independently reconstructed at Git blob
`195da69bd35334867e299292860ce1661d948961` (SHA256
`08d49c93e941bd38e0a98cfb20ed93b0de2a0321d956deef28e379a4d213ad46`).
Its author is `/root/radial_physical_entropy`; the review was requested
after the signed-current review and performed independently of the author's
confidence assessment. The actual family was checked in the complete
`curved_quadrant_global_budget_obstruction_20261025c.md`, blob
`5430d2ba123105140a02f9380505c41d1869fe72`, and its fixed profiles and
normalizations in `full_quadrant_modulation_obstruction_20261025c.md`, blob
`c06e123821e13fa1051da9ded0e75957f1f62033`.

This audit certifies the addendum's global marginal and pair-moment
calculation. It does not duplicate the separate review of CQG2's selected
Hilbert potential or CQG4's shape estimate. Statements combining those
claims with the new budgets remain conditional on their separate review.
No source or shared index was changed.

## Verdict

**NO_GAP_FOUND**, unchanged, for CQA1--3 and the explicitly conditional
implication in CQA4. The uniform estimates hold for every fixed
`1 <= q < 2` and every fixed `0 < p < 1`; constants may depend on those
exponents. For each finite N the pair inverse integral is infinite when
`p >= 1`. This is a statement about the specified smooth instantaneous
posterior family and its global velocity marginal, not an actual kinetic
law, selected-posterior estimate, or target counterexample.

## Fragile-step reconstruction

Write `F(a)=sign*(2+cos a)+r*(B(a)+c_j)`. The source profiles B and g are
fixed and smooth, while `r=N^(-kappa)` tends to zero. On small fixed
neighborhoods of 0 and pi, `F''=minus_or_plus cos a+r B''` has fixed sign
and magnitude bounded below. The signs of F' at the endpoints of each
neighborhood are opposite for all sufficiently large N, so there is
exactly one critical point in each neighborhood. On the complement,
`|F'| >= c > 0`. Thus no new critical points or proliferating inverse
branches are hidden in the rapidly oscillating posterior weights.

Near either critical point a*, uniformly in N,

    c |a-a*| <= |F'(a)| <= C |a-a*|,
    c |a-a*|^2 <= |F(a)-F(a*)| <= C |a-a*|^2.

The finite-branch coarea formula therefore bounds the pushforward density
by a bounded term plus a fixed number of translated one-sided
`C |v-F(a*)|^(-1/2)` singularities on bounded intervals. Their Lq norms are
uniform for q<2. This proof does not require critical values belonging to
different branches to remain separated. Only their number is fixed.

The exact CQG field has six centers `plus_or_minus V+r(B+c_j)`, with
nonnegative weights at most one. Multiplying da by such a weight gives
a center measure dominated by the unweighted center measure, even though
the weight oscillates at frequency N. The finite-width branch is its
convolution with

    (N/r) g(N v/r),

a nonnegative probability density. Its Lq norm cannot increase under
convolution. The factors 1/2 for the mirrors and 1/(2 pi) for the global
spatial average are fixed. Summing six branches proves CQA2.1 for the
actual smooth probability marginal without replacing it by an atomic
approximation. A fixed q>1 also pays positive entropy since
`z log_+ z <= C_q z^q`.

For the pair-difference density h, Young's convolution inequality with

    q = 2 ell/(ell+1),     1+1/ell = 2/q

gives `||h||_ell <= ||rho_bar||_q^2` for every finite ell>1. Given p<1,
choose `ell > 1/(1-p)`. This is exactly equivalent to `p ell' < 1`, so

    integral_(|z|<1) |z|^(-p) h(z) dz
      <= (2/(1-p ell'))^(1/ell') ||h||_ell.

The contribution outside this interval is at most the probability mass
one. All factors and normalization are therefore consistent.

Finally, at fixed finite N, the marginal is smooth, nonzero and compactly
supported. Its autocorrelation is continuous and
`h(0)=||rho_bar||_2^2>0`; continuity supplies a positive lower bound near
zero. Integrating `|z|^(-p)` there proves divergence for every p>=1. This
endpoint observation neither supplies nor requires a uniform L2 bound.

## Issues and limits

No repair is requested. There is no endpoint-uniform assertion as q tends
to two or p tends to one. A finite list of these fixed global budgets is
simultaneously bounded by taking the maximum of finitely many constants.
The addendum supplies no time persistence, phase-area estimate, or
conversion from a global marginal to a spatially selected posterior.
