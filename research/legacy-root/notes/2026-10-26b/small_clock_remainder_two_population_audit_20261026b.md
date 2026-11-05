# Audit of the two-population small-clock remainder obstruction

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `small_clock_remainder_two_population_obstruction_20261026b.md`,
`3afbef2aa833cadad2df1843696c75984ec7eb17`.
Verdict: **NO_GAP_FOUND in SCR1--7's deterministic finite-clock scope**.

The reviewer read the entire source and reconstructed its argument against
NKO, `noise_clock_krylov_obstruction_20261026.md`, frozen
`a11e03aabbe8119973e7d500b12ec22d6553d79f`.

* The sign in the amplification is correct: if
  `Q=p(1-e eta cos(nv))`, its leading second derivative contributes
  `+e eta n^2 p cos(nv)`; integrating for `n^-2` gives the desired
  `1+e eta cos` multiplier. The phase `cos(n(a-v))` has the same
  second-derivative sign. Relative derivative errors can simultaneously
  be made small for both finite smooth positive branch densities.
  Requiring each duration at most `epsilon_N 2^-j` makes their total
  arbitrarily small without changing ellipticity.

* The common lacunarity excludes all nonzero frequency relations needed
  for first and second moments, including phase-shifted cosines.
  Under the negative product the statistic has mean `-eta N/2`; under
  the positive shifted product, `Z_N(a-V)` has mean `+eta N/2`.
  Each variance is `N(1/2-eta^2/4)`, bounded by `N/2`. The resulting
  opposite-sign failure bounds are `O(1/N)`.

* The first Gaussian's wrapped density is bounded ABOVE by a constant
  times uniform. Positivity of each fixed branch transition therefore
  bounds its actual terminal density above by a constant times the
  corresponding Riesz product. This makes the failure probability
  `O(1/N)`, not merely a fixed positive success probability. No small
  Gaussian period or changed initial velocity law is required.

* For each finite N, stage-aligned Euler approximation is legitimate:
  the coefficients are bounded and globally Lipschitz in velocity on
  every finite stage, with a finite time modulus. Ito isometry and
  Gronwall give strong mean-square convergence. The approximation need
  not be uniform in N. Its frozen linear slopes retain the same bounds,
  and refining the mesh does not increase total q.

* The spatial cutoffs have disjoint supports, so the common coefficient
  is a convex combination of admissible branch coefficients and one.
  Its velocity martingale has a uniform second moment. Only completed
  velocities enter physical transport, since physical time is flat
  inside Brownian intervals. Doob and a short enough physical cluster
  give both the zone-exit and position-error bounds. The same marks
  couple it exactly to the intended branch until that zone exit.

* After unit transport, `X=X_cluster-V_cluster`. Evenness of the cosine
  gives the negative branch statistic `Z_N(-V)=Z_N(V)`; the other start
  yields `Z_N(a-V)`. The displayed tolerance loses at most `eta N/64`,
  strictly less than the margin retained in SCR5.1.

* The spatial concentration sets are disjoint, so every common spatial
  submeasure has mass `O(1/N)`. Projection of any common phase or
  operational occupation submeasure proves the same upper bound.
  The final interval keeps X fixed. The first and final large blocks
  alone give the stated nondegenerate Gram; the remaining positive
  semidefinite contributions are uniformly bounded by their total q.

The scope distinction is essential. This disproves a deterministic-clock
overlap bound based only on two macroscopic intervals, their separation,
and small total remaining q. It neither supplies a bounded-source
solution color nor establishes a coefficient-uniform lower probability
for such clocks under the stable law. The subsequent actual-clock
realization in SFR explicitly has complexity-dependent positive
probabilities. No assertion about the exact Holder target follows.

Provenance: this was a shared-development review. The reviewer proposed
the frozen Euler route, the two spatial branch selection, and the upper
wrapped-density domination; the child author supplied the complete
two-branch construction. The reviewer then checked the written proof
and constants. This is not claimed as independent discovery.
