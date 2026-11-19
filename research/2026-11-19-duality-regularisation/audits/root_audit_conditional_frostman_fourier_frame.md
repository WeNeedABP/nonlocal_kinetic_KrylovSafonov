# Audit: conditional Student concentration and the directional Fourier frame

Date: 2026-11-19 UTC. Auditor: /root.

Candidate read completely:
../notes/challenge_student_conditional_frostman_and_fourier_frame.md,
blob 32e1a4957bc5cf07352ae829217f1745716d6db2.

Input PTC was read completely at
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca; the current SM input is
53de48491cca197fec21a7b1fc1d045650522173, already read in full during
this window. The audit concerns the displayed killed-cohort physical-time
scope, not an extension to a noise-interior survival-conditioned bridge.

Verdict: **NO_GAP_FOUND in F4--F7 and their stated scope.**

## Conditional carrier and denominator

At each fixed output y, the chosen normal eta(y) and center b(y)
are deterministic parameters for the conditional-after-birth PTC
estimate. The alive event need not be independent of the slab.
Apply conditional Holder directly to their intersection and the
Student likelihood ratio. The slab probability is bounded using
the FULL original continuation, which is a legitimate upper bound
for the killed intersection. The p-th likelihood moment is exactly
SM's original small-mark martingale bound. This gives exponent
theta(1-1/p) and the ORIGINAL birth-history weight
Q_(delta,a)(y-X_s).

Integration over birth histories keeps that same weight. SM's
pointwise lower alive denominator therefore cancels it with only a
structural constant. This proves F5 at every output, including
arbitrary measurable normal fields and nonnegative output weights.
No division by the probability of a small output event is made.
Choosing p large supplies any strict exponent gamma<theta.

The negative scalar-distance moment in F6 follows by integrating
the slab distribution below epsilon, using gamma>zeta, and the
trivial bound above epsilon. It does not imply a density.

## Fourier operator estimate

Replace a hidden-history label B by its conditional mean given V.
This preserves its Fourier transform and decreases its L2 norm.
Gaussian Fourier inversion gives the exact positive symmetric
kernel c K exp(-K^2|eta.(V-V')|^2/4). F5 and a Gaussian annular
decomposition bound each row integral, uniformly in its center,
by C K min(1,(K epsilon)^(-gamma)). Symmetry gives the same column
bound. Schur's inequality therefore proves F7 with the actual L2
label norm, rather than only a bound for bounded labels.

The kernel is positive even for a complex signed label: the
quadratic form is nonnegative, and Schur is applied to its absolute
kernel. No unjustified pointwise decay of a characteristic function
is inferred from the concentration bound.

## Limits that remain

The original cohort has a physical elapsed-age buffer, is killed at
its true first large mark, and retains delta=L h epsilon. Its
posterior denominator and conditional prior change under a moving
forecast observation. F7 does not by itself pay that change.

At an interior current Stein bridge, conditioning on survival of its
unrevealed endpoint is a further change of law. The present audit
does not apply the physical-time killed-cohort moment bound to that
conditional interior. A pre-current alive cohort with the entire
current innovation retained is a different, potentially legitimate
construction, which requires its own statement and proof.
