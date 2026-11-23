# Independent audit of the same-law height hierarchy

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.

Current source reviewed in full:
`../notes/communication_same_law_height_hierarchy_and_euler_derivative.md`,
exact **c78a6b5ad72edea5f4c4c2cd442a5ff231d13eab**.

Verdict: **NO_GAP_FOUND after the explicit H7 reserve correction**.

## 1. Same actual source and the repaired receiving reserve

Every lower weight is a smooth convex decreasing function of the
ORIGINAL largest cap f_i, on the SAME DCC law. For k>=4 the power
through f_i=L is classical to the order required. At inactive
sources its full receiving source is favorable. Thus H4 does not
invoke a generator of the nonsmooth minimum by itself.

I independently reconstructed H5 and H6. In the predecessor
1ca563ee, retaining the exact truncated FPC reserve while retaining
q times the whole over-level receiver would spend the original
paired reserve twice. The current source corrects this:

 q(A+B)+delta|A+B|>=qA+delta|A|+(q-delta)B,  B>=0.

Since delta<=a<=q, the remaining over-level gain is nonnegative.
If the truncated reserve is dropped, qB is available instead.
The source now states both alternatives explicitly and keeps all
actual overshoots. This is the only mathematical repair requested
during this audit.

## 2. Source, Euler derivative and tail

The conditional interpolation for u^(k-1) is exactly the FPC/VPC
one, so both source bounds in H9 have the stated constants and
carrier. Differentiating w=(1-f/L)_+^k with respect to log L gives
k f u^(k-1)/L=b w. Its product is continuous through the cutoff.
The entropy chain rule therefore gives H11 with the ACTUAL
Gaussian Euler backprojection, with no different row or prior.

The inequality b>=h follows from exp(ell)-1>=ell and k>=k-1.
H13 is ordinary positivity under the exact Euler-weighted measure.
The possible singularity of b near u=0 is damped by the same power;
it is not replaced by an unweighted gray occupation.

The scalar outer floor -1-b, paired with the original upper row
and finite stable tail rate, yields H14 exactly. The two colored
Euler masses sum to 2pE. The outer estimate is not used at zero
marks, where it would diverge.

## 3. Height boundary and scope

Integration by parts in L gives H15 with the displayed PLUS
r-weighted integral and the adverse upper-level boundary when
used to pay a negative headroom derivative. The note correctly
retains both. It does not claim that increasing L indefinitely is
legal or compatible with a native terminal fine face.

The same-law hierarchy and exact level derivative are useful new
resources, while the small-mark and simultaneous height/age
comparison remain open. I had independently sent the root the
same elementary level derivative during this work; the complete
source/overshoot hierarchy and outer-tail formulation were the
author's construction and were reconstructed here.

