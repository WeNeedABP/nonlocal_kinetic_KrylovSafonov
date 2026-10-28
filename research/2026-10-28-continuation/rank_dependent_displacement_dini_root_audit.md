# Root reconstruction of dependent-displacement Dini recovery

Date: 2026-10-28. Reviewer: /root.
FROZEN_SOURCE_GIT_BLOB: 89a78dfaebef3e4da8ddb3e3275de4407e14c2f6
SOURCE: rank_dependent_displacement_dini.md
VERDICT: NO_GAP_FOUND in DDD1--3's fixed-prior conclusions.

The reviewer suggested examining dependent/ballistic perturbations, then
read the author's complete statement and proof. This is a disclosed
mathematical reconstruction, not a blind or formal verification.

The grid-boundary bound is pointwise in the original and displaced
locations. Thus it genuinely permits the displacement to depend on the
tag, state, past, future and added randomness. The classifier is always
the measurable original cell majority and physical time is observed.
Summing the capped boundary estimates across the geometric h intervals
requires only the displayed integrable logarithmic envelope. The scale
substitution for arbitrary positive beta preserves the same envelope.
No semigroup monotonicity of this arbitrary observation family is used.

For the ballistic weighted occupation, W(v)log(2+|v|_1) is bounded for
every d>=1 and sigma>0. Hence its integral is finite even with no velocity
moment. The conclusion remains for that weighted prior; it is not an
unweighted full-velocity theorem.

For the adversarial bounded-shift version, every observation kernel has
the same grid-majority upper bound, which is independent of that kernel.
Taking the supremum first therefore retains the bound at each scale;
the subsequent integration does not exchange a supremum and an integral.
This proves Dini control of R_* directly. Its monotonicity follows from
inclusion of admissible kernels, and supplies scalar measurability and
the full-limit little-o consequence by integration over [delta,sqrt(delta)].

The equivalent matching characterization is also correct. Disintegrating
the common observation measure gives a same-time original subcoupling
whose endpoints are within 2delta. In the reverse direction the two
endpoints of any such subcoupling can be sent to their midpoint, using
its disintegrated kernel for the matched fractions and leaving unmatched
mass fixed. Each move is at most delta in the stated l1 norm and the
matched common observed mass is preserved. Extra overlap can only help
and is covered by the first inequality, so the two suprema agree.

DDD gives no lower bound on actual-law mixing, no selected-jump/Palm
comparison, and no transport of the physical generator under an arbitrary
observation map. These explicitly retained limitations are essential.
