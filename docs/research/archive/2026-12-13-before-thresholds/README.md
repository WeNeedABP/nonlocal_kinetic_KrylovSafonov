# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · The uniform estimate fails across s = 1/2.**
For every compact interval inside **0 < s < 3/4**, the failure holds
throughout that interval in all sufficiently large dimensions and at
all sufficiently large ellipticity ratios. Both thresholds can be
chosen once for the interval. See the [new proof](research/2026-12-13-order-transition/proof/order_transition.pdf),
[LaTeX source](research/2026-12-13-order-transition/proof/order_transition.tex)
and [order-set consequences](research/2026-12-13-order-transition/notes/order_set.md).

The [original problem](docs/research/TARGET.md) asks for an interior
Euclidean Hölder bound for bounded classical solutions with measurable
increment-even stable velocity kernels. The [checkpoint](checkpoint.md)
preserves the verbatim target. The [summary](SUMMARY.md) and
[13 December index](research/2026-12-13-order-transition/SOURCE_INDEX.md) track source versions.

## What the examples show

Take the interval [1/4, 2/3]. At a single fixed dimension and pair of
bounds, each order in the interval admits a sequence of classical
solutions between zero and one with zero source. Values differ by at
least 1/2 at equal interior times and velocities as spatial separation
tends to zero. Even a uniform modulus fails. The kernel at each stage
retains its full velocity exterior and evenness at every sender.

The [11 December proof](research/2026-12-11-kinetic-continuation/proof/counterexample.pdf)
gave a specific example in dimension 64 at s = 1/20000. The new proof
moves the position targets with the velocity lattice. Trajectories on
both targets stay on them in free flight, reducing the expected cost
of repeated corrections. Sections 4–5 control the squared disturbances
at all relevant scales. Sections 6–7 recover the labels and realize
the gap for one classical equation per stage. See the
[review record](research/2026-12-13-order-transition/audits/author_review.md).

## What remains open

For each fixed tuple the earlier proofs give the estimate
[near zero](research/2026-12-11-kinetic-continuation/notes/positive_pair_duhamel_linear_sector.md)
and [near one](research/legacy-root/notes/2026-10-26b/near_local_exact_target_corollary_20261026b.md).
Together these results give at least two distinct boundary points for
the parameters above. Their locations and the shape of the failure set
remain unknown. Neither endpoint belongs to the original problem.

The new proof needs P/2 < a < min(P, 2P − 1), with P = 1/(2s).
At s = 3/4 the interval closes. The next test is to reduce the cost of
recovering long jumps or to improve the square bound for repeated pulses.
The [alternative periodic reset argument](research/2026-12-13-order-transition/notes/periodic_resets.md)
encounters the same constraint. Earlier variational work still lacks a
time-dependent covariance estimate. Its partial estimates and the
older ledgers are historical resources outside the proof of Theorem 1.
