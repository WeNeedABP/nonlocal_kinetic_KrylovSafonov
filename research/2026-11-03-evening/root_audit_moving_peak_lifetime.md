# Independent reconstruction of the moving-peak lifetime inequality

Date: 3 November 2026. Reviewer: `/root`, separate from the author.

CANDIDATE_VERSION: `counter_moving_peak_lifetime.md`, Git blob `e9780e30022fa1446a20156b1099326737148b07`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete source inspection and independent reconstruction of MPL1--5, following the separate root audit of the reused FSO increment estimate. Written mathematical review, not formal verification.

VERDICT: NO_GAP_FOUND in the stated classical-template scope.

MOST_FRAGILE_STEP_RECONSTRUCTED: the moving center is a null spacetime set, so one cannot evaluate an essential source bound there directly. The continuous extremal expression partial_t f+v.grad_x f-M^+f is pointwise at most h and hence at most its essential bound everywhere. This supplies the center inequality independently of any representative of the measurable row or source.

The sine change is bounded by min(tau,2)<=2 min(|y|^2,1). The bump assumption and C_b c_phi>=4 give the asserted negative deficit uniformly over phase. Its integral is exactly 2|S^(d-1)|[(2-sigma)^(-1)+sigma^(-1)]. Amplitude and cutoff errors have the same signs as in FSO, and the two quarter-margin choices leave half the original negative generator bound.

Both phase gradients of the full profile vanish at its center. Therefore the chain rule along arbitrary center motion yields A'=partial_t f there, while transport vanishes. Moving r, theta, or the amplitude normalization is already included in A' and cannot be counted as a separate favorable term. Since C_b+sin(theta)>0 and at most C_b+1, the sign of the damping inequality is correct. Ordinary integration with the positive integrating factor proves MPL10, and r<=r_* yields MPL11.

SCOPE_CHECKED_AND_NOT_CHECKED: checked arbitrary fixed dimension, order and contrast under the displayed fixed-bump, uniform-ratio and small-radius assumptions; complete velocity receiving/departure values; arbitrary C1 center/phase/scale motion; essential forcing norm; integrated lifetime and fixed-scale normalized amplitude. Not checked or asserted are a duration estimate for arbitrarily fast shrinking scales, transport-active fronts, or any uniform theorem for all solutions of the target. The absence of those claims is essential.

SOURCE_AND_HYPOTHESIS_CHECKS: FSO's beta integral and full receiver estimate were previously independently reconstructed at the exact recorded source. No external theorem or homogeneous-degree theorem is needed for MPL8--11. The ordinary velocity-only interpretation in MPL5 is correct because the entire center velocity section has zero spatial gradient; it supplies no unrestricted kinetic conclusion.

