# Independent review of whole-remainder rank permutations

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidate read completely: `whole_remainder_rank_permutation_20261026b.md`
(RPA), Git `bbe27bedefc71c904113fb83c2c15141ff24bb2e`.
Verdict: **NO_GAP_FOUND in the stated auxiliary construction and bounds**.

Supporting arguments inspected: complete QSR
`rankwise_sign_selective_remainder_20261026b.md`, Git
`da3e30ce0d9651f399a613fee00776cc97ee330e`; complete WRC
`whole_remainder_quantile_coupling_20261026b.md`, Git
`314b50371926fdf36ef9c6ed9b05b916c880581d`; UBA1--4 in
`unequal_mass_barycentric_assignment_20261026b.md`, Git
`5cf78543179e875065751530753838728ce0c49c`; and CTM3 with its surrounding
scope in `coupling_transport.md`, Git
`d633eb81d6a314d4ffc8b60f00f6ecba7047d45b`.
This is a separate inherited-context reconstruction. The reviewer did
not design the rank permutation, its nonconvex example, or its proposed
numerical use. No numerical global sign certificate was audited here.

## Exact marginals and generator

For each rank pair, one central mark contributes +x_0(q) and the other
-x_0(q), each with measure dPi. Whatever the selected relative sign,
the second coordinate likewise has one +x_1(q') and one -x_1(q').
The two Lebesgue rank marginals therefore give exactly the two positive
and negative physical remainder marginals on the band. The total mass
is 2|B|, not an additional copy of the old same-rank mass. Central
symmetry cancels every finite compensated linear term. Combined with
the unchanged outside QSR construction, it preserves the original even
marginals and the symmetric/PV convention without a new drift.

The action of each central pair is exactly Delta_(x_0-e x_1)g(W).
Choosing its smaller synchronous/opposite-sign value gives RPA1.2 with
no missing factor two. Physical marks on the fixed rank band are bounded
above and bounded away from zero by the stable quantile inequalities.
Outside that band the established QSR local-C2 and beta<sigma growth
bounds give absolute integrability. The diagonal rank plan remains an
admissible competitor.

For unequal rank bins, each product block has first marginal
P_ij dq/m_i and second marginal P_ij dq'/m_j. The diagonal block has
the corresponding exact common rank rather than independent ranks.
The row and column constraints thus give precisely Lebesgue rank mass.
Its action is sum P_ij C_ij. The finite LP searches a SUBCLASS of all
rank plans, so its minimum is an upper bound for the unrestricted infimum,
as stated. Off-diagonal flows are a balanced finite circulation and can
be decomposed into directed cycles; subtracting their uses from the
initial diagonal never exceeds its available mass.

## Robust signed upper matrices

Every actual pair of quantiles lies in its stated rectangle. Therefore
C_ij<=U_ij entrywise, including negative entries. Multiplication by any
feasible nonnegative matrix preserves this direction, and choosing a
minimizer of U produces an actual admissible plan of cost at most min U.
This proves the uniform upper bound without exchanging a kernel supremum
and a plan infimum. Coherence discarded by the rectangular enlargement
may make the estimate loose, but cannot invalidate its upper direction.
The diagonal U entry is the exact existing same-rank triangular envelope.

Writing s=x+y,d=x-y gives exactly the interval D_s in RPA3.4. At fixed s
the sum alternative is constant, so maximizing min(Delta_d,Delta_s)
over d equals min(max_d Delta_d,Delta_s). Compactness and continuity
justify both maxima. No equal-radius restriction is imported into an
off-diagonal rectangle.

For the grid bound, the derivative of Delta_zg(W) is
g'(W+z)-g'(W-z), bounded by both 2||g'|| and 2||g''|| |z|. Both sum
and difference costs, and hence their minimum, are Lipschitz in the
l1 mark metric with the displayed bound. A nearest Cartesian grid point
is at l1 distance at most (h_x+h_y)/2, yielding RPA3.5. If a derivative
bound is infinite it supplies no finite certificate; the source separately
requires enclosed profile evaluations and arithmetic.

## Actual finite proposal construction

The inequality q_+<(a/sigma)eta^(-sigma) puts the whole modified rank
band strictly below BOTH physical cutoff masses. Consequently its actual
rank maps are unchanged by the SCI truncation. With band rate 2|B|,
sampling the block with probability P_ij/|B| and the central sign with
probability one half supplies exactly dPi on each central branch. The
outside proposal clock has rate 2(M-|B|), and both rates sum to the
previous dominating 2M. Null coordinates outside a cutoff mass preserve
the truncated marginal, just as in QSR.

The modification is exact on the band; all approximation remains in the
old small-mark ranks, with the same O(eta^(2-sigma)) generator error.
The common additive small noise restores the original SCI marginals.
For fixed cells the transport polytope has finitely many vertices, and
measurable cost entries plus deterministic vertex tie-breaking give a
measurable optimal policy. Intrinsically rescaled bands require the stated
localization/capping to retain a globally dominated finite proposal clock.

## Strict nonconvex gain and its limited meaning

For sigma=1 and identical actual kernels |w|^(-2), x_i(q)=1/q.
On [1,3] the same-rank difference is zero and the sum is at least 2/3,
where the chosen bounded smooth g vanishes; its action is zero. Swapping
[1,2] and [2,3] gives difference magnitude 1/[q(q+1)] in [1/6,1/2]
and sum at least 5/6. Hence the selected centered cost is exactly -2
throughout the rank band of length two, and its action is -4.

The positive profile 2+g can be smoothly continued to |v|^beta. Its
kinetically homogeneous extension is smooth off the joint origin because
near Y=0,V!=0 it is literally |V|^beta. All marks used in the example
stay in the unchanged inner profile, so the -4 gain persists. The actual
identical pair belongs to the allowed contrast-two class; it is not a
worst-kernel strict-gain proof.

CTM3 concerns convex costs on different asymmetric residual marginals,
so it does not exclude this nonconvex improvement. RPA supplies a new
admissible resource allocation for the whole unequal even remainder.
A globally negative kinetic generator, certified numerical enclosures,
the stopping/PDE bridge, and the full research target remain unresolved.
