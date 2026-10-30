# Independent reconstruction of the weighted opposite-pair collision clock

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.
CANDIDATE_VERSION: WOC, `current_weighted_opposite_pair_collision_clock.md`,
Git blob `307f79ccc1c74abd0584eca679ea520896a4edf3`.
RESULT: NO_GAP_FOUND in the weighted opposite-pair Gaussian/Rice clocks
and continuous BV cross-rank conclusion. No self-clock or time-absolute-
continuity conclusion follows from the reviewed argument.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction after
reading the complete candidate and fetching/reading all four frozen
sources: SCL `766c76142ace8a00585203303dc942847864ab49`, SFC
`139bace0481dccc02c119bf866fb999184969295`, PCT
`4496347fca0cc83cc55134fe1ed5e38ebd7a7ae0`, and PCC
`4af8c18e370aa9efa79149d34116546cb4009f0b`. The new finite matching,
weak-star passage, oscillation partition, and weighting argument were
re-derived. The last section below separately checks their applicability
to the new NCF/SSN family; it is not a claim of source priority.

## AWC1. Exact clearance and stochastic scope

SCL4 supplies the tail for EVERY coupling of the two specified opposite
path marginals, not just their independent product. Its rational-time
infimum includes the terminal time. Right continuity extends a positive
lower clearance to every physical time. The argument allows arbitrary
path couplings for the clearance statement, then uses the actual
independent product for the stable compensator estimates. This distinction
is maintained throughout WOC.

At any stable order the relative velocity splits at a positive cutoff
delta into a square-integrable compensated small-jump martingale and a
finite uncompensated larger-jump sum. Annular drift vanishes by evenness.
The larger jumps need no first moment. Orthogonality at the small-
martingale exit times gives the claimed expected exit count, including
the final incomplete interval and the limit from a bounded count.

On each interlaced open interval the relative velocity range has diameter
at most d/8. If its position difference enters |Y|<(d/2)^(1+sigma),
clearance gives |W|>d/2 there, hence a constant sign and |W|>=3d/8
throughout that interval. Monotone change of variables bounds every
Gaussian occupation clock by C/d on that interval. On intervals that
never enter this spatial neighborhood, the elementary bound
`sup_e phi_e(y)<=C/|y|` pays the total elapsed time. This proves the
uniform Gaussian-clock expectation on a clearance event with the exact
power d^(-1-sigma). No assertion about conditional crossing-time density
is hidden in this calculation.

## AWC2. Separate exceptional sets genuinely follow from all couplings

For a finite union of product rectangles, the finite partition reduction
is a bipartite capacitated matching problem. A maximal partial matching
supported on the bad edges can be extended to a full coupling of the
probabilities, so the all-coupling upper bound applies to its mass.
The nonnegative vertex-potential dual has cost at most epsilon. Truncating
each potential at one preserves every edge constraint.

The weak-star subsequence is valid because the probability spaces have
separable L1 spaces. For every fixed finite union of rectangles, each
constraint passes to the product L-infinity limit: pairing with any
product-space L1 test reduces to its two L1 marginals. The increasing
union then gives a+b>=1 on the bad relation product-almost everywhere.
Thresholding at one half yields separate sets with total marginal mass
at most 2 epsilon. Only a product-null exceptional set is asserted and
only that is needed subsequently.

The strict finite-dimensional phase-closeness sets at the countably
many evaluation times are countable unions of product boxes. Thus the
matching lemma applies to the actual relation used in WOC. Summable
exceptional probabilities make the last exceptional level L_i finite
almost surely. Outside one product null set, the pair's clearance is
then at least exp(-R_(max(L_0,L_1)+1)).

## AWC3. Product weights and limit of the cross ranks

On the event max(L_0,L_1)=n, one exponential weight pays
exp(-b_*R_(n+1)), with b_*>1+sigma. The full actual clearance estimate
can be used after dropping the level event from a nonnegative integral.
Its growth exp((1+sigma)R_(n+1)) is summable against this weight. Dividing
each path weight by 1+sup_J|V| then pays the Rice factor |V^0-V^1|
without assuming an unweighted velocity first moment. The weights are
fixed terminal variables and are never treated as a physical change of
law.

Weighted spatial marginals remain nonatomic at every positive time and
weakly continuous in time. Their equal total masses give joint continuous
CDFs. Gaussian smoothing converges uniformly on compact time-position
sets, and hence along each continuous observed path. The weighted Rice
bound pays total variation of the smoothed cross ranks. Uniform path
convergence and lower semicontinuity of variation give a continuous BV
limit with finite weighted expected variation. Strict positivity of the
observed weight transfers pathwise finiteness back to the original law.

## AWC4. Exact limitation retained

PCC needs a self-collision clock, from which its Gaussian convolution
identity creates an L2 density for a strictly positive weighted version
of that SAME occupation. WOC bounds only the opposite-color term. The
two missing diagonal terms cannot be recovered by positivity or by a
change of notation.

The PCT4 singular free-translation example has opposite phase clearance
one and a uniformly bounded opposite Gaussian/Rice clock, but its cross
ranks have singular continuous variation. Positive separate weights do
not repair the conditional crossing-time singularity. The example lacks
the full stable lower bound and is used only for this exact logical
distinction. WOC neither overstates its exclusion scope nor silently
imports the QMS absolute-continuity premise.

## AWC5. Direct NCF/SSN clearance interface

The same WOC theorem also applies to any limit of the new common-state
NCF/SSN sharp family once its usual tagged path compactness is retained.
The needed clearance tail can be obtained directly, without importing
the old residual-law source identity.

Let D_t=|B_alpha(t,Z_t)-I|. NCF supplies

    E D_theta<=C_T alpha

for every bounded stopping time theta, and the repaired field has the
same sharp phase modulus with coefficient 1+C alpha. For a threshold
c alpha R, stop the cadlag deficit at its first exceedance (and use a
slightly smaller threshold if needed for equality at the debut). The
optional deficit bound gives

    P(sup_(t<=T) D_t>c alpha R)<=C/R.

This is a tail estimate, not an assertion `E sup D<=C alpha`. The
stopping time is defined in ONE marginal's own filtration. Conditioning
that marginal on its initial tag costs only the reciprocal of its
uniformly positive tag probability. When an arbitrary path coupling is
subsequently considered, these are still statements about its prescribed
marginals; the coupling is not being endowed with a joint martingale
property and no stopping time anticipating the other path is used.

For any coupling of the two conditional tag marginals, phase distance
less than exp(-R) at a common time forces the sum of their deficits to
be at least c_1 alpha R whenever R is sufficiently large and alpha R
is bounded by a fixed small constant. The marginal maximal estimates
and the lower tag masses therefore give the same all-coupling C/R
clearance tail. This uses no coadaptedness of the pair.

For a fixed finite set of deterministic times, the standard path-coupling
lift passes the estimate to the limit; neither marginal has a fixed
deterministic velocity jump. Exhausting rational times and including the
terminal time gives exactly WOC1.1. The stable upper compensator bound
needed by WOC2 is preserved by the NCF/SSN construction. Thus its
weighted CROSS-clock and BV conclusions have a paid interface on these
new laws as well. The self-clock and time-trace gaps remain unchanged.

More explicitly, R is fixed before alpha tends to zero, so the
restriction alpha R<=c is eventually automatic. Lift an arbitrary
limiting coupling to couplings of the two prelimit marginals by gluing
each marginal's convergent coupling to the limit. At finitely many
deterministic continuity times, the strict phase-closeness event is open
in the finite-dimensional coordinates. Portmanteau gives its limiting
probability at most C/R. The increasing union over finite rational
time sets then proves the infimum statement for that arbitrary limiting
coupling. No limit of pair-dependent stopping times is taken.
