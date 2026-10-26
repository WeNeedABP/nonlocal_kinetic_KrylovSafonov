# Complete separate audit of original color spatial-smoothing loss

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack`.
Revised candidate: `original_color_spatial_smoothing_20261026.md`, frozen
`ca2f405f463a79a1a3baffe4ecb7025e8e4f5184`.
Verdict: **NO_GAP_FOUND** for OCS1--5 in their stated scopes.

I read the whole candidate, complete RV1--8 at the named source blob,
and the complete LCO/LFD/SOR inputs during this and the preceding LCO
audit. The author communicated the proposed Gaussian-overlap mechanism
before this review. This is a separate sampler's complete reconstruction,
not blind-context review or formal verification. The foundational SCI
actual-test interface remains imported as explicitly stated by LCO.

## A precision issue repaired before this verdict

The initial candidate at 0947f6f31a507fc676d3da6351815b18bf4bb308
explicitly mentioned continuation after the first common event, but
its OWN-exit marginal populations also require continuation after the
OTHER coordinate exits. I requested this be stated to prevent retaining
LCO's common-exit freezing convention. The revised OCS2 now uses the
unrestricted LFD/SOR interlacing, turns off the common channel when
either source leaves the comparison region, and continues the individual
original marginal until its own exit. This is supported by the existing
global construction and repairs the ambiguity. No new theorem about a
rough process is needed.

## OCS1: overlap under a common-clock close coupling

For any finite common dominating clock measure, disintegrate the pair
submeasure and the two marginal measures. On each clock fiber the
position marginals of pi are dominated by the corresponding nu_i.
Convolution preserves that domination. For the pi-marginals, at each
receiving x the inequality

    min(integral k_l(x-x_0)dpi, integral k_l(x-x_1)dpi)
       >= integral min(k_l(x-x_0),k_l(x-x_1))dpi

is immediate because each of the two integrals dominates the right
side. Integration in x and clock proves the lemma. The overlap of
two equal-variance Gaussian densities with displacement d is
`2 Phi(-|d|/(2l))`; their crossing point is the midpoint of their means.
For |d|<=l this is at least `2 Phi(-1/2)`. The proof is valid for
singular original measures and requires no density of their clocks.

## OCS2: the correct original populations and rate normalization

The revised own-exit continuation has each original marginal generator
unchanged until its own exit. Before the first common exit it agrees
with the LCO law. The LCO pre-first-common strip record therefore has
clock-position marginals at most q nu_i. Apply OCS1 to pi_l/q, whose
mass is m_l/q, or use homogeneity of overlap. This gives exactly
`overlap(k_l*nu_0,k_l*nu_1)>=(c_G/q)m_l>=c_0 l`.
No independent-product property of P^c is used.

## OCS3: binary experiment, cemetery symbols, and variance loss

Each label-conditional observation law is a probability measure. Its
alive part is `H^(-1)nu_i`, where H=T-g, and its remaining mass is put
on a label-revealing cemetery symbol. The cemetery symbols are distinct,
so their overlap is zero before and after smoothing. The alive parts
after the Gaussian channel are `H^(-1)k_l*nu_i`.

The sampled variables form the Markov chain `L -> W -> W_l`, including
the unchanged cemetery channel. Thus
`E[beta|W_l]=beta_l`, and expansion of the square gives
`E|beta-beta_l|^2=B-B_l`. Since L is binary with equal priors,
`E L^2=1/2`, so its Bayes squared-error risk is `1/2-B_l`.

For two conditional laws with densities p_0,p_1 relative to their sum,
this risk is

    (1/2) integral p_0 p_1/(p_0+p_1).

Because `ab/(a+b)>=min(a,b)/2`, it is at least one quarter of their
overlap. This yields OCS3.2 with the displayed factor 1/(4H).
These are finite conditional-expectation identities; RV2's infinitesimal
chain rule and any forward density regularity are unnecessary.

## OCS4: the spatial color is predicted by the actual solution

At an alive source velocity v in B_R, Jensen bounds
`|f(v)-b_f|^2` by the uniform B_R average of `|f(v)-f(u)|^2`.
For v,u in B_R, the stable lower bound is at least
`lambda(2R)^(-1-sigma)`, giving OCS4.2 with a structural constant.
The entire velocity ball lies in the admitted equation region.

For label i the squared gap between L and the actual f-value is at
most its nonnegative original gap. The independent uniform clock and
the original own-exit optional comparison give its mean at most delta.
The averaged outgoing Gamma budget contributes at most
`C C_E delta/H`. The inequality
`|L-b_f|^2<=2|L-f|^2+2|f-b_f|^2` then gives OCS4.3. On cemetery states
the exact revealed label is used and contributes zero error. This
explains why no uncontrolled exit tail appears in that estimate.

Subtracting the unsmoothed risk from the smoothed risk is exactly J_x(l).
Combining the lower smoothed risk with OCS4.3 proves
`J_x(l)>=c_2 l-C_1 delta`. All normalization factors and marginal
dominations are preserved; no success-conditioned optional identity
has been introduced.

## Scope

The result is a lower bound on the loss of binary prediction information
through a KNOWN spatial Gaussian channel. Its overlap is after that
channel, not overlap of the original spatial laws. The original small
solution energy supplies the good unsmoothed predictor; it does not
already control the additional spatial channel. OCS5 accurately leaves
the required kinetic upper bound on J_x(l) open and does not substitute
RV8's purely velocity smoothing for it.

No further repair is requested for the revised frozen candidate.
