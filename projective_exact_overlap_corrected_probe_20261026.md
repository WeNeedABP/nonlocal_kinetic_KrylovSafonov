# One strengthened finite KP6 profile diagnostic

Date: 2026-10-26. Requested by `/root`; implemented and executed by
`/root/quantitative_coupling`. Status: completed floating-point diagnostic,
NOT a continuum certificate, global optimum, or no-cost theorem.

The earlier refined probe used only the overlap segment w/D in
[-3/4,-1/4] and charged two independent excess kernels. This single
focused rerun retains its basis, collocation grid, target list, coefficient
bounds and policy iteration, but corrects both points to the stronger
EXISTING KP6 allocation:

* Full overlap mass is exactly 2^(sigma+1)/sigma, equal to 4 at sigma=1.
* Synchronizing min(R0,R1) leaves the unmatched density |K0-K1|.
  On the positive-jump quadrature its coefficient is Lambda-lambda,
  instead of 2(Lambda-lambda).

The exact two destinations target and 2z-target are both retained.
This is the symmetric overlap control already in `coupling_probe.md`
KP6, frozen `db4951cee5f2ffa7472a29b1d9e44834702d4ba1`; its present
reconciliation is RFC, frozen `24904d8a6770c9ced41b4425b36d7136c38d8844`.
No old script or output was changed.

## Frozen computation

* `projective_exact_overlap_corrected_probe_20261026.py`:
  `18c40b52e9e1c7fda7f1ec0e90c59af48608f4ec`.
* `projective_exact_overlap_corrected_probe_20261026.json`:
  `b3e3c9bf56a1223ebdc3a8ff0bc1772bc478316a`.

The script is self-contained, copied from the original probe's basis and
solver implementation with the refined coupling allocation and the two
corrections above. Run with
`python projective_exact_overlap_corrected_probe_20261026.py`.
Observed environment: Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0.

The LP maximizes eta subject to sampled generator plus
eta*(1+z^2)^(-sigma/2)<=0. A positive eta would only be a sampled candidate
margin. The three requested runs ended as follows:

| Lambda/lambda | Final eta | Policy iterations | Max sampled residual |
| --- | ---: | ---: | ---: |
| 1 | -0.1882072377 | 3 | 1.56e-13 |
| 1.2 | -0.8933081417 | 3 | 1.51e-6 |
| 2 | -3.3922139203 | 4 | 2.90e-5 |

All final HiGHS status codes were zero (optimal for their fixed-policy
LP), and each final policy stopped changing. The summed solver-run
elapsed times recorded in the JSON are approximately 42.86 seconds.
No positive sampled margin was found in this corrected diagnostic.

## Limits and continuation

The search uses sigma=1, 21 Gaussian profile bumps with bounded
coefficients, finitely many angular points and reset targets, and a
truncated midpoint logarithmic jump quadrature. Policy iteration is
not a global optimization over profiles and policies. The residuals
above are ordinary floating-point LP diagnostics, with no interval
rounding, quadrature error, between-point bound, or small-alpha passage
certificate. The corrected negative etas therefore do not prove that
all profiles in this basis fail, much less that every global cost or
coupling fails.

This focused stronger rerun does not justify reopening broad KP14
coupling sweeps by itself. VCB's separately audited velocity-dominant
cone inequality remains valid. The global compact-angle inequality and
the full target remain unresolved; any new numerical positive candidate
would still need an independent exact continuum audit.
