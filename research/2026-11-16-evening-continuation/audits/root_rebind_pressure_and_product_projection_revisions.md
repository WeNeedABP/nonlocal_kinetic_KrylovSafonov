# Exact rebind of two reviewed minor revisions

Date: 2026-11-16 UTC. Reviewer: `/root`.

## BPA v2

Frozen v1: `a8eda3f32da694480ca8efe1026b265aac70f543`.
Current v2: `ab4a901b59b43e2b6a51d6d3433ecdd8a5466f4a`.
Independent review: `58bb6ba8916a57dabae6a81252530c78b07836ba`,
`fourier_audit_full_tail_bounded_coordinate_pressure_anomaly.md`.

Root read the complete v1 argument, the review, and the exact v1/v2
diff. The only mathematical-language change states correctly that both
the variance pi and transport covariance J are nonnegative, while the
coefficient in the pressure current is J and generally differs from pi.
No formula, hypothesis or estimate changed. The remaining edits are
version/provenance information. The independent NO_GAP_FOUND verdict
therefore applies to v2 in its stated full-tail auxiliary and conditional
whole-graph scope. No native singular-carrier localization is implied.

## PRA26 v2

Frozen v1: `2c03d3eb05def107765b3e4e00e99bf0ff0be097`.
Current v2: `c39f0b41e5cdef92b58a28e7cc2cdd0c39217514`.
Independent review: `root_audit_product_source_shear_averaging.md`.

Root read the complete v1 argument and exact v1/v2 diff. The revision
sets C_F>=1 by replacing the given Frostman constant by max(1,C_F),
as required by the low-frequency probability-mass bound. All projected
Sobolev estimates and the comb calibration remain unchanged with this
explicit constant convention. The independent review applies to v2.
Neither review asserts that a literal product birth remains product
under later kinetic evolution or that the full native current is paid.
