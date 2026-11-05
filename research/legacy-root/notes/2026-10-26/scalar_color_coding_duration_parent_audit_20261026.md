# Parent audit of the actual scalar coding-duration estimate

Date: 2026-10-26. Reviewer: `/root`.
Complete source: `scalar_color_coding_duration_20261026.md`, frozen
`76ab3cacf693f5d23896b96f246996649762488e`.
Verdict: **NO_GAP_FOUND in the stated scalar-amplitude model**.

The reviewer requested an actual-time test after the frozen coding
diagnostic, then reconstructed the full resulting proof. The review
is not blind, formal verification or expert certification.

The frozen binary example has zero outgoing color energy because the
snapshot depends only on x. Its different velocity variances are
distinguishable by the bounded cosine statistic, while the initial
spatial labels become hidden under any fixed positive Gaussian
covariance as their separation vanishes. This validates only the
snapshot claim, with the time evolution expressly retained later.

For SCD3, the spatial coordinate has derivative a_d squared-to-the-
stable-order, namely a_d^sigma. Its inverse derivative is g_d. Thus
operational spatial velocity is g_d V, and dividing by the physical
clock speed g_d gives exactly physical velocity V. The inverse clock
rate is a_d^sigma, giving the required stable velocity generator.
Both laws use the same additive stable path and differ in operational
position by the constant Delta. This is an explicit actual coupling,
not a deletion of residual jumps.

The integrated stable variable has exponent proportional to
`|xi|^sigma s^(sigma+1)`, hence density sup norm
`C s^(-1-1/sigma)`. The BV shift bound holds even when b has nonzero
limits at infinity, since its translation difference is integrable.
Integrating the minimum of this estimate and the bounded-function
estimate gives the claimed power theta=sigma/(1+sigma), uniformly in
the initial deterministic spatial shift and velocity.

Monotonicity of a supplies uniform variation of the clock density;
the monotone observable and the BV product inequality supply uniform
variation of the observable-weighted clock density. The expected
all-time clock discrepancy is finite by the nonnegative BV estimate.
The deterministic inverse-clock inequality uses the correct lower
clock-speed constant. The common-interval and two endpoint errors in
SCD6 then prove the estimate for every finite physical interval.

The result is the absolute value of a signed time integral. It does
not bound the integral of absolute gaps or a pointwise total-variation
distance. Its duration consequence requires a gap of one sign throughout
the interval. General radial/time/state-dependent kernels have no
asserted common scalar clock and spatial coordinate, so the proof
does not discharge the full FCE residual or the target theorem.
