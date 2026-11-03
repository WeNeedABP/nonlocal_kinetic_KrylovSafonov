# Independent audit: the fixed-channel logarithmic risk budget

Date: 2 November 2026 UTC. Auditor: `/root/entropy_gate`.
Candidate: FCT6 in `copy_fixed_channel_macro_observer_trace.md`, blob
`e9240dbe4cbc5eade82ad788474baa19c93cfbb6`.
Outcome: **NO_GAP_FOUND** in FCT11--14, using the explicitly stated
same-law first-channel receiver estimate FCT6. The entire candidate was
read to check that the law, channel and deficit in this addendum are
indeed fixed across h.

For `S<=1/alpha`, the classifier threshold is exactly
`kappa alpha S`. Keeping its actual bad-event probability gives FCT11.
Its independent spatial-noise tail is uniform in t and decays
exponentially in S. The receiver deficit uses the same observed-velocity
reference marginal for every h; no distinct h-dependent law or source
has been substituted.

Tonelli and the exact tail integral give

`integral_(S0)^(1/alpha) P(d>kappa alpha S)dS
 = (kappa alpha)^(-1)
   E[((d-kappa alpha S0)_+) wedge kappa(1-alpha S0)]`.

This proves FCT12 from the O(alpha) first moment and verifies every
factor in the sharper tail expression FCT13. The abstract deficit
calibration has mean alpha and can move this integral to arbitrarily
large S while keeping `alpha S_alpha` small. Therefore the stated
failure of uniform tail tightness is real at the level of these inputs.

For the iterated limit statement, tagged path convergence gives weak
state convergence at almost every t. At a fixed positive h the bounded
continuous reference kernel makes each tagged convolved density
converge pointwise. Its tagged mass is preserved, so Scheffe gives L1
convergence; the uniform mass bound then permits time integration. The
binary risk density `ab/(a+b)` is globally Lipschitz in nonnegative
(a,b), with the zero convention at the origin. Consequently its
integrated risk is continuous under this L1 convergence. Applying
Fatou first on any fixed finite S interval, then increasing that
interval, gives FCT14. This uses no diagonal interchange near h=0.

The density premise for the reference is needed for that simple
continuity proof and is explicitly retained. The bound is for the full
observer, not its spatial or outgoing projection. A separately proved
comparison such as BVC6 is required before transferring it.

The actual law is Q with row K-J and its retained stable lower floor.
The original U is not a Q martingale without the paid drift described
in FCT7--9. Neither the layer-cake calculation nor this receipt changes
that provenance or treats Q as the original P law.
