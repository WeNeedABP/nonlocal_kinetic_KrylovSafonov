# Independent audit of the strengthened universal radial-projection argument

Date: 2026-10-28. Reviewer: /root/l1_quantile.
Audited addition: STP2 in source_subcritical_tangent_parameter_gap.md,
Git blob 6337e147ce7628e8d09a32a884bb4efd3402bcf6, as strengthened by
/root/l1_countertest. Verdict: NO_GAP_FOUND in that addition.

This audit is complementary to the separate review of STP1 and STP3--4;
it does not present an author's self-review as an independent audit of
those earlier sections.

MFC1 applies with the past-measurable target V_s for every deterministic
s<t. Tonelli over the pair-time square is legitimate because the
equality indicator is jointly measurable and nonnegative. Its integral
is exactly the diagonal mass of the product of the finite velocity
occupation measure with itself, hence the sum of squared atom masses.
Zero expectation therefore yields nonatomic velocity occupation on
one event of probability one. This pays the simultaneous statement for
every velocity level, including levels chosen from the realized path.

The completed-velocity ramp formula is exact for a pure-jump BV path.
Each ramp occupies the clock interval inserted for that original jump;
those intervals are disjoint. Its derivative L1 norm is the original
jump magnitude. Summability of those magnitudes gives both uniform
convergence of the functions and L1 convergence of their derivatives.
The resulting derivative is supported on the inserted intervals, where
the inverse-clock density tau' is zero. Thus Gamma_v'=0 at occupation-
almost every completion parameter. SCM's checked spatial chain rule,
together with zero occupation at V=0, gives Gamma_x' nonzero there.

For any fixed realized path with these two deterministic properties,
and any center whatsoever, the horizontal velocity level through the
center has zero occupation. On its complement, the displayed crossing
ratio and angular derivatives are nonzero at occupation-almost every
parameter. Countable denominator/distance localizations put both maps
within the ordinary one-dimensional Lipschitz area formula. This gives
AC crossing-time and radial pushforwards. Nonatomic velocity occupation
also removes the phase-center atom. The bounded total mass and signed-
step representation identify the actual free CDF with its AC version.

The argument is deterministic for all centers once the single full
path event has been fixed. There is therefore no uncountable intersection
of center-specific probability-one events. Averaging over paths and
dominating by finite pathwise time weights preserve absolute continuity.

The artificial free intercept remains X_s at a new fictitious time
zero. This audit does not transfer the conclusion to the physical
tangent intercept X_s-sV_s or to the original conserved spatial tag.
