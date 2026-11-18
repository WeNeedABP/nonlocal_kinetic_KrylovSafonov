# Review of the zero-contrast clarification in AFC29 v2

18 November 2026. Independent written review by /root/audit_geometry.

~~~text
CANDIDATE_VERSION: AFC29 v2, 3031883a79bebcd91a5f1016880314fa5a41afad
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: comparison of both frozen versions and reconstruction of the revised assertion
~~~

**SCOPE_CHECKED_AND_NOT_CHECKED.** I compared v2 with v1 (fae165fd714f52d8d4cb898bc92b0e88570ebd97, retained in commit 8056e3c). The only mathematical wording change concerns the initial law at zero contrast. The strict-contrast inequalities, compact-path cutoff argument and two explicit rows have exactly the bytes covered by the [full v1 audit](audit_all_order_focal_ball_exponents_and_contrast.md), blob 9dfb84e93069e4b517e0c5b0ab39954124c2b8a5. [Frozen v2 candidate](../notes/geometry_all_order_focal_ball_exponents_and_contrast.md)

**MOST_FRAGILE_STEP_RECONSTRUCTED.** When \(q\equiv m\), the compensated exponential character of the physical forecast with \(k(l)=T-l+u\) has deterministic characteristic exponent \(m b_{d,\sigma}|\xi|^\sigma\int_0^T k(l)^\sigma dl\). Its conditional initial translation is \(X_0+(T+u)V_0\). Taking expectations conditional on that phase gives precisely the translated and scaled isotropic stable density claimed in v2. Integrating over a random initial phase gives its mixture. This also follows for a larger original initial filtration by the same bounded conditional exponential martingale.

**SOURCE_AND_HYPOTHESIS_CHECKS.** The zero-contrast calculation uses the same source-wise increment evenness, full stable compensator, absence of continuous velocity martingale and zero symmetric-truncation drift as the candidate. **ISSUES.** The prior scope qualification is resolved. The stable density statement here concerns the unweighted forecast, and the unrestricted PDE target remains open.
