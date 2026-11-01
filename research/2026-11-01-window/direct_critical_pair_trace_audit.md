# Independent audit of the critical quadratic pair trace

Date: 2026-11-01. Auditor: `/root/direct_route`.
Source: `carrier_packing_pair_trace_critical_power.md`, blob
`cdbcd4881298f109696a9eb5c22033c47f103713`.
Outcome: **PASS for CPT1--4 at their stated scope.** The critical
p=2 trace and its beta time-Frostman bound are established. General
current-source domination remains separate.

The Lipschitz ramp composed with absolutely continuous D is a
continuous finite-variation process. Its chain rule holds off the
two corners; on either level set D'=0 almost everywhere, so the
corner convention is immaterial. Product Ito with bounded Y has
no covariation term. The martingale integrand is bounded and
predictable. Localization of the path variation followed by
nonnegative Fatou handles the possible lack of moments of W.
The sign YW>=0 is global, and the enlarged transform psi_(2B)
equals the identity on a neighborhood of every counted B-patch
velocity. Thus the critical quadratic tube bound is valid.

At any right-moving visit, cadlag W is strictly positive on a short
outgoing interval. D is strictly increasing there, and its change
of variable turns the tube integral into the average of Y over
levels (z,z+delta). That average tends to the outgoing speed.
Any finite collection of distinct visits admits disjoint sufficiently
short outgoing intervals. Nonnegative Fatou therefore bounds the
sum of speeds, including a visit at the source stopping time and
excluding the terminal endpoint where no outgoing interval is
available.

For each fixed speed threshold, infinitely many visits on a compact
interval would force infinitely many fixed-size oscillations of W
between positive and nonpositive values. This contradicts the
existence of its one-sided limits. Such visits can consequently be
enumerated by successive debuts after the preceding visit; the
strictly increasing outgoing segment supplies a positive gap.
Countable thresholds give measurable sums. Conditional Fatou then
applies to the conditional product bound after arbitrary bounded
source stopping times. No future crossing indicator is inserted
into a compensator or a martingale isometry.

The closed-target first debut is a stopping time and is attained
by right continuity. Its hit is a right-moving visit whether or
not a velocity jump occurs there. The conditional critical bound
pays every subsequent visit sum uniformly in the complete source
history. Multiplying by the first-hit probability is legitimate.
The velocity maximal event and buffered PTC concentration give
that probability O(h^beta), uniformly in the speed threshold.
Monotone convergence as the threshold decreases and the area
formula then prove CPT7 at p=2 and every p>=2.

The earlier sigma<1, p>1+sigma jump-variation extension is compatible
with this proof and has a separate audit in
`direct_pair_crossing_time_frostman_audit.md`. No part of the present
argument controls an arbitrary current Borel source weight by its
ordinary occupation; the source correctly retains that limitation.
