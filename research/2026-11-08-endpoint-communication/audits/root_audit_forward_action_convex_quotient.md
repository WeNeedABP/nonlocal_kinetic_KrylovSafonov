# Root audit: forward-action quotient and the colored feasibility gate

Date: 2026-11-09 UTC. Reviewer: `/root`.
Candidate: `notes/forward_action_convex_quotient_and_colored_copy_gate.md`.
Frozen candidate blob: `adf32f4b731ff034355e5b2afb07989ad928c2c3`.

**NO_GAP_FOUND in the convex lemma and the stated periodic method guard.**
The root proposed quotienting the full forward action and requested the
colored-constraint check; `/root/paired_trace` supplied the lemma and
witness. This audit reconstructs their proof, not a blind review of an
independently selected direction.

The structural box is weak-* compact in L-infinity(mu times nu), even
though nu has infinite mass. The compact smooth test functions supply
L1 constraint functionals because their symmetric increments are
bounded by C min(|w|^2,1). The fixed finite positive mark weight makes
the quadratic objective lower semicontinuous and strictly convex
modulo mu times nu null sets. This proves existence and the claimed
uniqueness. The zero-mass prior is the trivial zero-value case.

The convolution competitor averages the original row at each fixed
mark. It retains evenness and the box, and velocity translations
commute with the phase convolution. Thus it preserves the FULL
forward action. Jensen gives the contraction with the same mark
weight; no truncated moment substitutes for the constraint.

For the Gaussian inequality, the minimizer at one parameter is only
propagated as a feasible competitor. The perspective heat identity
is exact, and its weak-gradient lower semicontinuity at zero gives
the right upper derivative bound on the minimized value. A bounded
monotone function's total drop dominates the integral of its almost
everywhere derivative, giving FQM9. Positive Gaussian densities allow
a common Lebesgue-times-nu null-set convention, and the countable
constraints plus uniqueness give the measurable minimizer map as
stated. There is no derivative of a chosen optimizer in this proof.

I recomputed the full binary current. Its cross term after even
pairing is the conditional coefficient covariance times delta_w^2 b;
the remaining term is the complete negative square with the observed
mean row. In particular the uncolored action alone cannot be used
to identify its colored action.

For the periodic witness, (1-cos u)/u^2 decreases on the two specified
positive annuli. This gives M_D<0 while psi_D(1)=0. The total
forward action is exactly zero at the chosen frequency, so the
uncolored quotient and its dissipation vanish for EVERY fixed finite
positive mark weight. The finite-rate perturbation construction
realizes a genuine stationary torus law and does not assert a kinetic
Euclidean realization.

The low and high Fourier coefficients of the colored action are
respectively -k_0 c_sigma a-delta s_1 b_*/2 and
-k_0 c_sigma N^sigma b_*-delta s_N a/2. Orthogonality with the copied
posterior leaves exactly FQM20. The chosen a makes the low term
positive of order ell^(2sigma-4), and the high term is exponentially
small. The full negative jump contribution has therefore been
retained in the positive-current conclusion.

If both copied colored actions had one common nonnegative receiving
row, duality and the Markov product identity would force their
current to be nonpositive. The strictly positive Fourier current
therefore proves infeasibility, even without the structural upper
and lower bounds. Separate rows restore feasibility, but Young's
inequality then requires the unweighted stable mark action in FQM25,
which is not bounded by a general fixed finite mark-weight potential.

Finally, the normalized small-mark covariance has positive mass in
each shrinking outer half-annulus while any fixed finite Pi has
vanishing mass there. The note uses this only as a failure of a
measure-comparison embedding, not as an additional counterexample
for constrained minimizers. It keeps physical realization, original
profiles, native source budgets and all target requirements separate.
No unrestricted regularity or native failure is claimed.
