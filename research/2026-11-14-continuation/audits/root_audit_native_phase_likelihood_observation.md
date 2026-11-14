# Root audit of the native phase-likelihood and exact observation interface

Date: 2026-11-14 UTC. Reviewer: /root.
Verdict: PASS at the stated auxiliary scope; no target closure.

Exact source reconstructed in full:
`notes/phase_likelihood_posterior_spread_and_exact_ira_observation.md`,
PLP v1, `e1fd82f6d88049969eaee1acc275396d9693b65e`.

I also read and reconstructed the complete SPV source
`a65d5e874a3511d4ceb96be96a482a99716c3874`, FGP source
`3902f9d13064fc96e82a8d493ba1ed3606bb388b`, and FBW source
`5c201694490c359eebfbe4ebd98be1bd29e94fdd` in this continuation.
Their independent written audits remain the primary version bindings.
The PLP design and age-wise scales were discussed with me before the
author saved the proof; this is a separate proof reconstruction, not
an independent claim of idea provenance or formal verification.

## Fragile points checked

1. The small-natural paired formula includes the canonical drift and
   only its correct |w|<=rho part. The complementary annulus is not
   charged again as a separate drift. Scaling w=rho z gives h^(-1),
   and the odd ground multiplier is O(rho|z|), so its product with the
   first difference is integrable at every 0<sigma<2.
2. The exact ballistic pullback removes transport. Both augmented
   increments in PLP9 start at zero, have the stated simultaneous
   physical jumps, and require their joint cutoff calculation.
   Splitting at R pays the velocity cutoff by R^(-sigma), with no
   normalized large-jump tail hidden in the small generator.
3. PLP14 uses a genuine receiving density. On a line an outward
   segment of length rho stays outside the excluded ball. Every
   positive factor is comparable along that segment; the merely
   measurable q factor is used only through its two-sided bounds.
4. The young/old cohort balance is relative to each cohort's own
   likelihood mass. The last-event expansion has the correct order
   P J S, with the actual killed-small continuation; no random last
   time is treated as a stopping time. The hazard factor is bounded
   because C/h is integrated only over an interval of length h.
5. Integrating the reference increment before evaluating the parent
   likelihood gives exactly PLP19. The terminal factor is k((f-x)/tau),
   and its spatial derivative is retained. The relative K_a derivatives
   have the required scale. Gaussian convolution preserves the
   inequalities by positivity at EVERY independent floor.
6. For b<=1 the three ratios in PLP24 are bounded by b>=A_0 tau.
   For b>=1, ell_b=tau controls both terminal and stable factors.
   Positive disintegration over the sigma-finite age measure is legal
   after the established IRA weight makes the joint measure finite.

## Scope retained

PLP proves actual-V posterior spread, its bounded dispersion, and its
conditional pair-energy consequences. Its original source-age condition
is explicit. It does not itself prove X or W spread, a field trace,
or RKR10. PSP and KLP are separate subsequent sources for different
extensions and must not be read back into this frozen PLP version.

For FBW I checked the uniform Fourier-denominator bound through the
whole amplitude interval, the leading positive shell term, its uniform
O(rho/N) remainder, the FULL negative-square budget, and the positive-floor
binary dithering. Its frozen prior has no native chronology. It excludes
the asserted all-prior one-bit payment, not the fixed-future native gate.
