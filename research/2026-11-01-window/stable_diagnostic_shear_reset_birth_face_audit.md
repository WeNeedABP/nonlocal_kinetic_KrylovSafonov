# Audit of the correlated Student reset face

Date: 2026-11-02. Auditor: `/root/stable_diagnostic`.
Exact source: `stable_diagnostic_shear_reset_birth_face.md`, blob
`34374b19f17b72c6ce77652e5d82de5a7f4cfc76`.
Result: NO GAP FOUND in SRB1--3, in its explicitly static face scope.

The covariance flow with a=t_end-t has derivative JA+AJ^T, so it
cancels the Student current with the stated sign. The noise identity
(U_x-aU_v)+aU_v=U_x retains the fine focal coordinate. Direct inversion
gives the exact vertical precision R^(-2)+a^2/S^2; a large spatial
marginal therefore does not imply a paid diagonal initial observation.

After whitening, the cap-correct binary ratio is exactly the reciprocal
displayed in SRB2. On every fixed noise point the old incoming tail is
o(h), while the ratio is everywhere at most 1/h. Dominated convergence
proves the receiving logarithm, and log(1+r)<=r bounds the incoming
test by 1/(1-h). At a=c h both advertised spatial powers satisfy the
tail condition because the full-phase Student exponent is D+3>=5.

For completeness the natural-scale one-sided collision calibration is
consistent: integral_0^h [R^(-sigma)+(a/S)^sigma] da is bounded when
S=h^(1+1/sigma). For S=h^(3/2) its second term is of order
h^(1-sigma/2), also bounded for sigma<2. Neither calculation removes
the receiving logarithm. The source states no actual cohort realization
or target counterexample, so this audit does not extend it to one.
