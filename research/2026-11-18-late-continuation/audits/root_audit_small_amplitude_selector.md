# Audit of the small-amplitude folded-selector calibration

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: NSC31 v1, `notes/native_selector_small_amplitude_conditional_contrast.md`,
blob `39ae1b235c0ea72cb27f4847828fd749e0ef315d`.
Verdict: **NO_GAP_FOUND at the declared instantaneous and short-strip scope.**
This does not provide a fixed-strip ancient sharp-failure family or a
target counterexample.

I read the complete source. The two folds at the specified fibers have
opposite complete centered differences `2 delta(1-exp(-|w|^2))`. Their
ratio to `min(1,|w|^2)` is uniformly positive and bounded on every
nonzero mark. Thus `alpha^2<<delta=alpha^p<<alpha` produces full row
contrast while the native `k A_W` tends to zero. No physical tail was
omitted, and each own branch has zero fold remainder in that exact
fiber calculation.

For the classical realization, the additive backward semigroup splits
the terminal field into the displayed spatial and velocity terms by
linearity; independence between its integrated position and final
velocity is not needed or used for that split. Scaling the spatial
second difference gives its complete stable integral `O(tau^sigma)`.
On the fixed annulus the plateau-error probability is
`O(tau^(1+sigma))`, and increasing the exponent in `tau=alpha^m`
pays all listed error terms. A fixed plateau margin ensures no fold
crossing before marks of order `1/tau`; the remaining full tail costs
`O(tau^sigma)`. Local quadratic exponential remainders, bounded
own-plateau increments and the actual exterior receivers give the
stated vanishing source drift at those two points.

The resulting continuous folded row has the common actual-law
realization inherited from CPB. Its comparison field solves a genuine
backward constant-row equation on the stated shrinking strip. It has
not been checked against the full ancient sharp normalization, so it
cannot refute either the history-integrated NCC gate or the original
problem. It specifically rules out a uniform payment of raw conditional
row-contrast amplitude by the displayed native curvature amplitude.

The final cancellation warning is also correct with its stated equal
weighted point populations and even observer. Reflection through the
midpoint fixes the Brier density and sends `u` to `1-u`; for a
constant-in-output coefficient contrast the integrated cross
`integral delta W delta u` is zero after translation/reversal. Its
square-completion penalty can nevertheless be positive. The exact
signed current therefore remains a distinct and potentially weaker
requirement than a bound for that penalty alone.
