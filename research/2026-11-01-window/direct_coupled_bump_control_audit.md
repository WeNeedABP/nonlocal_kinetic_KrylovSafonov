# Audit of the coupled-envelope finite-refresh obstruction

Date: 2026-11-02. Auditor: `/root/direct_route`.
Exact source: `direct_coupled_bump_control_obstruction.md`, blob
`51a1351b82042e7fd63914e22200ba1cba50e6c4`.
Verdict: PASS, with the source's explicit relaxed-control scope.

At the source minimizing U/phi_i, the nonnegative residual equals U
on every disjoint receiving bump support. The uniform lower row bound,
the finite set of support distances, and integral U>=m_j integral phi_j
give CBO1. Increasing the diagonal coefficient to at least kappa(n-1)
indeed rewrites it as a finite-state refresh generator plus nonnegative
killing. The backward-infimum Hamiltonian and its forward reversed
center convention have the correct signs.

For the countertest, the center is piecewise constant between refreshes.
The focal coordinate X-(s-T)C has derivative exactly b there. The
nearest lattice target is within ell/2, and the displayed adapted
feedback reaches it within ell/(2r), then remains there until the next
refresh. At every new refresh the same construction restarts. Thus no
refresh in the final interval guarantees the stated exact terminal
lattice membership, uniformly in the history and initial state.
A counting process with predictable intensity at most lambda has
conditional no-refresh probability at least exp(-lambda Delta);
equivalently one may use a dominating rate-lambda Poisson clock.

The two lattice targets are disjoint, so their common mass is at most
the sum of the two off-lattice probabilities. The smooth cosine data
attain exactly the required opposite values on these two lattices.
Their separate inf-control values therefore satisfy CBO4 for the SAME
complementary initial function. Fixed killing only adds the stated
common survival factor.

The finite-state centers used by CBO1 are bounded, so the local spatial
buffer qualification is available on a short fixed horizon. No claim
of uniform localization for an unrelated unbounded center process is
needed. Most importantly, this model transports with C+b, not with its
refreshed center C itself. It also has finite refresh activity. The
countertest consequently blocks the relaxed HJB-to-reference-overlap
implication and makes no assertion against the actual drift-free
stable kinetic equation or its Holder target.
