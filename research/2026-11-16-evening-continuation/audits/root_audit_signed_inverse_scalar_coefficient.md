# Audit of the signed inverse-stable scalar calibration

Date: 2026-11-17 UTC. Reviewer: `/root`.
Status: CHECKED at the exact finite-head initial-snapshot scope.

Frozen source: SAG26 v1,
`../notes/fourier_signed_stable_inverse_is_not_a_bounded_coefficient.md`,
blob `283351f9fe1d6c346e25716735f5b87a72bec2c8`.
The complete note was read and its signed adjoint and quantization
identities reconstructed independently.

Disjoint annular supports preserve one fixed ellipticity interval.
A homogeneous lower baseline plus a nonnegative finite channel gives
an actual conservative process for each finite head. At Haar input,
the coefficient change q(v-w,w)-q(v,w) has the sign in SAG3:
the sine term vanishes by evenness, and the cosine defect gives
positive delta B_sigma n_j^sigma cos(n_j v). The baseline contribution
vanishes. Every perturbative integral is over finitely many finite
annuli, so no limiting adjoint operation is used.

Inverting L0 on the mean-zero modes divides by -n_j^sigma. With the
declared constant a0 this gives SAG4, negative at zero with magnitude
linear in the number of bands. The mean-zero part has mean zero and
value -delta B_sigma J at zero, so its oscillation is at least that
amount. No alternate additive constant can give a uniformly bounded
range. Positive Gaussian blur below n_J^(-2) damps every retained mode
by at least exp(-1), preserving the obstruction.

The genuine real initial product realization is valid: convolution of
the uniform probability on a period with a compact smooth probability
has constant periodization, and independence of X0 makes the initial
wrapped transport flux independent of the position coordinate. This
realization is an initial snapshot; unlike SMT's balanced row, Haar
is not asserted invariant for SAG's unbalanced row.

The sender symbol remains between the original row bounds for every
nonzero frequency because its defining cosine defect is nonnegative.
The operator ordering is L_q=Op(a_J)L0, with left quantization. Taking
adjoints gives L_q^*=L0 Op(a_J)^*, exactly SAG9. At zero frequency one
may choose the declared constant symbol a0, since L0 removes that
mode. Thus the failed inference is identifying Op(a_J)^*f with a
bounded positive scalar multiplier of f. It is not a failure of the
bounded sender symbol itself or of every signed operator potential.

No material gap was found. The note correctly keeps the physical-time,
native-field, spatial-occupation and target limitations. Its actual row
is spatially homogeneous, so this calibration cannot contradict the
inherited positive spatial regularity in that proper class.
