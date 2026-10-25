# Whole review of the normalized multi-copy crossing budget

REVIEWER: `/root`, 2026-10-25.

CANDIDATE_VERSION: `normalized_multicopy_rank_20261025.md`, Git blob `c111b261cdae0ae4e7bd1db5bd734fb2db93b8d8`, NMR1--4 in full.

VERDICT: NO_GAP_FOUND in the stated auxiliary scope. This is not a review of a complete solution to the target.

PROVENANCE: The reviewer read the complete candidate, had previously proposed related high-copy and rank directions, and sent a small localization correction to its author. The review is a separate reconstruction, not a claim of independence from the surrounding research discussion.

## Reconstruction

NMR1 uses the uniform deterministic-time velocity-slab bound correctly. Conditional on one of the other velocities, the event that their Euclidean spread is below rho puts each of the remaining N-2 independent velocities in its radius-2rho interval. Independence therefore multiplies the slab bounds. Layer cake gives every negative moment strictly below kappa(N-2); choosing N as in the source pays 1+sigma and hence also the endpoint inverse spread. No conditional spatial-slice or stopping-time slab bound is inferred.

For NMR2 the numerator coefficients sum to zero. Subtracting the common velocity mean proves its absolute value is at most C_N R. Transport differentiates only the spatial sign primitives, producing exactly the negative sum of eta_delta times squared velocity gaps divided by epsilon squared plus R squared. In one jumping coordinate the denominator splits as B_i squared plus (N-1)/N times the squared distance to the other-velocity mean. The constant term in the numerator is bounded by C_N B_i. Scaling by b=(epsilon squared+B_i squared)^(1/2) leaves a bounded scalar profile with two bounded derivatives. Its centered jump integral is at most C_N Lambda b^(-1-sigma), uniformly in the jumping velocity and positions. This verifies the full-generator bound with arbitrary measurable increment-even coefficients.

At fixed epsilon the test is globally bounded. The expectation of the absolute jump generator is integrable over the deterministic interval by NMR1. Localized Dynkin identities can therefore be passed to the whole interval using bounded endpoints, dominated convergence for the generator, and monotone convergence for the nonnegative transport cost. Sending epsilon to zero uses the deterministic endpoint inverse-spread bound and monotone convergence again. This keeps the mollifier shape out of the constant and uses no inverse moment at a random exit time.

NMR3's pointwise objection is valid: at a configuration with one outlying velocity, that coordinate's jump line meets the common-velocity diagonal. The negative inverse-radius singularity is nonintegrable along that one-dimensional line. Increasing the number of coordinates does not remove it. The actual proof instead integrates the near-alignment cost against independent other velocities.

NMR4 accurately identifies the missing localization. In its fixed-time diagnostic, spatial coincidence makes the two crossing velocities equal, while independently sampled auxiliary velocities retain nonzero spread. The normalized trace can consequently vanish without vanishing ordinary spatial collision density. This diagnostic is not asserted to be a positive-noise kinetic solution.

## Correction and limits

The first version called the transport derivative globally bounded for every smooth probability mollifier. Such a mollifier need not be bounded at infinity. The repaired proof uses the nonnegative localized transport integral instead; boundedness of the test and integrability of its generator suffice. No other correction was requested.

The result requires actual independent whole-space laws in the stated TAB/Dynkin class. It neither constructs those laws for arbitrary rough coefficients nor localizes auxiliary velocities to a crossing fiber. It proves no projected Lq estimate, uniform integrability, or Holder estimate.
