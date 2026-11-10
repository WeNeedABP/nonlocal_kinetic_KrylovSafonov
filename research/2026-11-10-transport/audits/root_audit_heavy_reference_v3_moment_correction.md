# Audit supplement: HSR v3's pure-recent moment correction

Date: 2026-11-10 UTC. Reviewer: /root.
Verdict: **NO_GAP_FOUND for the v3 correction and unchanged HSR theorem.**

Current source:
../notes/fixed_heavy_student_reference_motion_on_natural_ballistic_mixture.md,
Git blob 567965fefe21992a33a67d75b224e5c9947b5f0b.

The full HSR v2 theorem and proof were independently reconstructed in
root_audit_fixed_heavy_reference_motion.md, blob
0e8c4ff1f62b1d3d01ced4dbc63e29ea9f3fc51e, against exact v2 source
ac8b718cba3b10c30a065b11cb26356039796d72. That v2 is preserved in
../versions/fixed_heavy_student_reference_motion_on_natural_ballistic_mixture_v2.md.

The only substantive textual correction in v3 is the Section 2 caution
about the pure recent population. The earlier count-Holder proof gave
the stated strict-sub-m moment for Xi_h; it did not exploit the exact
reset renewal for nu_h. RPM now proves, on the very same genuine
product-reset law, that nu_h has an h-uniform endpoint m moment.
The source's earlier wording that it "need not have" an h-uniform
p_0 moment was too strong in this exact setting and has been removed.

Exact new evidence:
RPM, exact_reset_renewal_endpoint_moments_and_full_relative_reference_clock.md,
b4ec2916f74605a35d41ff1d3cc23f49b0e21719, with matching independent
audit 1c29d000b7dab8b47cc93179ed5bb3ae35f5542b. The root also read
RPM in full: its renewal coefficients are nonnegative and sum to one,
every actual reset has the same product receiver, and endpoint-g
cancellation gives the required uniform m moment on each descendant.
Its independent count proof keeps the correct old and transformed
intensities.

All HSR displayed estimates, the fixed birth restriction, its distinct
beta_b and beta exponents, the additive full-tail bound, and its
homogeneous reference derivative remain unchanged. The v3 version
record adds the exact RPM source/audit pair and preserves both earlier
source versions. The current homogeneous theorem is therefore covered
by the original full audit plus this exact correction supplement.

RPM's stronger full relative reference clock is separately audited;
neither it nor this supplement estimates the heterogeneous current
or establishes the target.
