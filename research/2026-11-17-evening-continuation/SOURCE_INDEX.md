# Evening continuation: frozen source and review index

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
Target v1 remains UNRESOLVED. CHECKED means scoped independent written review,
not formal verification or a complete target proof. Exact current bytes below.

| Claim | Proof and Git blob | Review and Git blob | Status and boundary |
|---|---|---|---|
| CER28 v2 | [receiving_continuous_threshold_exit_domination.md](notes/receiving_continuous_threshold_exit_domination.md)<br>`dcda0c75f8512eb971da623f66c1991f7c859f76` | [root_audit_continuous_threshold_exits.md](audits/root_audit_continuous_threshold_exits.md)<br>`0a3cf6029f468403e43862671eb2816b9d5d95da` | CHECKED auxiliary continuous-threshold theorem; native bound is only C Delta/delta. |
| LLS28 v2 | [receiving_live_label_gaussian_source_payment.md](notes/receiving_live_label_gaussian_source_payment.md)<br>`12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0` | [product_audit_live_label_source_and_near_bit_interpolation.md](audits/product_audit_live_label_source_and_near_bit_interpolation.md)<br>`6cc80b2d41d58fde45480767b6ec3557e9f7ea33` | CHECKED same-law live-label source; bounded-gradient scope and all original-prior conditions retained. |
| NFI28 v1 | [receiving_near_bit_first_difference_interpolation.md](notes/receiving_near_bit_first_difference_interpolation.md)<br>`040f8c6b715545b29c935fd4468f87581242210e` | [product_audit_live_label_source_and_near_bit_interpolation.md](audits/product_audit_live_label_source_and_near_bit_interpolation.md)<br>`6cc80b2d41d58fde45480767b6ec3557e9f7ea33` | CHECKED even-row near-bit interpolation; not a first-record gray-exit estimate. |
| PBC28 v1 | [product_power_bilinear_current_and_normalization.md](notes/product_power_bilinear_current_and_normalization.md)<br>`e14c11bf41e3bdccf77e6f417ed809678e1ff24b` | [root_audit_power_bilinear_current.md](audits/root_audit_power_bilinear_current.md)<br>`d437aa38fd58d5b3daab7abaf7b2694cf5782bbe` | CHECKED exact symmetric-power/bilinear identities and normalization obstruction. |
| WFD28 v1 | [product_weighted_finite_mark_sublinear_current.md](notes/product_weighted_finite_mark_sublinear_current.md)<br>`545381dd1254d0f655763ce4c9d4eab0ecba59da` | [material_audit_weighted_finite_mark_sublinear_current.md](audits/material_audit_weighted_finite_mark_sublinear_current.md)<br>`7bdc72fac7f6d480c1b147caace746ce9b6652cb` | CHECKED auxiliary weighted aligned defect; common-flow alignment remains open. |
| PPC28 v2 | [material_pair_projection_and_true_receiver_covariance_faces.md](notes/material_pair_projection_and_true_receiver_covariance_faces.md)<br>`2ce04819c04e7dab2f83db2c6bf3e5ba58100f9c` | [receiving_audit_pair_projection_faces.md](audits/receiving_audit_pair_projection_faces.md)<br>`773945ba18b79c0533c22a147a3266638bd42356` | CHECKED actual pair concentration and normalized covariance faces; original normalization and independent-copy scopes retained. |
| OGQ28 v2 | [root_observed_generator_logarithmic_mark_partition.md](notes/root_observed_generator_logarithmic_mark_partition.md)<br>`145d6b46de510e0bc0c8dd5dad341936d9149aab` | [product_audit_observed_generator_logarithmic_partition.md](audits/product_audit_observed_generator_logarithmic_partition.md)<br>`47b3292f308508faff872d4fd2238e82433a5302` | CHECKED observed-generator approximation; actual law unchanged and signed residual retained; selected/maximal widths distinguished. |

## Corrections, provenance and computations

CER v1 and LLS v1 are preserved under versions/. PPC v1 is likewise preserved.
PPC v2 corrects the invalid transfer of a TV/Besov translation modulus under
mere one-sided measure domination. Positive small-ball, interval, negative-moment
and Lp bounds transfer; translation regularity does not.

WFD explicitly builds on SLP/FJL rather than claiming their sublinear mechanism
as new. Its new bounds pay the fixed spatial-weight correction, sharpen the
symmetric exponent, and combine the native fine face with original-color copies.

[Exact symbolic check](outputs/product_power_and_edge_identity.json) is generated
by [the executed script](experiments/product_power_and_edge_identity.py).
It verifies algebraic identities only; written audits check analytic scopes.

Inherited load-bearing sources and their matching hashes are cited inside each
proof. The [morning index](../2026-11-17-morning-continuation/SOURCE_INDEX.md)
locates CPB/SGC/SFF/PAV/MHD/TCH and the preserved earlier frontier.
