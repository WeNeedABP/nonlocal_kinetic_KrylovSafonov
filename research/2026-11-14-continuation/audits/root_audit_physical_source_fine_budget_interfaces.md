# Root audit of the physical-source fine-budget interfaces

Date: 2026-11-14 UTC. Reviewer: /root.

Exact sources read in full:

- PBF v1, `../notes/physical_balanced_source_fine_budget_and_birth_gate.md`,
  Git blob `c65ed5b181a2645abd1972f3d22c02e31f07d820`.
- PBF-C v1, `../notes/physical_source_fine_bootstrap_for_the_stronger_clock.md`,
  Git blob `89f9964f93e90f45e6219c529d37be1b69c6d009`.

Result: **PASS for the stated conditional mass bootstrap, exact future
potential, and birth classifier tradeoff.** No global fine budget for
CBR's feedback population follows. This is a written audit, not formal
verification. CBR's actual clock is the p=0 case in PBF-C.

The original q semigroup propagates g-weighted mass by a fixed bounded
factor because |L_qg|<=C g. The Brier perspective is increasing in each
colored density and has partial derivatives at most one. Consequently
its change on adding positive physical descendants is at most their
observed mass. Duhamel and the exact weighted source mass therefore
give the Volterra bound in PBF5 and PBF-C1. This argument does not use
sharp-decoder fidelity for a changed population and is valid for each
T-dependent family separately.

Tonelli supplies the factor (M-s)/s^p in the integrated estimate. At
beta=C/(tau z), a short relative z interval makes it small; at the
ACTUAL CBR rate beta=C/tau, a short additive z interval is necessary.
The factor-two local budget is correct in each case. Keeping children
returns the global Volterra problem, and deleting them at a restart
creates a real endpoint face. Its critical z multiplier has not been
lost in either source. Local band estimates cannot be glued while
omitting that face.

PBF8 is the exact original-q future bad-parent integral with its
receiving g and division by the birth g. Passing to the natural law
introduces the positive bounded ground-potential multiplier, which is
displayed. Thus PBF9 follows from the actual Duhamel formula and positive
Tonelli, retaining the original decoder's time and spatial variables.
It is a sufficient estimate for the bad-parent portion only; the new
population's displacement contribution remains separate.

A pointwise accepted-birth bound K_T<=eta z_s^p gives the stated
absorbable cost. For CBR, p=0, so the required bound is K_T<=eta.
The common-output gate in PBF12 preserves equality of the two raw
colored source densities. Its accepted potential cost is bounded in
terms of the UNGATED balanced mass. The rejected source gain is not
estimated or silently retained in the risk current.

The birth classifier statement uses exactly CBR's physical divided-ground
source. Both raw focal colors have density beta a(f); every binary
classifier of f therefore makes error beta R. The original closer-level
classifier is correct whenever the parent decoder error is below its
threshold and tau|W| lies within the stated spatial separation. Its two
exceptional sets give PBF15 directly. All large velocities remain in
the displacement term. Hence a balanced source supported on sufficiently
good sharp-decoder parents must pay that displacement tail; a cutoff
cannot retain the ungated gain for free.

The existing prereward Bellman H_i concerns a later reward and does not
pointwise dominate the current sharp decoder. The source explicitly
retains this distinction. Even under a hypothetical stronger excessive
majorant, Markov's inequality gives the integral dz/z and hence
log(M/z_birth). The bounded fair-gambling calibration in Section 5 is
correct: while alive its deterministic rise is canceled by killing at
rate dz/z, its survival probability is h/(2b alpha z), and its bad-level
occupation is h log(M/l')/(2b alpha). It is expressly not a kinetic law
or target counterexample. It invalidates only an attempted removal of
that logarithm using the supermartingale premise alone.

Finally, an integrable scalar time coefficient multiplying an arbitrary
native curvature-work density is not a bounded multiplier of that
density. PBF-C correctly distinguishes the effective 1/(tau z) coefficient
at CBR's cancelling clock from the earlier 1/(tau z^2) proposal. Neither
coefficient automatically lies in the original control ball. The next
obligation is precisely a global physical descendant/future-potential
estimate, with its accepted source gain and displacement terms intact.
