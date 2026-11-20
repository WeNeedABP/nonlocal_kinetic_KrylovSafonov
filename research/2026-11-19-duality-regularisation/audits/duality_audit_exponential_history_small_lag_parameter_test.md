# Audit: small-lag parameter certificate and constant-row birth calibration

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

Candidate: `../notes/mollification_exponential_history_small_lag_parameter_test.md`, blob `29561c7492246309cfb9f762a4009d031cbb0b58`.

Result: **NO_GAP_FOUND in Q1–Q8 and their explicitly limited certificate/example scope**. This does not prove that the true history cost attains the displayed upper bound or refute the target.

## Exact inputs and scope

The complete candidate was read. The complete exponential-feature source `31c4716bdcd5fa6fab244a338ba2447c36b1d9fd` was independently audited at `fdf5c9c861bac195f4f5e011285cffe66cef44ff`. The reviewer authored the mirror source theorem `6b85d200869d86f5cbca269169c408f7b0778c4c`, which was independently audited at `b61a714237a69c57e2561056df20c49040a65014`. The complete positive-principal current `9f6b30714c5459e2fba91c0d312930702b77895d` was read. The coarse-height expression Q6 is used here as its explicitly stated conditional premise, not as a newly proved lower bound.

## Decay and source comparison

Keeping the two exponential terms separate in the predecessor's M11 gives Q1. The entropy function satisfies the displayed subadditive upper estimate, and the finite mass caps handle the range where a crude exponential majorant exceeds the actual mass. Direct integration of each exponential times its one-logarithm factor yields Q2, with structural constants absorbing the fixed b_0 factors.

The conversion `R=exp(-sigma z_0)` gives noise exponent `p(1-4b_0)/sigma<1`. The normalized mark measure has tail `u^(-1-sigma/2)log(1+u)du`. At the forbidden endpoint p=sigma its proposed moment has a `u^(-1)log u` tail and diverges. Thus increasing the feature parameter tau does not improve that available noise exponent.

The mirror coherent-feature estimate is correctly quoted with its own source-moment exponent `p_*>1`. Its dyadic sum below R is of order `sqrt(TR)` times a logarithmic factor at fixed source/horizon parameters; the risk-log continuity modulus adds only another logarithmic factor. This is summability, not decay faster than every coarse-face power. The true pre/post-current root jump remains part of that estimate.

If the available coarse lower certificate is `cR^P exp(-tau H_gamma)/2` with fixed remaining parameters, the ratios of the displayed error certificates to that lower certificate do not tend to zero when P is above their stated decay powers. This comparison is a statement about those sufficient certificates. It does not bound the actual error from below, exclude an improved common component, or exclude a coupled source/parameter argument. The candidate consistently retains those qualifications.

## Constant-row birth example

Conditionally on the stable clock, the spatial component of the birth observer is centered Gaussian with actual covariance

    2b int_0^R (R-s)^2 dS_s I.

The stable-clock Laplace functional therefore gives characteristic function

    exp[-c b^(sigma/2)|xi|^sigma
                       int_0^R(R-s)^sigma ds]
      =exp[-c' b^(sigma/2)R^(1+sigma)|xi|^sigma].

This is Q7 with the correct power of b and R. It concerns the declared Gaussian-clock birth channel, not a new physical drift approximation.

For a fixed positive threshold, the isotropic symmetric stable law with characteristic exponent parameter `epsilon=c'b^(sigma/2)R^(1+sigma)` has tail at most `C epsilon`. A direct proof splits its Lévy process at half the threshold. The probability of any larger jump is `O(epsilon)`. The compensated smaller-jump martingale has second moment `O(epsilon)`, so Chebyshev gives the same order. Symmetry supplies zero drift in the stated convention. This works for every `0<sigma<2`; no first moment of the full stable law is used.

For initial spatial means 0 and e with `|e|=1`, the midpoint half-space classifier has two error probabilities bounded by that fixed-threshold tail. The common mass of the two output laws is bounded above by the sum of those errors. Pushing full phase, or clock-plus-full-phase, to position can only increase common mass. Consequently the full common mass is at most

    C b^(sigma/2)R^(1+sigma),

as claimed in Q8, even if the clock is revealed.

This example excludes a uniformly larger small-R birth minorization of an incompatible power. It does not give an upper bound for every later-time coarse face, and it is fully compatible with genuine constant-row kinetic communication.

## Remaining obligation

The note accurately separates three issues: a width-independent history integral, a summable coherent-source replacement, and the strict signed comparison with the actual coarse face. The first two do not imply the third. A paid use of the positive original Fisher term, a sharper receiving-relative estimate, or a different justified parameter scheme could still supply the missing comparison.
