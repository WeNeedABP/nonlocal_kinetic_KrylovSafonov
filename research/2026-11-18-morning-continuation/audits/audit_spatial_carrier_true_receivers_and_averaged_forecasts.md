# Review of the projected-source and decoder bounds in RFA29 v2

18 November 2026. Independent written review by /root/audit_geometry.

~~~text
CANDIDATE_VERSION: RFA29 v2, 73fde7a6148994fc3c8467a7f4e13db4e26e65d8
VERDICT: NO_GAP_FOUND
REVIEW_MODE_AND_ACTUAL_PROVENANCE: comparison of frozen sources and independent verification of the revised pairing
~~~

**SCOPE_CHECKED_AND_NOT_CHECKED.** I compared the [frozen v2 note](../notes/geometry_spatial_carrier_true_receivers_and_averaged_forecasts.md) with [v1](../notes/geometry_spatial_carrier_true_receivers_and_averaged_forecasts_v1.md), blob de2bea7f7df52b206ec93a50a4aa3ecf7dcd4dbd. The header and the first three sentences of section 4 are the only changes. The [full analytic review](audit_spatial_carrier_true_receivers_and_averaged_forecasts_v1.md), blob 25a79a1afffb6d4eda975044f3da8709735d4e8c, checks their identical shell, localization and full-mark calculations.

**MOST_FRAGILE_STEP_RECONSTRUCTED.** Fix the separated age slab \(b\le h\le2b\). For a smooth probability blur with finite \(\theta\)-moment, \(|1-\widehat k(\ell\xi)|\le C(\ell|\xi|)^\theta\) for \(0<\theta<\beta/2\le1/2\). Plancherel and the Sobolev estimate therefore give
\[
 \left|\int_{I\times[b,2b]\times\mathbb R^d}
       \Theta(s,h,x)\bigl(\rho_{s,h}-k_\ell*\rho_{s,h}\bigr)(x)\,dx\,dh\,ds\right|
    \le C\ell^\theta\|\Theta\|_{L^2(ds\,dh\,dx)} .
\]
In particular any bounded decoder restricted to fixed finite output volume belongs to this dual class. This is precisely the revised signed observable. The stronger mean-square samplewise increment of the same decoder is expressly outside the claim.

**SOURCE_AND_HYPOTHESIS_CHECKS.** The identity in age uses one unchanged spatial measure and one receiving multiplier fixed before the forecast age. For the linear-map estimate the reference continuation is the specified isotropic stable semigroup. The hypothesis \(\kappa<1/(1+\sigma)\) remains in force. **ISSUES.** The change resolves the v1 scope issue. The statement supplies neither temporal translation regularity of the multiplier nor a rough-row continuation estimate from arbitrary ordinary senders.
