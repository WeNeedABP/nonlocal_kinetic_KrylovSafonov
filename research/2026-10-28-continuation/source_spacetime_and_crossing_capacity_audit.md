# Independent audit of spacetime and crossing-time capacity

Date: 2026-10-28. Auditor: /root/source_geometry.
Source: source_spacetime_and_crossing_capacity.md,
Git blob 1cff9d0396746aaf247d60ac28aa324ca99ccecb.
Outcome: NO_GAP_FOUND in the stated corollaries of PTC.

The full SPC source and its complete PTC input
source_power_terminal_projection_concentration.md,
b2e48bd3e2adf15c23fc469d1f9b6860b004ccca, were read. The conditional
escape/annular recursion, finite ratio-scale induction, and affine
kinetic clock in PTC were reconstructed sufficiently to check the
exact terminal and conditional estimates used here. PTC already has
separate independent audits; this audit concerns SPC's transfers.

1. For a=1,b=0 the operational clock is t^(sigma+1)/(sigma+1).
   A spacetime r-ball has time length at most 2r and every spatial
   slice lies in an r-interval. Integrating the terminal estimate
   over t>=tau gives the exponent 1+beta, uniformly in the center.
   The layer-cake energy bound is valid below that exponent. The
   higher-dimensional statement only uses one scalar projection and
   correctly retains the same exponent, without asserting d+beta.
2. The positive finite-annulus projected source is bounded above and
   below by fixed multiples of occupation. Domination transfers the
   ball and energy bounds; lower domination and full support retain
   nonzero mass in every interior box. No source-rectifiability
   conclusion is inferred from this capacity bound.
3. A target known at the base time can be used in the conditional PTC
   estimate. Revealing an independent entire second path preserves
   the first law's compensator. Alternatively the independent relative
   kinetic law has the sum of the two scalar even kernels; diffuse
   time compensators and independence rule out simultaneous jumps.
   These arguments do not apply to an arbitrary future-coupled pair,
   as the source explicitly states.
4. On the bounded-speed event, a selected zero in [a,a+h] implies
   |Y_a|<=Bh pathwise. Thus the crossing-time estimate follows from
   one deterministic-time small-ball estimate. The selected time can
   be nonstopping and the future weight can be arbitrary in [0,1]:
   only domination is used, not an actual compensator under that
   weighted law. Strip-boundary intervals have the same bound after
   moving the comparison time to tau.
5. Each speed cutoff has a finite q-energy for q<beta. Cadlag paths
   have finite speed supremum on each compact interval, so disjoint
   integer-speed pieces cover the selected-time law. This proves
   its stated countable energy decomposition and null-set properties.
   It does not make the law absolutely continuous in time; positive-
   dimensional singular crossing measures remain compatible.

The declared cutoff 1<=B<infinity avoids a vacuous 1/B convention.
No further correction is needed.
