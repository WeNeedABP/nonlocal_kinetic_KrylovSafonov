# Separate review of MSC1--MSC5

CANDIDATE_VERSION: `multiscale_center_coherence_20261025.md`, frozen Git blob
`612e708e741ea91a2bdadbd6b6ecd1dd4bec3e60`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker written reconstruction by
`/root/fresh_projected_mechanism`, 2026-10-25. The reviewer authored the MCT and
AEK notes on which this source builds and exchanged task messages with the
author. This is not a context-isolated review, formal verification, or external
expert certification.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete MSC1--MSC5, including posterior ratios,
finite/infinite tail coherence, the deterministic multiplicity constant, the
actual two-copy interaction with killing, and both weighted corollaries.
No projected occupation estimate, all-scale summability, density/scale law, or
full-target Holder statement is in the checked scope.

VERDICT: NO_GAP_FOUND.

## Reconstruction

For the polynomial kernel, the exact ratio is
`B[(1+z^2/(B delta)^2)/(1+z^2/delta^2)]^p`. Its range is
`[B^(1-2p),B]`; normalization by the correspondingly bounded spatial marginal
therefore puts the posterior Radon--Nikodym ratio in
`[B^(-2p),B^(2p)]`. Applying that comparison to the nonnegative square about
the coarse mean gives `S_delta+|u_delta-u_Bdelta|^2<=B^(2p)S_Bdelta`.
Reversing the measures gives the stated reverse inequalities.

At physical scales with ratio `B=q^(1+sigma)`, the assumed bound
`S_delta_j<=zeta^2 r_j^2` implies successive mean increments at most
`sqrt(R_B) zeta r_j`. The geometric sum is exactly bounded by
`sqrt(R_B) zeta r_j/(1-q^(-1))`. For a finite chain the same estimate ends at
`u_delta_N` and needs only the stated bounds through `j=N-1`. This is
pointwise coherence; it supplies neither temporal coherence nor a raw-mean
identification. The enlarged annuli are disjoint precisely under the two
explicit inequalities in MSC2.

For the multiplicity estimate, if `j<k` are consecutive active indices then
the reverse triangle inequality gives center displacement at least
`(a-b/q)r_j`. Weighted Cauchy--Schwarz costs at most
`r_j^2/(1-q^(-2))` times the normalized increment energy in `[j,k)`.
Thus each successive active gap consumes at least
`(a-b/q)^2(1-q^(-2))`; those index intervals do not overlap. This reconstructs
the exact denominator in MSC3.1 and confirms the use of `1+energy/cost`.

For the two-copy identity set `Y=X-X'`, `W=V-V'`. The test
`Theta_delta(Y)W` is linear in each velocity, so its velocity martingale
generator is zero under the stated moment localization. Since `dY=Wdt`, its
transport derivative is exactly `phi_delta(Y)W^2`, with positive sign.
Independent killing gives the sum of the two hazard rates and the product
surviving law; it does not justify dropping that term. The bounds
`|Theta_delta|<=1/2` and total mass at most one give
`|I_delta(t)|<=M_1(t)` and killing-error magnitude at most
`2Q integral M_1(t)dt`, yielding MSC4.2 with the stated constant.

At a fixed original point `(x,v)`, the posterior square identity is
`integral phi_delta(x-y)(v-w)^2 dmu(y,w)
 =m_delta(x)[(v-u_delta(x))^2+S_delta(x)]`.
Integrating against the original law proves MSC4.3--4.4; no independently
shifted observation law is introduced. Markov's inequality then gives
MSC5.1. Combining MSC1 with the same weighted budget on
`{m_delta_j>=M_j}` gives MSC5.2.

## Fragile interface and limitations

MOST_FRAGILE_STEP_RECONSTRUCTED: The original-path weighted variance identity
MSC4.3 and the signed pair-killing term were both reconstructed explicitly.
Replacing the original law by a smoothed law or omitting killing would give
a different argument. The moment localization relies on the finite-moment
actual killed-law setting explicitly stated in MSC4, not on an unproved
second moment for the full un-killed stable law.

SOURCE_AND_HYPOTHESIS_CHECKS: The source itself was read completely. MCT/AEK
dependencies are auxiliary calculations authored by the reviewer; the AEK
bounded-killing source and actual moment scope are the ones retained here.
The later AC-chain-rule clarification in AEK does not alter the finite-moment
pair identity, which follows directly from actual stopped Dynkin formulas.

ISSUES: No material gap found in the frozen claims. In particular, the
uniform-in-N conclusions deliberately stop before the weighted sums in MSC5:
neither a small receiving-set volume nor the stated moment bounds supply a
summable lower relation for `M_j r_j^2`. The source correctly leaves that
obligation open.
