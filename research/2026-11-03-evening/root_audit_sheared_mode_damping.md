# Independent reconstruction of the transport-active sheared-mode estimate

Date: 3 November 2026. Reviewer: `/root`, separate from the author.

CANDIDATE_VERSION: `counter_sheared_mode_damping.md`, Git blob `9acbb12ed173a4b7f214f613853c7e4650f82dbb`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete read and independent reconstruction of SMD1--5, particularly the high-amplitude interval and source integral. Written mathematical review, not formal verification.

VERDICT: NO_GAP_FOUND in the exact single-mode scope.

At a peak of the cosine, every even paired mark has nonpositive second difference, and the stable lower bound gives m'<=-lambda c|eta|^sigma m+H. At a quarter phase every paired second difference is exactly zero. Taking the same quarter phase at velocities +/-e1/2, at separately chosen interior positions, cancels theta' and gives |m(eta1'+kappa)|<=2H. The available x1 interval spans a complete phase period when kappa>=4pi. The continuous extremal inequalities justify all evaluations from the essential source norm even for a merely measurable row.

On an interval with m>=A/2 and A>=8H/kappa, the derivative eta1' lies between -3kappa/2 and -kappa/2. A trailing interval of length u spends at most u/2 inside |eta1|<kappa u/8. Its integrated stable damping is therefore at least c kappa^sigma u^(1+sigma). This argument does not presume a sign of eta1 or place its zero outside the interval.

The full Duhamel source integral is bounded by H integral_0^infinity exp(-c kappa^sigma u^(1+sigma))du=C H kappa^(-sigma/(1+sigma)). A last-entry time where m=A/2 would give A<=A/2+C H kappa^(-alpha*)<3A/4 under the chosen high-amplitude condition. Thus the high-amplitude component reaches time zero, where only m(epsilon)<=M is used before epsilon decreases to zero. This proves the claimed damping and endpoint spatial seminorm without assuming continuity at the initial face or an unlisted derivative bound for k.

SCOPE_CHECKED_AND_NOT_CHECKED: checked every dimension/order/contrast for the specified one Fourier phase with arbitrary C1 amplitude, velocity frequency and phase rotation; full nonlocal velocity receivers; bounded classical profile; original essential source norm; all positive times and the interior endpoint spatial exponent. Not checked or claimed are arbitrary superpositions, general profiles, full Euclidean regularity of this entire class, or the unrestricted target.

MOST_FRAGILE_STEP_RECONSTRUCTED: the last-entry argument plus the complete source convolution, which removes a spurious logarithmic loss while allowing the instantaneous shear frequency to pass through zero.

SOURCE_AND_HYPOTHESIS_CHECKS: the proof is elementary and self-contained. Neither an additive-row approximation nor a coefficient regularity theorem is used. The positive lower row alone pays damping; the upper bound remains part of the target class but is not needed in this particular estimate.

