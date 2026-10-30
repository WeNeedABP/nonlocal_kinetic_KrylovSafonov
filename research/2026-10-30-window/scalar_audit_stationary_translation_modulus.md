# Audit of the stationary spatial translation modulus

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Reviewed source: `cutoff_stationary_ou_spatial_translation_modulus.md`,
Git blob `7bf3a658c43d92d57c6df5932d852b9447a2ba9f` (QST).
The exact QSP and PTC sources were read for the earlier independent
review `scalar_audit_stationary_ou_spatial_krylov.md`.

Verdict: **NO_GAP_FOUND** at the genuine stationary actual-law scope.
The statement gives a uniform local translation modulus and strong
L1 compactness, without assuming a phase density or a moment.

For `psi_r(y)=chi(y/r)/y`, the scaling is exactly
`psi_r(y)=r^(-1)psi_1(y/r)`. Its first two derivatives have the stated
supremum bounds. Outside the transition band, direct differentiation
of 1/y also gives `|y psi_r'(y)|<=C/r`; the same bound holds on the
transition band by scaling. The zero extension is smooth because
chi vanishes on a neighborhood of zero.

The spatial current of `chi_R(x)psi_r(v-kappa x)` is exactly the
nonnegative cutoff mass in QST2.2. Its deficit from chi_R pi_X is
supported where `|v-kappa x|<2r`, so the QSP/PTC concentration bound
pays its TOTAL VARIATION by C r^vartheta. This is stronger than a
weak approximation and licenses the later translation argument.

Writing Y=v-kappa x, the deterministic generator differentiations give

    chi_R'(x)chi(Y/r)
      -chi_R(x)[(beta+kappa)Y+beta kappa x]psi_r'(Y)

with the exact signs in the source. The Y term costs C/r, the compact
x term costs C_R/r^2, and the original even jump operator costs
C_R r^(-1-sigma) by the centered Hessian/supremum split at r. Thus
K=max(2,1+sigma) is a valid uniform exponent. No velocity moment or
derivative of the actual coefficient appears.

Stationarity of the bounded product test with a compact spatial test
gives `partial_x J=B` with the displayed sign, and B is the literal
time average of the actual source. Its total variation is at most
C_R r^(-K). The current has compact support and mass at most one.
The same mollification argument as QSP therefore produces its BV
density with exactly this variation bound.

Total-variation convergence of these absolutely continuous currents
identifies an L1 density of the localized spatial marginal. The BV
translation inequality gives
`2C r^vartheta+C_R |h|r^(-K)`. Optimizing with
`r=|h|^(1/(vartheta+K))` produces the stated exponent; bounded h are
paid by the L1 norm. Uniform L1 mass, a common compact support, and
this uniform translation modulus give L1 precompactness.

The estimate contains no assertion of density positivity, uniform
overlap, or retention of a decoder under averaging. A nonstationary
application pays finite endpoint measures only after integrating in
time, so it controls a time-erased occupation. The source correctly
keeps that distinction.
