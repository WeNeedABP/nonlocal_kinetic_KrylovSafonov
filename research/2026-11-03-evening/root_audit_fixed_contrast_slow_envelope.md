# Independent reconstruction of the fixed-contrast slow-envelope obstruction

Date: 3 November 2026. Reviewer: `/root`, separate from `/root/counterexample`.

CANDIDATE_VERSION: `counter_fixed_contrast_slow_envelope_obstruction.md`, Git blob `cfe443e9e964df41b1672156dcfdd486286c3764`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The reviewer read FSO1--6 completely and independently reconstructed the rescaled increment inequality, beta integral, and essential-norm passage. This is written mathematical review, not formal verification.

VERDICT: NO_GAP_FOUND in the stated profile-template scope.

## Reconstruction

At the sine-peak scales, the complete velocity increment divided by b(r) is B_r(y) chi_v(ry) cos(log(sqrt(1+|y|^2)))-1+C_b(phi(y)-1). Subtracting the amplitude-one increment gives (B_r chi_v-1) cos(tau). For nonnegative cosine this is at most R_y^p-1. For negative cosine on the cutoff-one set it is nonpositive; on the remaining set its positive part is at most one. The resulting negative base increment and nonnegative error can therefore be multiplied separately by lambda and Lambda, respectively. The row need not be continuous. Evenness permits the extremal formulation needed below.

The beta integral follows by integration by parts with vanishing boundaries, then u=t^2. Its parameters are 1-sigma/2 and (sigma-p)/2, both positive. Strict monotonicity follows pointwise in p, and its divergence as p approaches sigma follows from the large-radius tail. D is finite because the phase part is O(|y|^4), the smooth maximum bump contributes O(|y|^2), and sigma<2; it is strictly positive on an annulus even when C_b=0.

The essential forcing norm is not inferred from one evaluation of a measurable row. For each fixed r, the full upper extremal of the smooth compactly supported profile is continuous near the evaluation point: its small-mark part is uniformly dominated by a local second derivative times |w|^2, while its large-mark part uses the bounded full profile. Transport is continuous and zero at the center. The strict negative upper-extremal bound hence persists on an open phase neighborhood. Every admissible row lies below this same extremal there, yielding a positive-measure lower bound on h. The neighborhood may shrink with r; this is sufficient for an essential supremum.

For a fixed slowly varying b, the logarithmic-slope condition gives b(r)>=c_p r^p at every fixed p>0 on a sufficiently small core. The remaining physical receiving marks are separated from zero and have uniformly bounded full-profile integral. Their rescaled contribution is O(r^sigma/b(r)), which tends to zero for p<sigma. Taking p below the positive threshold establishes forcing growth. The normalized two-anchor difference is only an upper estimate for those particular pairs and is correctly described as such.

## Scope checked and not checked

Checked: all dimensions d>=1 and stable orders 0<sigma<2; arbitrary fixed ellipticity contrast; full receiving and departure values; fixed smooth cutoffs and bump; either the quantitative ratio bound or the stated fixed slowly varying amplitude; classical profiles and essential forcing norm; the explicit sufficient slope threshold and tested-pair normalization.

Not checked or claimed: general changing angular profiles, arbitrary scale-dependent amplitudes without a uniform slope premise, the optimal kinetic Hölder exponent, or a proof/refutation of the unrestricted target. In particular the result does not turn a limitation of this construction into a positive theorem for all kernels.

MOST_FRAGILE_STEP_RECONSTRUCTED: the passage from a single strict generator bound to the essential L-infinity forcing cost for arbitrary measurable rows, through the continuous upper extremal.

SOURCE_AND_HYPOTHESIS_CHECKS: the proof above is elementary and self-contained once FSO's profile is fixed. The complete target in launch_message.txt is unchanged. The prior KRL construction is used only to identify the attempted template, not as an uninspected theorem premise.

