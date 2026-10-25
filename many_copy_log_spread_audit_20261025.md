# Whole review of the pointwise many-copy logarithmic spread lemma

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSION: `many_copy_log_spread_20261025.md`, Git blob `d215f17d5a2ab14e4aa4fe0927ea0865eb0db749`, MLS1--4 in full.

VERDICT: NO_GAP_FOUND for the all-dimensional pointwise generator lemma and its precise retained-jump extension. Spatial grouping and logarithmic endpoints remain unproved interfaces.

PROVENANCE: The reviewer proposed the logarithmic test and its all-dimensional block count, independently derived the displayed generator estimate, and read the complete written candidate. This is a whole check with overlapping derivation provenance, not an independent discovery or formal certification.

For the orthogonal centering projection P, a block jump has squared norm (1-1/N)|w| squared and inner product U_i dot w with the centered configuration. Multiplying the two squared regularized radii gives exactly the polynomial in MLS2.1. The bound |c_i|<=1 follows either from that projection or from |U_i|<=sqrt(1-1/N)|U|. Summing the squared maximal angular cosines gives at most N/(N-1)<=2, so the stated bound of eight bad blocks is safe in every velocity dimension.

On a good block all directional centered increments are nonnegative. On its normalized annulus1<=t<=2 the polynomial is at least3, giving the claimed half-log3 bound. The factor one half from the even first-difference generator and radial integration produce exactly g_(d,sigma) as defined. Angular dependence of each kernel causes no problem, since the sign estimate holds in every direction and the lower ellipticity constant is used only on nonnegative increments.

For every remaining block, the polynomial is at least (1-t squared) squared. Thus its negative increment is bounded by the negative part of log|1-t squared|. This radial majorant is integrable: it is quadratic at zero, logarithmic at one, and zero beyond sqrt2. The definition of b_(d,sigma) includes the correct centered-generator factor. The upper ellipticity constant therefore bounds every negative block uniformly, even at a configuration with only one outlying velocity. This is precisely where an inverse-radius test with a nonintegrable line singularity would fail.

Adding good and bad blocks gives MLS3.2. The displayed structural choice of N makes its bracket at least lambda g N/2. Using sqrt(1-1/N)>=1/sqrt2 gives the stated explicit constant in MLS1.1. Tail integrability follows from logarithmic growth and sigma>0; local centered integrability uses sigma<2 and epsilon>0. The pointwise calculation requires no independence or coefficient regularity.

With jumps retained up to J, the normalized good annulus is still present when R_epsilon<=sqrt(1-1/N)J/2. Discarding other good nonnegative contributions and bounding the remaining bad negative part by the full radial integral proves exactly the restricted assertion. It does not give positivity for arbitrarily large spreads under a fixed truncation.

For independent actual copies, single-block compensated jumps provide the required generator. A membership rule depending only on continuous positions is unchanged at a velocity jump, so the collision calculation applies to a currently selected block. Rank exchanges during transport are separate terms; the candidate correctly leaves them unpaid. Likewise an initially coincident velocity block has log epsilon as initial value, and no epsilon-uniform occupation estimate follows from naive Dynkin passage. These limitations are material.

No correction was requested. The lemma is a new pointwise collision tool in all d>=1 and all stable orders in the target, not a proof of projected uniform integrability or the Holder estimate.
