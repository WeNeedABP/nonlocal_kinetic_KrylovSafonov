# Root audit: stability of the native small-mark current under a short mixture

Date: 2026-11-13 UTC. Auditor: /root.
Candidate: PCL, `notes/short_recent_mixture_and_ordinary_native_current_stability.md`,
blob `a4fe5fadac6a24b48394bfb8f5951527004f3f1d`.
Verdict: **NO_GAP_FOUND within its small-mark sufficient-gate scope.**

The pointwise relative generator premise is now independently checked
in the root TGL audit, blob `723968ea603e80ce7c9e381fa7f827ec5cfe0ae8`.
PCL was read in full, including the full-tail restriction and the
location-weighted GAC error.

Interpolating the full tagged latent prior while keeping the physical
row function fixed gives the displayed derivative of its OWN posterior
and current. The factor P in |A_1-uA| cancels the sole posterior
denominator. Every term is bounded by C P_abs/tau. Integration gives
the total-variation bound even across zero-mass fibers. On the open
interpolation interval the total output is positive wherever either
endpoint has mass; dominated endpoint passage is valid. This proof
does not require coefficient-weighted total-variation closeness.

The ordinary and recent native measures have the same finite mass.
Consequently Xi_h-mu=h(nu_h-mu) has variation at most 2hM, and the
small-mark current and risk differences have the asserted bounds.
The two predictors are separately fitted. Positive full residual
tails admit only the stated one-sided incoming-risk upper bound,
after retaining their actual receiving debit. No absolute full-tail
difference estimate is supplied or needed.

For h=sqrt(alpha)tau^M, M>=1, integrating h/tau with the maximum
allowed amplification gives O(alpha^(1/4)). When a sufficient
small-mark gate is transplanted, its risk difference also contributes
(A+Gamma)h. On the SAME good horizon set with integral A<=K, the
A part is at most K sqrt(alpha)G(Z); the Gamma part uses the exact
derivative of amplification. This justifies the location-weighted
error claimed in PCL12. Tightness and disposal of bad horizon sets
follow the existing GAC order, without conditioning the path law.

Thus the very short mixture cannot by its small mass alone make an
order-one change to the unresolved small-mark current. This does not
equate gates that exploit additional favorable full-tail structure,
and it is not an obstruction to a field-dependent signed estimate.
The established current and law retain the original CWF native
premises; no GSM or Bellman result is silently substituted.
