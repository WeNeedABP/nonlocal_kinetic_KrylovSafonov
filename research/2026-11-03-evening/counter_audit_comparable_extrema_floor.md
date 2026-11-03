# Independent audit: comparable-extrema degree floor

Date: 3 November 2026. Reviewer: `/root/counterexample`.

CLAIM_UNDER_REVIEW: CED1--6 and its nonperiodic, changing-shape
small-scale scope.

CANDIDATE_VERSION: `root_comparable_extrema_degree_floor.md`,
frozen Git blob `223462b64756c5c681e7b71b45977a926076a07f`.

DEPENDENCY_VERSION: UPD, frozen Git blob
`d95f58a5f56bb4957548c0ca8de47575e15177dc`, independently audited
in `counter_audit_uniform_periodic_shape_floor.md`.

VERDICT: **NO_GAP_FOUND** in the stated/inherited sufficiently-small-r
scope. The source's proof explicitly requires the receiving cutoff-one
condition, as UPD did. Adding the words "for all sufficiently small r"
directly before CED2 would make that inherited qualification easier to
read; it does not change the mathematical claim being audited here.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: inspected the complete frozen CED
source, independently reconstructed the common receiving-phase change
of variables and its quantitative lower bound, and checked all reused
UPD signs and hypotheses. Written mathematical review, not formal
verification.

## Exact reconstruction

The two radii exp(-theta_i) lie in [r,e^(L_*)r], so UPD's source
construction applies exactly at v=0. The receiving log phase is
xi=theta_i-tau_i. For the common interval

    J=[theta_0-L_*-2,theta_0-L_*-1]

and theta_i in [theta_0-L_*,theta_0], the full range is
`1<=tau_i<=L_*+2`. Thus each exact positive density W_(a_i) has a
uniform lower bound there. The change of variables has absolute
Jacobian one. It is correct that the same phase xi can correspond to
different physical marks at the two sources: the integrals are
independent and neither equation requires matching those marks.

The receiving radii exp(-xi) are between e^(L_*+1)r and
e^(L_*+2)r. They, and their actual receiving velocities, are within
the fixed cutoff-one region at sufficiently small r, uniformly in
the changing shape. This is the only small-scale geometric restriction.

For the two source extreme values, the exact adverse increments are
bounded below by

    1-chi(xi)-(exp(p tau_+)-1),
    1+chi(xi)-(exp(p tau_-)-1).

Both leading terms are nonnegative and sum to two pointwise, so the
two actual density factors may each be replaced by their common
positive lower bound. Integrating over the interval of length one
gives a structural positive contribution. The error integrals are
O(p), uniformly over the compact tau range; UPD5 also bounds them
globally. This proves CED6 without any periodicity, derivative bound,
extreme-set width, or separation lower bound.

The favorable-curvature estimate uses only chi in [-1,1] and the
actual +/-1 departure values, so UPD6 applies unchanged. Combining
it with the two extremal PDE inequalities UPD10 gives CED2 with
`rho_i^(sigma-p)<=e^(sigma L_*)r^(sigma-p)`. The signs, amplitude
factor H/A, and exponent sigma-p are all correct. The continuity
extension from almost-everywhere inequalities continues to justify
the essential source norm, even when the two source phases or the
shape depend on r.

## Scope check

Every periodic shape with any positive period L<=L_* has both extrema
inside an interval of length L_*, so removing UPD's lower period bound
is valid. The nonperiodic extension is genuinely stronger. It still
requires comparable opposite full extrema and the global power-envelope
range relation. In particular it does not silently address periods
or transition widths tending to infinity, general moving profiles,
or the original unrestricted target.

The stated fixed-p, fixed-amplitude bounded-forcing consequence is
valid. No change in target parameters or hidden normalization is used.

## Version companion: explicit small-scale wording

The root author adopted the recommended statement clarification in
`root_comparable_extrema_degree_floor.md`, now frozen at Git blob
`d89e3acd3a292aa84b40ddaf5a5b857d6bfa5d69`. The statement now says
"for sufficiently small r" directly before CED2. The proof and
mathematical content are unchanged. I inspected the updated statement;
the **NO_GAP_FOUND** verdict above applies to this clarified version
with the same scope and provenance.
