# Independent audit of the continuous-clock spatial mixing calibration

Date: 2026-11-04. Auditor: `/root/core_challenge`.
Source: `regularization_poisson_clock_spatial_mixing.md`.
Frozen source blob: `dd2a7ee9dc28fc2521dcdf80cf640af11b24376f`.
Verdict: **NO_GAP_FOUND in PCM1--6 at their stated scopes.**

Conditioning on the Poisson count gives uniform unordered jump times.
After additionally conditioning on terminal velocity, the signs are subject
to their sum, but each signed centered uniform has the same symmetric law.
Consequently their sum still has the iid centered-uniform law in PCM2,
independently of the allowed terminal velocity. This proves the joint-phase
version rather than only a spatial marginal assertion.

The Fourier bound for the n-fold uniform convolution is integrable for
n>=2 and gives the displayed 1/sqrt(n) estimate; n=1 is separate. Symmetric
unimodality gives TV at most the translation length times the peak density,
with the stated sup-over-events convention. Poisson averaging therefore
gives PCM5, and the balanced Bayes-error factor in PCM6 is correct.

The convolution extension requires the explicitly stated independence of
the residual endpoint. Conditioning on an arbitrary feedback-rate future
would not preserve it; PCM4 correctly excludes that step.

For PCM5's arbitrary predictable lattice row, marked completion produces
a potential point process with deterministic intensity relative to the
retained causal filtration. The positive sign and the bottom acceptance
interval guarantee an accepted jump on the one-potential-point event.
The change of variables y=x+epsilon(T-s) gives the factor epsilon^(-3).
Adding the positive and negative velocity slices gives exactly the factor
lambda T/epsilon^2 in PCM8. Its exponentially small prefactor is retained.

This diagnostic excludes HQC's deterministic-grid spatial code in the
additive Poisson model, while preserving the precise feedback and infinite
small-mark limitations. Neither angularly atomic lattice jumps nor the
one-point event constitute the original stable-comparable kernel theorem.
