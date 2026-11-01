# Audit of the bounded future-source heat perturbation

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic`.
Source: `stable_diagnostic_future_source_heat_perturbation.md`.
Verdict: NO_GAP_FOUND in FSH1--10 under their stated common-observation,
common-source, finite-mass, and inverse-Gram hypotheses.

The mixing identity follows directly by writing the entropy of the
sum as the sum of entropies plus the binary mixing entropy. In
particular, its two negative losses have reference A+B, and that
reference change is correctly retained. All three right-hand losses
are nonnegative by data processing.

For a raw label in [0,K], subtracting the affine function u log K
makes its entropy range [-K/e,0]. This gives the O(K) cap without
a spurious K log(1/K) loss. Its direct heat divergence is bounded
by K times the observation-noise shift KL. The complement label
lies in [1-K,1]; its entropy curvature is bounded by 1/(1-K),
and OFE's posterior Pinsker estimate provides the displayed
quadratic small-q bound. The constants in FSH2 are conservative.
Integration of min(1,q eta) gives exactly
eta^alpha/[alpha(1-alpha)]. No large recent-ratio cap enters.

For FSH9, conjugating the two separated time-band Gram contributions
by diag(ell I,I) yields a lower full-phase covariance controlled by
the minimum of their scalar clock masses. Both endpoint directions
become bounded vectors after the same conjugation. The previously
proved lower stable-clock negative moment of order alpha then gives
E eta^alpha<=C/ell. The positive common temperature cancels only
when the inserted heat is scaled by the same temperature, as stated.

Boundary checks: the inverse-Gram assertion is for the infinite
lower-activity clock (or another observation with the stated inverse
moment). A finite lower-q truncation can have no future atom and
does not satisfy that assertion uniformly without the positive base
blur. Thus FSH10 cannot by itself justify interchanging the clock
cutoff and zero-blur limits. The note expressly leaves cutoff and
signed-limit obligations to the actual two-time argument. The
direction-marked version requires its angular spanning Gram proof;
scalar mass alone is insufficient. Finally, a q-dependent source
response is outside the theorem: there must be one common B before
the q integration.

No unrestricted Hölder claim follows from this perturbation bound.
