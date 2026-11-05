# Audit of the compact-contact obstruction for small correctors

CANDIDATE_VERSION: `lacunary_corrector_probe.md`, frozen Git blob `066b652a5a175d49a2aff64346d7c7f470287fbe`, read completely and hash-checked on 2026-10-24.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker mathematical review by `/root/theorem_interface/small_contrast_probe`, requested by the root. The reviewer read SUMMARY, the exact target and the complete research procedure earlier in this continuation, and independently reconstructed the complete compact-contact proof. The reviewer authored the distinct graph-norm obstruction in `small_contrast_probe.md`, but did not author LC1–LC2. This is a written separate-worker check with inherited context, not formal verification or blinded expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: LC1 and its LC2 consequence, in the explicit local C1(t,x)/C2(v) classical domain, with compact-continuous derivatives, bounded measurable exterior velocity values and essential solution/source norms. The kernel retains every arbitrary measurable dependence permitted by the target. The conclusion excludes a uniformly small correction to a fixed dominant spatial profile with a strictly signed derivative interval. It does not cover order-one nonseparable profiles or prove/refute the full target.

VERDICT: **NO_GAP_FOUND for LC1–LC2 at the frozen version.**

ISSUES: No material gap found. The derivative bounds of the actual correction enter only to justify continuity at the contact, not the constants in the final estimate. The essential-source repair is valid and avoids evaluating an arbitrary representative of h at the maximizing point.

## Compact contact and exact parameter dependence

The fixed phase interval I has a positive lower derivative bound c_F. For sufficiently large n the rescaled cell I/n, together with a fixed small transverse ball, lies inside the required spatial interior. The threshold n0 may depend on the endpoints of I and the fixed transverse radius, which is allowed in the theorem. The time interval is strictly interior. The velocity ball centered at `(1/4,0,...,0)` with radius less than 1/8 lies in B_(3/4), and every point in it has first velocity coordinate at least 1/8.

Since g=f-F(nx1) is continuous at all interior points, its essential uniform bound becomes a pointwise bound on the compact contact region. At the common center, all penalties vanish, so the penalized value is at least -epsilon. At any time, phase or transverse boundary, at least one penalty is at least one and all others are nonnegative, making the value at most -3epsilon. The same is true for all velocities outside the selected velocity ball, because P_v is one there. The maximizing point therefore lies strictly inside every cell and inside that velocity ball, even though the optimization was performed over the larger compact B_(3/4).

An additive touching constant does not affect any derivative or centered difference. At the contact, first derivatives of f and the touching function agree. Therefore

\[
 Tf=nv_1F'(nx_1)+4\varepsilon\bigl(P_t'
             +nv_1P_\theta'+v_\perp\cdot\nabla P_\perp\bigr).
\]

Choose epsilon0 so that `c_F-4 epsilon0 ||P_theta'||>=c_F/2`. This bracket is nonnegative, so using `v1>=1/8` has the correct inequality direction. The remaining fixed derivative terms cost at most C0 epsilon. This proves LC1.4 with coefficient c_F/16. No derivative or oscillation count of g occurs in this estimate.

## Nonlocal contact inequality and the exterior tail

Choose one r0 smaller than the fixed distance from the entire small velocity ball to the boundary of B_(3/4). For every increment of magnitude less than r0, both receiving velocities remain in the domain of the velocity maximization. Holding t and x fixed in the touching inequality and adding the plus/minus increments gives

\[
 \delta_w^2 f\leq4\varepsilon\delta_w^2P_v.
\]

The scalar map `r -> Lambda r_+ - lambda r_-` defining the upper extremal operator is increasing. Consequently the truncated upper extremal operator at the contact is bounded above by `4 epsilon M^+_< P_v`, which is at most C1 epsilon. The fixed Hessian bound of P_v gives a second-difference bound C|w|^2, integrable against the stable kernel precisely because sigma<2. This constant is independent of the Hessian of the actual solution.

For almost every (t,x) fiber, the essential bound on g holds at almost every receiving velocity. Every interior base velocity has the pointwise bound by continuity. Thus both receiving evaluations have magnitude at most epsilon for almost every increment, and the centered difference of f has magnitude at most 4epsilon: the velocity-independent F(nx1) cancels. Evenness of the original kernel expresses its tail contribution as one-half the centered-difference integral, giving the exact upper bound

\[
 2\Lambda\varepsilon\int_{|w|\geq r_0}|w|^{-d-\sigma}dw.
\]

This handles all exterior velocities and requires no continuity there. The tail measure is finite because r0 is fixed and sigma>0.

## Essential-source repair at the selected point

The equation, the essential bound on h, and the good time-space fibers yield LC1.5 almost everywhere in a neighborhood of the compact contact region. The local upper extremal operator in that display is continuous there. To see this, use a common Hessian bound on a slightly enlarged interior compact velocity region for small increments; the second-difference integrand is dominated by C|w|^2. At the remaining bounded increments, joint continuity and boundedness give dominated convergence. The kinetic derivative Tf is continuous by the stated classical domain.

Therefore the difference of the two continuous local terms satisfies the same constant upper bound everywhere, including the maximizing point. This is legitimate despite the possibility that the selected point belongs to an exceptional set for the representative h or for the exterior receiving data. No assertion that the actual process avoids that exceptional point is needed.

Combining the contact lower bound on Tf with this upper bound gives

\[
 \|h\|_\infty\geq(c_F/16)n-C\varepsilon.
\]

All constants come from the fixed geometric penalties, the derivative interval, d,s and the allowed ellipticity bounds. The actual compact Hessian bound of f was used only for continuity, and hence does not enter C. The epsilon=0 case follows by letting a positive admissible upper bound decrease to zero, or directly from the velocity-independent profile.

## LC2 and the exact limitation

The sign-selected lacunary example produces a large collision remainder relative to a reference graph norm. It does not by itself give a bounded-source target counterexample. LC1 shows that adding any correction of sufficiently small uniform amplitude to the fixed dominant wave F(nx1) cannot make the source uniformly bounded as n tends to infinity, regardless of how many scales, signs or base-variable dependencies the correction has. The contact is selected after the complete correction is formed, so shifting individual unfavorable phases does not evade the argument.

This does not exclude profiles with substantial velocity dependence or without a uniformly dominant spatial component. The candidate states these exclusions accurately. No external theorem is used in LC1–LC2 beyond elementary compact maximization, differentiation at an interior contact, Fubini and dominated convergence, all justified above.
