# Audit of the alternative scalar flatness maximum proof

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `scalar_flatness_doubled_maximum_proof_20261026b.md`,
`e3e5c849177c59fec7a4d9a92aea23062f129b68`.
Verdict: **NO_GAP_FOUND in DFM1--4's stated scalar spatial proof**.

The conclusion is already established in CR1--6,
`compactness_rigidity_20261025.md`, frozen
`628bba883f666f40e5646874a589cdd99139be3c`. This review checks the new
proof of that existing spatial statement, not a new target theorem.

The reviewer read DFM in full. The candidate value exceeds epsilon by
two uses of same-fiber flatness. On the diagonal the value is at most
epsilon. The outer spatial boundary lies at distance at least 1/16 from
one candidate coordinate and therefore pays at least 4M; the initial
time boundary also pays 4M. Both are excluded since the raw difference
is at most 2M. Comparison with each velocity center confines its
maximizer to distance b/2, since A=4/b^2. This supplies a fixed symmetric
increment neighborhood and `v-w>=2a-b>=a`.

At the interior spatial maximum the displayed two derivatives have
the correct opposite signs for the localization terms. At the right
time endpoint, the left derivative of W is nonnegative, giving exactly
`f_t(t,x,v)-f_t(t,y,w)>=-B_t`; at an interior time equality holds.
The symmetric second difference at the velocity maximum is at most
`2A epsilon z^2`, and at the minimum it is at least its negative.
The even upper-stable kernel therefore contributes `C epsilon` locally,
while the bounded exterior tail contributes CM. These signs yield DFM3.2
and contradict any sufficiently large structural K.

The essential-norm passage in DFM2 is also sound under the stated
classical conventions: local symmetric second differences are continuous
and bounded by a compact Hessian bound times z^2, whose stable integral
is finite for sigma<2. Good source fibers provide a uniform essential
tail bound. Passing along full-measure source points gives the same
one-sided contact inequalities everywhere without continuity of K.

Finally, differentiating `e=(x-y)/|x-y|` in the higher-dimensional
penalty gives exactly
`-2aA epsilon |P_(e-perp)(v-w)|^2/|x-y|` in the transport difference.
Its sign is adverse. The audit does not approve a higher-dimensional
extension or a replacement of uniform fiber flatness by an occupation
weighted energy assumption. The old CR temporal argument is cited by
DFM rather than reproved, and was not re-audited here.

Provenance: this was shared development. The reviewer supplied the
quadratic spatial and linear temporal localization and reconstructed
the resulting proof; the child author wrote the complete statement and
essential-norm interface. No blind independence is claimed.
