# Independent reconstruction of the finite-variance observation scale

Date: 2026-10-30. Reviewer: /root/fractional_flux, independent of the FVO author.

CANDIDATE_VERSION: age_finite_variance_observation_scale.md,
Git blob 3780451498c00a6af464680692bd07602e429f40.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: direct algebraic and measure-level
reconstruction by a separate running agent. No formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: FVO1--FVO13, positive scale noise from zero,
all-dimensional product, VOC/OCE compatibility, and fixed-scale OBE use.
No unblurred spatial Fisher bound or signed source cancellation is checked.

VERDICT: NO_GAP_FOUND in the stated auxiliary result.

## Kernel and generator reconstructed

Differentiating c_R=R/[pi(R^2+y^2)] gives
c_R-R partial_R c_R=2R^3/[pi(R^2+y^2)^2]. Hence the Fourier transform is
(1+R|xi|)exp(-R|xi|), and direct integration gives variance R^2.

The key positivity is independently checked in physical space:

    k_R(w)=R^2/pi integral_0^infinity
                 u^3 exp(-u)/[w^2(w^2+R^2u^2)]du>=0.

This form agrees exactly with the proposed Cauchy-kernel minus resolvent
formula because integral u exp(-u)du=1. It also avoids relying on the
incorrect generic inference that a nonnegative Fourier symbol is a Levy
exponent. Tonelli gives integral w^2 k_R(w)dw=2R. Consequently the
time-dependent Levy measures are integrable from scale zero in the
required (1 wedge w^2) norm, and their compensated L2 construction has
variance S^2-R^2 on a scale interval [R,S]. The characteristic exponent
integrates to R|xi|-log(1+R|xi|), identifying the exact marginal density.

The evolution is convolution ordered but not a stationary convolution
semigroup in R. The source explicitly makes this distinction.

## Entropy and observation interfaces reconstructed

Product kernels have covariance R^2 I. Their first two relative derivatives
are bounded at scales R^(-1),R^(-2), and the global shift ratio grows at
most as a fixed polynomial in |w|/R. Positive convolution preserves these
inequalities, proving OCE's centered log-ratio bounds without a phase
density premise on the original measures. The separate scale increment
is a probability convolution, so every convex perspective entropy decreases
at fixed priors. This proves the favorable partial age derivative when
R(h) is increasing; it does not absorb the cohort's own age derivative.

VOC uses only the retained identity V=Y-Z and E|Z|^2=dR^2, giving the exact
dB R^2/h coefficient. Combining with the OCE integral at R=h^(1/sigma)
gives h^(2/sigma-1), C/h, and the favorable scale sign exactly as stated.
The smooth truncated log must be the OCE version with bounded first two
derivatives; its fixed derivative factor is properly retained in FVO13.

OBE also applies to this product observation at every fixed R. Its kernel
lower bound has loss 3d log(1/R), and its source logarithmic moments are
paid by GMS. Thus the source budget is finite at fixed R, but becomes
of order log(1/h)/h at the natural vanishing scale if estimated in absolute
value. The FVO result does not cancel that term.

## Critical limitations retained

The scale generator is a sum of coordinate Levy generators in d dimensions.
It need not satisfy the target's isotropic lower bound, because it is an
auxiliary common observation and is used only for its positivity/entropy
sign. No original-law replacement is made.

The vanishing covariance coefficient multiplies an unproved spatial Fisher
quantity. Taking a zero spatial-observation limit at each fixed age can
still destroy the resulting estimate. The explicit source and gradient
limitations in FVO5 are necessary and correct.
