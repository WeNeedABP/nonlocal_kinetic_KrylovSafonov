# Independent audit of SFL32: spatial freezing and last-block regularity

Date: 2026-11-19 UTC. Auditor: `/root/receiving`.
Audited source: [native_spatial_freezing_last_block_regularization.md](../notes/native_spatial_freezing_last_block_regularization.md).
Frozen source blob: `f7d6044431f514ea99f848cbda509ac691efa745`.
Verdict: **NO_GAP_FOUND** in the stated sigma<2/3 comparison and spatial-only Besov conclusion.

I read the complete note, the complete FSR32 and UGL32 inputs, and the complete NDF source at blob `0f184cb691962419934f90accfa723bed27e1a36`. This audit does not assume phase or velocity densities.

## 1. Full spatial rate modulus

On the union of the two nonzero height-cutoff supports, the metric square-root Lipschitz estimate bounds both envelope heights by C_Q(1+H). It gives the two small-mark bounds C_Q sqrt(1+H)|w|^(1-kappa) and C_Q sqrt(1+H)|xi||w|^(-kappa). Their squared radial integrals, split at |w|=|xi|, have the common power 2-2kappa-sigma. The strict positivity condition and the resulting range sigma<2/3 are correct.

The cutoff-product term introduces only sqrt(1+H), not H: its height increment uses the same square-root estimate and the row itself is bounded.

For large marks, the receiving square roots grow at most linearly in |w| under the global metric bound. Keeping the cap in the row difference produces integral min(1,a(1+r))^2 r^(-1-sigma)dr <= C min(1,a^sigma). This retains the entire large tail. The final exponent theta is chosen below both sigma and the inner exponent, as required.

Fixed positive ellipticity converts squared row differences into either directional rate relative entropy with a bounded scalar constant.

## 2. Actual likelihoods and the frozen reference

The global height-modified row has deterministic finite full square action to the midpoint row by FSR32. The same is true of the spatially frozen row. The likelihood and reverse-likelihood constructions therefore give actual full-tail laws and the consistent velocity Markov reference needed by NDF. The frozen ballistic spatial path stays fixed under later velocity restarts.

Under the actual modified law, the ballistic position deviation is bounded by elapsed time times the velocity maximum. The upper-row maximal tail and theta<sigma give its theta moment with the exact exponent theta(1+1/sigma). Integration of the directional relative-entropy rate proves SFL11, and Pinsker proves the stated whole-path TV bound. No drift change is omitted because both rows are increment-even under the same symmetric truncation.

## 3. Honest last-block comparison

The original law and the globally modified law agree before the actual height/domain stop. Stopped uniqueness is imported only from the bounded-action modified law, where it is available; uniqueness of an arbitrary union-envelope martingale problem is not asserted.

Optional stopping at the first height hit, honest domain exit or terminal time bounds the height event by B_t/H. This includes an entrance already above H and retains the literal overshooting value. It uses a past-conditioned source inequality, not conditioning on a future rare event.

The reference mixture for already exited histories is the actual midpoint continuation. Newly exiting live histories are paid by the explicit domain-exit term. These facts justify SFL14 and preserve the identity of the actual spatial marginal.

## 4. Spatial translation and density conclusion

NDF gives the spatial derivative supremum and the upper-row estimate gives the spatial moment about each component's own ballistic center. Splitting at radius h^k R yields the two terms |xi|h^(-k)R^d and R^(-beta). Optimizing R proves the exponent beta/(d+beta). Arbitrary mixtures preserve this L1 translation estimate because it is applied before integration over the differing centers.

For a weak native limit at a deterministic time with domain-exit probability tending to zero, lower semicontinuity of the signed-measure TV norm transfers the approximate translation estimate. The fixed choice H=h^(-2rho/3) balances the two approximation errors up to their fixed constants. The subsequent h optimization gives the positive exponent in SFL19.

A finite measure whose translations converge to it in TV is absolutely continuous: average the translation estimate against a smooth approximate identity and pass to a TV limit of absolutely continuous measures. The stated first-difference bound is exactly the claimed positive L1 Besov translation seminorm. No pointwise continuity of the spatial density, common positive component, or velocity density follows by this argument.

The refined B_t-dependent optimization in SFL20 is also correct when B_t/h^rho >= 1, and the separate H=1 regime is retained.

## 5. Limits of this certificate

The result is uniform in the native indices at each fixed metric and selector choice, under the stated source and exhaustion assumptions. Its constants are not uniform under arbitrary metric sharpening.

The path error is additive for the whole law. It is not a relative comparison on a rare ballistic or reset receipt event. Consequently the note correctly leaves open whether it can beat the much smaller common communication mass at the same horizon. The position-independent singular-velocity examples are compatible with its spatial-only conclusion.
