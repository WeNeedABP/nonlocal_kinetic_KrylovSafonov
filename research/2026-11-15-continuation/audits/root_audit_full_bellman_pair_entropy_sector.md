# Root audit of the full Bellman-pair entropy sector

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND**.

Complete frozen source:
`../notes/spatial_full_bellman_pair_entropy_and_linear_logarithmic_sector.md`,
Git blob `1ac81b413e41d63945a4085f73d8ab642060fa73` (BPE v1).
The reviewer suggested exploiting the normalized NGE pair; the author
then derived the different unnormalized construction reviewed here.
This provenance is retained rather than presenting the entire project
as an independent rediscovery.

## Checked identities and bounds

The sum of the two regularized scalar negative entropies is convex on
the triangle `0<=P_i<=1`, `P_0+P_1>=1`. Its maximum is at a bit
vertex. Both derivatives are nonpositive, so both actual continuous
loss measures have favorable signs. The complete jump chain rule and
Fatou therefore give the unregularized entropy budget BPE2. Its right
side is `G-sum P_i log P_i`, bounded by
`P_I log(e^2/P_I)` because `G<=P_I` and the other coordinate is at
least `1-P_I`. Jensen on the literal source measure proves BPE3.
This argument does not need a density for the loss or a quotient drift.

For scalar generalized entropy, adding the same positive constant to
both arguments has derivative `log r+1-r<=0`. Homogeneity yields
`d(eta+k a|eta+k b)<=k d(a|b)`, including the extended zero cases.
The actual and shifted rows share the identical receiving ground
factor, so their bounded original-row ratio transfers the complete
native entropy to BPE6. No incoming posterior distribution occurs in
this step.

The clipped native pair has total mass `1+kG`, not one. The proof
correctly uses `sum d(p_i|h_i)` and retains this discrepancy. Its
native derivatives are `log(p_i/h_i)`, bounded by `L_eta`, and its
joint Bregman remainder is exactly the nonnegative expression BPE8.
The sector chain rule cancels the full signed-row Bregman term and
leaves the positive original `q_e` coefficient. The remaining two
native drifts and two singular loss measures cost `C_R L_eta d` by
EGB. The harmonic-coordinate score is never assigned that bound.

The native pair differs from the clipped own-bit vector in total
coordinate distance at most `2kP_I`. The source and terminal
comparisons thus use precisely the same Bernoulli bit endpoints and
the same GSL kernel as before. They have no constant mass-error term.
The terminal harmonic error uses the full bounded-ground likelihood
and original complete velocity-smoothing face; occupations are not
identified.

Expansion of the generalized divergence gives, without equal masses,

    B_D=sum_i[d(p_i'|p_i)+p_i Psi(h_i'/h_i)
                         -(p_i'-p_i)log(h_i'/h_i)].

The previously checked scalar NHC inequality and BPE6 bound the
cross term by a strict fraction of the harmonic relative jump cost
plus `C(1+L_eta)d log(e^2M/d)`. This verifies BPE17--19 and the
legal range `log(1/eta)~alpha^(-p)` for every fixed `p<1`, after
the prescribed fixed-alpha native limit. There is no remaining
square of `L_eta` in this estimate.

Finally the three-coordinate perspective calculation is exactly the
NPP algebra with two bounded native scores. Scalar convexity gives
`d(p_0|h)>=|p_0-h|^2/2`, which combines with the immutable-label
projection lemma to give BPE21. The actual paired sender/receiver
refit is retained as one grouped expression. Raw entropy BPE6 is
not asserted to contract through the changed receiving conditional
prior, nor is its raw dissipation added to the output dissipation.

## Verdict and remaining obligation

The native entropy improvement and all displayed interfaces are
valid at their stated scope. BPE22 remains an explicit unproved
strict-absorption condition for the actual signed current and
posterior refit. Neither this review nor the stronger legal logarithmic
scale supplies a complete target proof.
