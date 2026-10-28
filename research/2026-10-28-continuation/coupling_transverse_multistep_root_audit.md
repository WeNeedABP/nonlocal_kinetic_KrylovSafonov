# Root audit of the full transverse-alignment bound

Date: 2026-10-28. Reviewer: /root.
FROZEN_SOURCE_GIT_BLOB: a487a001bc6eaa4c40346d20afa2657060fdc189
VERDICT: NO_GAP_FOUND in the stated common-filtration scope.

The reviewer read TMA in full and independently reconstructed its
conditional maximal and geometric estimates. The entire RFC source was
also fetched and read at blob 24904d8a6770c9ced41b4425b36d7136c38d8844
to check the sharpness construction, including exact compensation.

Splitting each actual marginal at a/2 gives a large-jump probability
of order Lambda h a^(-sigma). The compensated smaller jumps have
conditional quadratic variation at most C Lambda h a^(2-sigma), so
the conditional L2 maximal inequality gives the same order. Evenness
removes the finite annular drift correction. This estimate requires
the marginal characteristics in the common filtration and does not
assume independence of the two velocities or their small jumps.

On the simultaneous small-fluctuation event, projection onto the
initial relative-velocity direction increases at speed at least
3delta/4. Starting from the radius-r ball, the relative position must
leave before eta+3r/delta while velocity alignment remains impossible.
The maximal bound with h=5r/delta then gives C Lambda r/delta^(1+sigma).
Closed-tube endpoints cause no gap: the infimum of the strict outside
set is a boundary time by continuity, and the velocity bound includes
that time. A terminal cap can be handled by capped maximal estimates
or the stated independent admissible extension.

RFC's two equal channels have increment pairs (w,w+D) and (w+D,w).
Their marginal removed density is the same, and their truncation
compensations cancel exactly. The construction extends directly to
R^d with q_D(w)=lambda min(|w|^(-d-sigma),|w+D|^(-d-sigma)); its finite
integral scales as |D|^(-sigma). For identical constant kernels the
unused intensity is synchronous. The first channel event therefore
has exactly the exponential reset/doubling probability used in TMA4.
This proves sharpness of the order for velocity alignment only.

The estimate includes arbitrarily many small jumps, strengthening the
earlier finite-receiver argument. It does not rule out exiting and
returning, approaching the natural kinetic diagonal, or couplings that
do not preserve both characteristics in one filtration. No universal
coupling obstruction or unrestricted Holder conclusion is certified.
