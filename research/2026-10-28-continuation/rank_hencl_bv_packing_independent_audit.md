# Independent audit of the rank-weighted BV packing upgrade

Date: 2026-10-28. Reviewer: /root/coupling.
CANDIDATE_VERSION: 3c1a61d4d852c539b1eeaa0700f1a0183a00d138
REVIEW_MODE_AND_ACTUAL_PROVENANCE: a separate worker read the complete HBP
source and reconstructed its geometry, rank expectation and path-velocity
identification. The reviewer had previously audited frozen HTC source
74f96d1165ada4c328b1a3a56380c77d5e8ce458 and its primary Hencl input.
This is independent of the authors' own interface check, not formal proof.
VERDICT: NO_GAP_FOUND in the stated deterministic BV/cadlag upgrade.
SCOPE_CHECKED_AND_NOT_CHECKED: HBP1--5. Martingale velocity, diffuse-time
jump intensity, full tagged phase support and stable production are absent.

## Packing and the adaptation to HTC

For a fixed sufficiently small r, the common rectangle grid has area
16 w r^2 per cell and its central diamond has area 2 w r^2. Both side
lengths tend to zero even when eta is proportional to r. Every point
of U eventually lies in a cell with closure in U. Dominated convergence
therefore permits finitely many such cells with total area at least
|U|/2. The disjoint central diamonds remove at least |U|/16. Repeating
in the open remainder gives the claimed countable full-area packing.
The argument permits arbitrarily small additional image and preimage
diameter bounds. It does not invoke a differentiation theorem for
unbounded-eccentricity rectangles.

Different diamonds may use different eta_D, including at different inner
depths. This preserves HTC's matrix formula: every preceding INNER
compression is the same diagonal factor k/(k+1), independently of width.
Only the last outer escape contributes its eta_D. The relative outer
matrix is still [[d_k,+/-eta_D],[0,1]] or its transpose. All new eta caps
are upper bounds, so the earlier cone and Lp estimates survive unchanged.
Each packing is made separately within an open affine parent. That is
essential to preserve both the constant-Jacobian area fractions and the
fixed number of polygonal pieces after pullback.

## Frozen edges and level-counting

The refinement can be performed without deleting positive area. An active
parent has a finite outer-escape history and lies in affine cells of every
earlier map: earlier inner maps are affine there, and maps after an outer
escape leave it fixed. Splitting at its polygonal edges leaves countably
many open affine pieces and only null boundaries. New supports can lie
strictly inside these pieces. Thus every earlier piece edge is fixed
pointwise by every later correction.

Let P be one support diamond pulled back to the original domain, and D
its current image diamond. The final homeomorphism agrees with the
current map on every edge of P. It maps P onto D: the boundary is fixed
with the same image, and homeomorphism plus bounded-side preservation
determines the interior. Hence the final active coordinate on P has
range in an interval of length 2wr. The uncut probability rank R has
density eta_0(R), giving the bound 2||eta_0||_infinity wr for meeting P.

Every edge has an affine final active coordinate. Unless the chosen R
is its one possible constant value, that level meets the edge in at most
one point. There are only countably many edges, so all such exceptional
ranks have probability zero. The final quantile path is continuous and
has only one physical time at a given spacetime point. Consequently it
meets the finitely many piece edges of P at only finitely many times,
bounded by their fixed number. This pays the total variation of the
piecewise constant correction along that path, including repeated
approaches: repeated crossings of the same edge would require additional
distinct level-edge intersections, which are unavailable.

## Expected variation and the two limits

The direction correction is bounded by C_P eta_D, with a finite constant
depending on the affine parent row ratio and the fixed cones. This
constant can be chosen independently of inner depth because d_k>=L/2.
The inactive direction is unchanged. Therefore both expected variation
and expected supremum of one correction along the final active path are
at most C C_P eta_D w_D r_D. Since |D|=2w_D r_D^2, imposing
eta_D<=epsilon_(j,k) r_D/C_P makes these at most C epsilon_(j,k)|D|.
The extra rank-width factor is indispensable; a raw sum of angle caps
would not give this estimate.

At fixed j,k the image supports are disjoint inside a unit tile. Summing
their areas, then the summable epsilon_(j,k), gives a finite sum of the
expected variations AND of the expected suprema. Only finitely many
tiles are visited on the compact physical time interval. Tonelli makes
both sums finite for almost every rank. Choose right-continuous values
at each correction's finitely many edge times. The correction series
then converges uniformly along almost every path to a cadlag BV function,
with integrable total variation. At the terminal endpoint one can choose
the left limit; this changes no integral and creates no extra variation.

This pathwise series also agrees with the independently defined limiting
direction field at almost every occupied point. The field converges
uniformly by the summable stage cone caps. For one fixed point, a stage
has only inner rescalings and at most one outer escape, so it changes
direction by at most C delta_j. A killed row retains its old direction
only as an auxiliary definition; it carries no density for that color.
On the full-area union of frozen sets the surviving row is nonzero and
has precisely the final direction. On almost every path the correction
series is absolutely convergent in supremum norm, so grouping corrections
by stages is legitimate. Disagreements at piece-edge times are countable
and do not affect time integrals.

## Identification with an actual cadlag velocity

The original quantile paths are Lipschitz. Their a.e. time derivatives
can be chosen jointly Borel by difference quotients. For a continuous
CDF, G_i(t,q_i(t,A))=A for uniform A in (0,1); thus the rank is determined
by the observed position. Equivalently the uncut R is determined outside
the null set of plateau levels of Psi. The path derivative consequently
has no residual randomness after conditioning on (t,X). Equality of
the integrable path-law current and the CDF-derived current identifies
that derivative with j_i/rho_i for dt times path-law almost every point.
The limiting direction field has the same value there. Hence the cadlag
BV series is a genuine velocity version and X_t-X_s=int_s^t V_r dr.

The velocity stays in the claimed bounded signed interval: away from a
countable set of edge times the field lies in that closed interval, and
right continuity preserves it at the remaining times. The expected BV
bound includes the constant initial direction and the summed corrections.

ISSUES: none found. No uniform BV bound over every rank is claimed or
needed. The construction remains deterministic after the rank is revealed,
so its finite-variation jumps are not the unpredictable stable production
required by the authoritative problem. This upgrade removes a path
regularity loophole in the deterministic countertest and nothing stronger.
