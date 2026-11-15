# Root audit of the complete fixed-order interaction bound

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND for every fixed order, with the stated row class**.

Full source reviewed and reconstructed:
`../notes/lag_all_finite_interaction_coefficients_have_uniform_spatial_occupation_bounds.md`,
Git blob `6331c39242d9ddd3b143cc7366762bc13d6bc410` (FIO v1).
Root previously suggested retaining FAE's finite-horizon factor, and
after this reconstruction suggested improving the quantitative recursion.
Neither contribution is an independent discovery of the assembled FIO
proof. The review below checks its exact frozen argument and scope.

## Common budgets really precede parameter suprema

The exact Duhamel arrival recursion uses eta_W(b)=b(n+S_W)+Z_W-tS_W.
For a fixed prefix this is independent of the preceding arrival age a.
Therefore each nonnegative component, even if it depends on n,t and
previous parameter-dependent shell restrictions, passes through the
literal affine age operator at the next step. A component's scalar
mass B and width ell are common over all n in the block and all t in
the indicated time domain. The next prefix still has fixed S,Z.

The finite-clock estimate controls integrated outgoing mass with
E_j(r)=min(1,T_* r^sigma)beta_j(r), at the actual incoming effective
radius. The affine endpoint row bound, together with the elementary
finite bound T_*lambda, controls outgoing density with the same E_j
at the instantaneous radius. These are two different radii, and the
proof explicitly puts both into one common radius range before taking
the mark envelope. It does not confuse the two clocks.

For |S|<=4N and bounded relative Z, both ranges lie below C N. The
physical dyadic-shell proof of sum_j sup E_j<=C(1+log N) is valid:
very small reciprocal mark scales contribute at most T_* k^sigma;
very large scales contribute (C N/k)^(2-sigma); only the intermediate
scales contribute a logarithmic count. Physical shell fractions sum
to at most one before any supremum. If Z dominates S and N, both
radii are instead comparable to |Z| and the budget is constant.
This includes the large-S distant-center case.

In the remaining large-S case, the instantaneous radius is bounded
by C|S|. On a dyadic radius shell, both the density and the unrestricted
mass are bounded with the common beta_j(R). Projection onto n+S
bounds the time spent in the enclosing radius-2R ball by C R/|S|,
uniformly in n,t. Thus the restricted mass gains
m_R=min(1,R/(|S|ell)), while its density need not gain this factor.
Assigning B'=C B beta_j(R)m_R and ell'=ell m_R satisfies both parts
of the invariant. The shell itself may depend on n,t; its R, B' and
ell' do not. Zero instantaneous frequency contributes zero curvature.

Large shells retain the same width and have at most C u_ell choices.
Small shells have geometrically decreasing m_R and logarithmically
increasing u_(ell'). Summing the full tail proves FIO9 with finite
D_m. This checks all prefix cases without a phase/mark matching
assumption or a hidden restriction on velocity shifts. Iterating
the positive decompositions and their common scalar budgets gives
FIO12. Identical-phase mark refinement preserves the disjoint physical
budgets, so the labelled-energy defect exposed in FAE is absent here.

## The final lattice/time gain uses no uncontrolled word weight

Every order-K age simplex contains a free interval of length at least
h/(K+1). On that interval the affine action controls both |n+S_j|^sigma
and |Z_j-tS_j|^sigma, with an order-dependent constant uniform in the
location of the interval. Bounded interval endpoints are essential
for replacing its left-end value by the affine intercept, and the
proof retains them. The resulting bound is independent of all ages.

The same-point row-mass estimate first linearizes the square of each
partial positive word mass. Splitting the action into two equal damping
parts then permits extraction of this localization. Summing the literal
older suffix with the other half-action gives c^(-(K-j)). The remaining
prefix is exactly the positive density already controlled by the
common component budgets. Dropping the original long-interval
restriction only enlarges these positive quantities.

For a fixed component, if |S|>=N/2, projection along S gives a time
integral bounded by C_K/N, while the translated lattice sum in n is
uniform. If |S|<N/2, one half of the spatial exponential absorbs N
and the other half supplies the uniform translated lattice sum.
The j=0 part has a direct high-frequency initial-interval exponential.
Summing these estimates against the already common budgets proves
the displayed block bound. This order of operations closes the
specific gap left by multiplying DWG's localization and row-mass
estimates without controlling their correlated weights.

## Scope retained

The conclusion is uniform for each fixed Taylor coefficient of the
specified disjoint-band cosine row, including arbitrary dense spatial
phases, arbitrary unmatched velocity phases, full baseline tails, and
arbitrary initial finite phase measures. The argument applies to the
coefficient, not the factorially rescaled derivative. At zero spatial
frequency every positive-order coefficient vanishes. The dyadic sum
therefore proves its asserted L2_t H_x^s bound for s<1/2.

The stated recursion can grow rapidly with order. Nothing in this
audit sums the amplitude series in that Sobolev norm, proves a density
estimate for the full law, or extends this special row class to every
measurable coefficient of the original target. LGC's actual-law power
loss also prevents summing these bounds to retain the entire s<1/2
range. The full-law quantitative continuation is a distinct proof
obligation and must be audited separately.
