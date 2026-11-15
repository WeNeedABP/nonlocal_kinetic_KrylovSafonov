# Root audit of the finite affine prefix clocks

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND at the stated auxiliary scope**.

Full source reviewed:
`../notes/lag_finite_affine_prefix_clocks_and_their_mark_weighted_age_energy.md`,
Git blob `053c8ec9e3b01c190e8323e4d9f6542190c42ebe` (FAE v1).
The finite-horizon refinement was suggested by root; its proof and
the remaining operator bounds were reconstructed from the frozen note.
This is not an independent discovery claim for FAE1.

Normalize the affine frequency by R=|y|+|H|^(1/(1+sigma)) and set
s=bR^sigma. The disjoint-band curvature is bounded by the defining
R^sigma beta_B(R) times C(1+s)^2. The affine action has the uniform
lower bound c min(s,s^(1+sigma)). Integrating this fixed envelope
only to hR^sigma gives C min(1,hR^sigma); keeping its value gives
FAE2. R is the actual incoming effective frequency, so neither it
nor its associated (a,t)-slab can be replaced by a universal scalar
at subsequent transitions.

For the affine hazard lambda(b), differentiation of its survival
factor proves the exact column bound 1/c. The endpoint action
bound gives the row bound 1/(c c_e), including a zero row if
lambda(b)=0. Holder with the row measure, followed by the column
bound, yields c^(-p)c_e^(-(p-1)). The dependence on p tends to the
exact mass factor as p decreases to one, as asserted.

Since sum_(j,sign)A_Bj(eta)/2<=|eta|^sigma, the routing weights
have sum at most one. Both the unweighted pth-power inequality and
the single-split weighted identity follow pointwise. The explicit
first-age substitution gives L_n^(1-p), and iteration gives FAE7
for distinct word labels at each fixed output frequency and time.
No summation in the translated output variable is justified by this
calculation alone.

The partition countercheck is also valid: dividing one finite mark
set into J equal-measure subsets with identical phase preserves the
physical row and summed first coefficient, whereas every labelled
curvature is O(1/J). The summed pth-power norm tends to zero for
p>1. Thus the note correctly rejects recovering the physical output
from that labelled norm. The weighted one-step identity removes
this particular representation defect but supplies no missing
all-order common-output estimate. That obligation remains open.
