# Independent audit of endpoint-conditioned rank enclosures

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Reviewed source: `quantile_rank_endpoint_enclosure_20261026b.md`, frozen
blob `e303f7db097ea84c6f3f3826125f8744a903f958`.
Result: **NO_GAP_FOUND** for QRE1--2 as upper-bound statements. No
floating numerical output or global contraction is certified here.

The reviewer independently reconstructed the forward and backward
variation-of-constants intervals for B'=c-B, c in [ell,u]. For a
fixed intermediate value, the forward condition provides a starting
point in I and a constant first-stage control; the backward condition
provides an endpoint in I' and a constant second-stage control. Their
concatenation proves the asserted exact intermediate reachable set.
At s=0 or s=Delta the zero-length segment imposes only membership in
the corresponding endpoint cell, so these endpoint cases also hold.

Because I is a subinterval of [ell,u], both endpoints of F_s(I) move
outward as s increases. Before intersection with [ell,u], the endpoints
of G_s(I') move inward as s increases. Therefore F_(s1)(I) intersect
G_(s0)(I') intersect [ell,u] contains every intermediate state on the
whole subinterval [s0,s1]. It is a subset of F_Delta(I), as claimed.
Empty intersections can exclude an edge; a nonempty intersection need
not establish simultaneous feasibility for all independent choices,
which the source correctly does not assert.

Mapping positive intervals by the decreasing power B^(-1/sigma)
reverses their endpoints. Multiplication by the decreasing radial
range gives valid positive mark intervals. QRC3.2 bounds the signed
cost throughout each subinterval, and multiplying by its exact positive
dq mass preserves the inequality even for a negative upper bound.

For the recursion, each genuine path has one actual destination cell.
Its current stage and inductively bounded continuation are bounded by
the corresponding edge expression. Maximizing over edges is thus an
upper bound. Taking the minimum with a source-only stage upper bound
is valid for each edge. An induction gives that this capped recursion
is no larger than the original source-only recursion. Subdividing only
stage enclosures introduces no extra state transitions.

The source correctly retains state-cell relaxation and arithmetic
enclosure as separate obligations. Its construction improves an upper
bound scheme; it does not by itself prove a strict improvement in any
particular numerical example.
