# Audit of the identical positive-cone-source compression countertest

Date: 2026-10-29. Reviewer: `/root`.
Status: **NO_GAP_FOUND in the stated finite-state diagnostic.**
Frozen source:
`coupling_positive_cone_source_compression_countertest.md`,
`0494d68b8942775f25a865f0f7dd280baa37cd55`.

The exact formula for y=X-c_i t solves y'=-sign(y) uniquely:
|y| decreases at unit rate until zero, after which the monotonicity
of -sign prohibits departure. Concatenating finitely many Poisson
switches gives a conservative bounded-speed path law. The chain
compensator, together with the ordinary absolutely continuous
position chain rule, yields Div J_i=q(p_(1-i)-p_i) with no omitted
capture-time term. Hence adding 2q p_i gives the identical positive
source q(p_0+p_1) for both separated cone currents.

A smooth initial spatial density is genuinely compressed onto the
moving line on the no-switch event by time one. While the state is
the other cone, the displacement from that line has derivative of
fixed sign and magnitude at least three, so its zero set has zero
time measure. This proves the asserted failure of reverse
occupation domination pathwise and then in expectation.

The fresh-source part is also literal. On the event with first switch
S in [1,2] and no later switch through T>10, the displacement from the
new line starts at -4S and is erased at unit rate, giving capture
at 5S. Its probability is (q/2)e^(-qT). The density-in-velocity
variant retains this calculation with the stated delays: initial
capture occurs by 5/8 and capture after the first switch by
5S+3/8<11. Internal speed changes do not alter the cone-state
indicator and thus do not alter the two current equations.

These are exact source-current countertests, including fresh random
receiving velocities in the second version. They are not stable
semimartingales: their planned speed changes and compressive
deterministic dynamics violate the original characteristics. Only a
fixed pair of cones is tested; simultaneous all-bump PCS identities
are not claimed. Rescaling constructs a separate example at each
scale, not a single process with the full stable family of scales.

The conclusion is limited and useful: a positive source comparable
to full occupation, even the identical source for separated cones,
does not itself imply reverse occupation domination or exclude
singular compression. RCO/CNO retain their earlier priority. Original
stable activity, all velocity tests, and sharp-field martingale
structure remain possible inputs beyond this diagnostic.
