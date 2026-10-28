# Independent audit: planar stationary estimate in all velocity dimensions

Date: 2026-10-28. Auditor: `/root/label_rigidity`.
Frozen source: `planar_stationary_holder_all_velocity_dimensions.md`, blob
`ca515cb48068f2035f7e33d02cae35c98bcd2384`.
Conclusion: **NO_GAP_FOUND in PSH1--7 and their stated restricted scope.**

The auditor read the complete new note and complete inherited
`stationary_holder.md`, then reconstructed the changed dimensional steps.
The external parabolic input was checked afresh in the primary source:
Chang Lara--Davila, arXiv:1109.3247v2 (16 May 2012),
https://arxiv.org/pdf/1109.3247 , Section 2.3 and Theorem 5.1.

## PSA1. Crossing, hitting, and oscillation

The two vector marks are near +(1/8)e_1 and -(3/8)e_1. With backward
transport Q'=-V_1, the exact skeleton has Q_(3/8)=-1/32 and Q_1=5/64;
its velocity norm stays at most 1/4, so the stated interior margins exist.
Conditioning on the full independent large-proposal configuration leaves
the small driving measures independent Poisson measures. State-dependent
acceptance remains predictable in this initially enlarged filtration.
Vector Doob bounds and even finite-annulus cancellation therefore justify
the uniform positive crossing probability for each literal cutoff law.
No inference from conditioning on future accepted jumps is present.

For A in the small comparison cylinder, the velocity-fiber function h_A is
measurable, bounded by b_rho=|B_rho|, and integrates in q to |A|.
The scalar primitive chain rule yields the factor 2 in path occupation
because |Q'|<=1/2 and the full q interval is crossed. Stopping at the first
hit loses at most b_rho on a hit path. Before the stop, a receiver in A
is within increment distance less than one, giving landing intensity at
least lambda h_A(Q). Counting at most one such landing and compensating
gives exactly the denominator 1+lambda b_rho in the hitting constant.
The dimension enters through the fiber volume, not through a spatial
coarea statement in more than one dimension.

For G=chi(1-u), at comparison bases where chi=1 every receiving cutoff
only lowers G. Thus the collision inequality and the minimizing-kernel
sign in PSH4 are correct. Compact support inside the classical receiving
region makes the extremals continuous; the a.e. inequality becomes
pointwise. Replacing the minimizing kernel by lambda below zeta changes
the test generator by O(zeta^(2-sigma)). The actual cutoff process,
nonnegative terminal test, and first-hit estimate give the asserted
oscillation decrement. The test-dependent cutoff is removed before the
iteration and no rough-kernel existence theorem is silently invoked.

## PSA2. Grazing and non-grazing patching

At a grazing center v_* with first component zero, translating by v_*
leaves v_1 partial_q unchanged. Uniform interior radii are available for
|v_*|<=3/4. The kinetic scaling and nested interval argument therefore
apply at every such transverse velocity center. At a kth-scale point,
the q coordinate stays in every required earlier spatial box, so the
receiving tail envelope follows from nesting. In the clipping error,
polar integration changes |w|^(-d-sigma)dw into a structural factor times
r^(-1-sigma)dr. The displayed beta-smallness condition and induction are
therefore dimensionally correct.

Off grazing, the normalization uses b=|v_01| and the anchor
(0,v_02,...,v_0d). The exact chain rule is
U_tau=(v_01/v_1) r^sigma (v_1 f_q)/[(M+H)b^beta]. The multiplier is
positive on the comparison velocity ball even when v_01 is negative.
It preserves increment evenness and has structural lower and upper
bounds. Nearby receiving values have the grazing envelope; distant
receivers satisfy |y|>=c/b, which absorbs the otherwise large factor
b^(-beta) in the global supremum. The velocity cutoff leaves a uniformly
integrable tail error because beta<sigma.

The checked primary Theorem 5.1 applies in arbitrary dimension to the two
ordinary parabolic extremal inequalities, with local supremum, weighted
tail, and bounded source norms. Its even-kernel class contains the rescaled
ellipticity interval after enlarging its parameter. The cutoff supplies
the required weighted time continuity. No coefficient regularity is used.

Finally, the pairwise split uses the maximum of the two NORMAL speeds.
When distance is comparable to that speed, a grazing box centered at the
first point's transverse velocity contains both points. At smaller
distance the ordinary parabolic distance is bounded by a constant times
D_*/b. Taking beta no larger than the parabolic exponent gives the desired
small-amplitude estimate. The fixed-radius argument handles normal speeds
bounded away from zero. Thus the claimed structural estimate follows.

## PSA3. Scope

This is a complete restricted estimate for one active stationary position
coordinate with arbitrary velocity dimension and arbitrary measurable even
stable-comparable velocity kernels. It excludes planar stationary classical
counterexample sequences, including sequences without a controlled angular
interface trace. It does not establish the full time-dependent target or
the stationary problem with several active spatial coordinates.
