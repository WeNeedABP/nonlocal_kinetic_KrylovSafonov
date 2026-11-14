# Provenance of the reconstructed adjoint profiles

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Status: source reconciliation; no mathematical formula is changed.

After completing and independently auditing LAP/SAP, a targeted search
of the saved stationary sources located these earlier full proofs:

- `research/2026-10-29-window/coupling_local_adjoint_non_l2_stationary_density.md`,
  ASN, blob `e0634a8be2224f59bc04179863bde509efe1697f`.
- `research/2026-10-29-window/coupling_nonlocal_adjoint_non_l2_stationary_density.md`,
  NSA, blob `292227a25792001eea041490b653049cc5182ca5`.
- Their scope correction,
  `research/2026-10-29-window/coupling_stationary_solution_scope_erratum.md`,
  blob `3957aace241e51f04f69f648c1aee1c87fd33373`.

All three exact sources were then read in full. ASN and NSA already
prove positive homogeneous stationary adjoint PDE densities with non-L2
spatial marginals, including exact orders sigma<2. They expressly leave
finite actual-law, smooth-start, and dense-mixture realization open.
Those are the same scope restrictions retained in SAP.

Accordingly, LAP/SAP are independent reconstructions of that established
analytic obstruction, not a newly discovered failure theorem. Their
new derivational details are narrower:

- LAP computes an explicit incoming/outgoing trace ratio for the
  piecewise-constant angular local coefficient. This supplies a direct
  contrast calibration for the canonical point-source potential.
- SAP identifies the second exact matching constraint as the vanishing
  fractional curvature L_(sigma+1-m)psi(0), and enforces the two
  constraints by a linear two-bump correction. NSA instead uses a
  translation and a continuous tail-matching parameter.

The independently audited current proofs remain frozen at
LAP `f2cd11f637b3e1a9c143808fcaa250ede2de4f13` and
SAP `133132c4adf5511321bd90a7a37951abe9ad6966`, with audit
`f899a05fb0aacdd8ded4b6bef8c1ccff2b14d1f5`.
This provenance note supersedes any interpretation of those files as
new obstruction theorems. It does not upgrade their law scope.

The source erratum also records that scalar stable multipliers fall
inside the previously audited proper-class CWH Holder theorem. Thus
neither the old nor the reconstructed adjoint example is a counterexample
to the bounded-classical-solution target, even for its own scalar row.

