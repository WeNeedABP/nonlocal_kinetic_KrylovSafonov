# Independent audit: moment-free forecast chain rule on the original history

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/duality_actual_history_forecast_chain_rule.md`,
Git blob `bb632972dbebb263347657c1781e4b8b36f2831e`.

Outcome: **NO_GAP_FOUND for the exact conservative semimartingale
characteristics stated in (C1).** The complete candidate was read.
The two functional inputs were independently reconstructed in
`challenge_audit_forecast_average_collision.md`, blob
`91e7b30e5ef29a0f25727eeb4c9a9379b77d6d6d`, and
`challenge_audit_forecast_power_ledger.md`, blob
`2f4444c70c484d874a38a8f4818a5587a7134f0a`.

## Fixed-scale analytical bounds

The uniform ratio bound controls both perspective derivatives on
the entire positive observation cone. Applying Gaussian source
derivative bounds in the original velocity direction gives (C5):
that direction has observation mean shift `(cw,w)` and squared
precision at most `2/epsilon^2`. The paired second difference is
therefore bounded by a fixed constant times `min(|w|^2,1)`,
which is integrable against the full stable measure for every
`0<sigma<2`. The bound is uniform over priors and does not require
the logarithmic source improvement.

For narrowly convergent equal-mass priors, both observed densities
converge pointwise: the potential kernel can be written directly
as the product of the spatial Gaussian and the smoothed Bessel
velocity kernel, which is bounded and continuous at fixed scale.
Their integrals remain the common mass, so positivity gives `L1`
convergence. The limit densities are strictly positive. The ratios
thus converge pointwise and remain bounded by `r0`. The positive
segment formula proves the displayed functional continuity.

Moving the Bessel convolution onto the pullback kernel gives an
integrable envelope for each source derivative on a compact set
of source points and forecasts. Gaussian derivative envelopes,
convolved with a probability kernel, remain integrable. Dominated
convergence and compact equicontinuity therefore justify (C7),
including its two original velocity derivatives. There is no
comparison of an uncontrolled spatial Gaussian likelihood here.

## Same-history approximation

The processes in (C9) retain exactly the original jumps larger
than `r`. Compensation on each bounded symmetric annulus vanishes
by the original predictable increment evenness. Thus the path
difference is precisely the omitted compensated small-jump
martingale, whose quadratic variation integral is
`Lambda T |S^(d-1)| r^(2-sigma)/(2-sigma)`. The stated maximal
`L2` bound and the integrated position bound follow. These are
bounds on path differences and never require an initial moment.

In the free frame a retained jump is `(-tw,w)` and the frame is
constant between jumps. Its signed source has total variation
at most twice the finite retained intensity. Thus (C11) gives
TV-Lipschitz increments. The candidate correctly avoids the
invalid general inference of a derivative in TV norm.

The partition proof repairs that point. On each interval the
exact positive-segment first variation is a bounded continuous
test, so the weak source identity can be applied to it. The
free-frame law is TV continuous on a compact time interval;
its image is consequently compact in the narrow topology.
Joint continuity of the pullback tests in that prior, time, and
the segment parameter makes the partition-test convergence
uniform on every compact phase set. The finite measure obtained
from the absolute retained source over time is tight, and (C4)
pays its complement. These observations justify the passage of
the source sums. The explicit free-group derivatives are bounded
and jointly narrowly continuous, so their separate sums converge
as stated. Under the forward free map, `(-sw,w)` becomes `(0,w)`;
the collision in (C13) therefore has the correct original source
position.

The retained compensator is always the original `k_s(w)`, even
when it remembers the removed small jumps or depends on more
than the present state. It is not re-evaluated at the truncated
path. Its pathwise evenness legitimately pairs (C13).

## Full-mark limit and scope

Uniform-in-probability path convergence, narrow continuity of the
functional and tests, and their local uniform derivative bounds
give convergence at each fixed nonzero mark and almost every
physical time. The domination
`Lambda C_h min(|w|^2,1)` is independent of the truncation and
integrable over the full mark space. Bounded convergence in
probability followed by dominated integration in marks and time
therefore proves (C3). The omitted core has the stated
`O(r^(2-sigma))` bound. Both resulting integrands are bounded at
the fixed observation scale, which supplies absolute continuity.

This is a valid chain rule for any already specified conservative
law with (C1), including arbitrary initial phase laws and
predictable history-dependent rows. It asserts neither existence
nor uniqueness for a new martingale problem. A stopped or
nonconservative law still needs its actual source term; this
audit does not remove that term. Within the stated conservative
scope, no moment, phase density, or replacement feedback law is
hidden in the argument.
