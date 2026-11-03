# Independent audit of the fixed-packet rapid-collapse estimate

Date: 3 November 2026. Reviewer: `/root`, separate from the author.

CANDIDATE_VERSION: `counter_moving_packet_scale_collapse.md`, Git blob `cf69199395ffc7d0daf3e386fec31f8149ac1a2d`.

VERDICT: NO_GAP_FOUND in the fixed nonzero compact shape and stated interior-geometry scope. This is not a structural theorem over all profile shapes.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Complete independent reconstruction of MPC1--6, including the affine-dilation independence lemma, all parameter identities, both high-amplitude entry cases, and the time-Hölder estimate through an arbitrarily small scale. Written review, not formal verification.

The functions F, its translation derivatives and q y.grad_y F+u.grad_u F are linearly independent for nonzero compact F. A purported relation gives a homogeneous scalar ODE along a complete affine-dilation orbit. Every nonfixed orbit leaves compact support in one direction and therefore carries zero F everywhere; continuity handles its sole fixed point. A pure translation has the same property. This proves finite evaluation invertibility without a hidden generic-shape assumption. Its inverse norm is explicitly allowed to depend on the fixed F.

The chain rule has coefficients (a'/a), (V-X')/r^q, -V'/r and -r'/r, and the remaining transport term is r^(-sigma)u.grad_y F. The complete stable change of receiving mark w=r z gives C_F Lambda a r^(-sigma), with the true compact exterior included. Inverting the evaluation system therefore bounds concentration speed as claimed. Continuous extrema extend the two inequalities from essential forcing almost everywhere to the selected moving points; no continuity of k or h is required.

At a global phase maximum all parameter-motion derivative terms vanish. Every receiving value is no larger, and a fixed velocity tail leaves the support entirely. The stable floor gives the strict amplitude loss -2k_* a r^(-sigma). Above the stated source threshold this and the parameter bound imply both logarithmic amplitude decay and the Lipschitz bound for r^sigma. The latter gives the elapsed-time logarithmic integral in MPC15. Independently integrating |(log r)'| gives MPC17, valid even when the scale is not monotone.

If the high-amplitude component reaches the initial face, the bounded data supply a(0)<=M. Otherwise its genuine entry face has a(s)=(H/k_*)r(s)^sigma. When r(s)>=r(t), decay pays the radius ratio; when r(s)<r(t), amplitude monotonicity alone is sufficient. Outside the high-amplitude set its defining source bound already gives the same power estimate. This covers rapid late collapse without assuming a fine scale persisted earlier.

The spatial Hölder interpolation uses the common bound a<=A r^beta and the full phase gradient C A r^(beta-q). For time increments, the equation gives |partial_t f|<=C A r^(beta-q)+H on the target phase region. If a very small scale occurs between the two times, the first and last such times have small profile amplitude; integrating only on the two end intervals avoids any unjustified integral through a rapidly collapsing middle scale. This establishes the full Euclidean beta/q estimate with the stated shape-dependent constants.

SCOPE_CHECKED_AND_NOT_CHECKED: checked any fixed C-infinity compact F with max F=1 (including sign-changing F), arbitrary positive C1 amplitude/scale and C1 centers, all stable orders and dimensions, arbitrary admissible measurable rows, full receiving tails, essential forcing and the stipulated evaluation-point geometry. Not checked or claimed are a shape-uniform condition number, varying/multiscale packet shapes, expanding rescaled tails, or arbitrary sums of packets.

MOST_FRAGILE_STEP_RECONSTRUCTED: the two distinct high-amplitude entry cases and the temporal first/last-small-scale argument. Together they close the late-scale-collapse loophole within exactly this finite-dimensional class.
