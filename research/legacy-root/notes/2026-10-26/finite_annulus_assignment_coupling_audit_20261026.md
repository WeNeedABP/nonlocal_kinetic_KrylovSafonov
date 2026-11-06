# Complete separate audit of finite-annulus assignment couplings

Reviewer: `/root/reset_translation`. Date: 2026-10-26.
Complete source reviewed: `finite_annulus_assignment_coupling_20261026.md`,
final frozen `76cf30db3215fea7745df9d76b7876bd8dc1a6c4`.

Verdict: **NO_GAP_FOUND in the stated finite-annulus scope.** The reviewer
did not author FAC. The parent requested the audit after the reviewer had
independently described the same next-action bin mechanism in the late
obligation map; that shared direction is disclosed. Every FAC1--3 formula
and its finite implementation/error claim was reconstructed. The sole
wording repair requested was to take the modulus on the compact closure
of E-E, since E itself is open; the final source includes it.

Each bin measure has mass m. Thus integration of
sum(P_ij/m) mu_i tensor mu_j over one coordinate gives exactly mu by
the row or column sums. The joint mass is M, not NM, and its relative
increment is w-z. The remaining common measure is nonnegative, while
both unmatched marginal densities remain even. Equal removed marginals
cancel the integrated coordinate-truncation terms exactly; the raw
finite-channel formula is therefore correct. No relative-truncation
drift is silently dropped.

The cell cost C_ij is a product probability average, so the exact
generator is m sum P_ij C_ij. The support graph of a doubly stochastic
matrix satisfies Hall's condition: any row subset has total mass equal
to its size and can send it only to neighboring columns of capacity one.
Subtracting the smallest entry on a perfect matching, then normalizing,
strictly reduces the positive support unless already a permutation.
This gives the stated finite convex decomposition and linear assignment
minimum. A permutation still retains the continuous product measures
inside the paired bins.

Within one cell, two possible differences w-z are at distance at most
2h. Consequently representative replacement changes every cell average
by at most omega(2h), and its total generator by at most M omega(2h).
The same error controls the two finite assignment optima. For an
arbitrary coupling, its cell masses divided by m form a doubly
stochastic matrix. Its conditional cell cost and the product cell cost
both lie in the same interval of width at most omega(2h), so their
difference is at most omega(2h), not twice that quantity. Summing gives
the claimed M omega(2h) approximation of all fixed-annulus couplings.

The scalar equal-mass interval construction has mesh tending to zero
because the fixed annular density is bounded above and below by positive
constants. Its positive and negative components have equal mass, so
partitioning each into the same number of intervals gives common bin
mass. In higher dimension the theorem explicitly assumes an equal-mass
partition with the stated diameter; no unproved mesh construction is
used in that assertion.

For a continuous test, each finite cell cost is continuous in the state
locally by finite-measure dominated convergence. Deterministic tie
breaking among finitely many permutations gives a measurable policy.
Removing the fixed finite annular common measure from the additive SCI
baseline and interlacing the finite proposals preserves the original
marginals. The additional common residual is finite in the SCI setting.
No arbitrary raw infinite-rate coupling existence is inferred.

The note correctly leaves transport, unmatched kernels, small and large
increment tails, angular errors, positive exponents, exits, and the target
PDE comparison to subsequent work. This is an exact next-action coupling
construction and approximation statement, not a global contraction or
Holder theorem. No repair remains.
