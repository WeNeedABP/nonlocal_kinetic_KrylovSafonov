# A second numerical phase: patterned initial fields and full paired-row release

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **PBS35**. Status: **executed numerical diagnostic; no continuum theorem or global optimization certificate**.

## Question and distinction from the first phase

The first screening phase found that the free initial field was nearly a vertical spatial half-period indicator. This phase tests whether that geometry was a consequence of its initialization. Six substantially different initial fields are held fixed while every source, time-block, and paired-mark row coefficient is optimized. The initial field is then released to its exact sign optimizer, with further unrestricted row ascent. The coefficient family is the same full paired-cell family as in the first phase; only the initialization and two-stage optimization differ.

All first-phase artifacts, including its manuscript `challenge_full_time_adversarial_screening.md` (exact `12545f8aff1c1e86b347fb4b8c09a4009d3972da`) and 78-entry manifest, remain unchanged.

## Model, executed code, and checks

The fixed tuple is d=1, sigma=1, lambda=1, Lambda=10. The spatial period is 2, velocity period 4, horizon 1, and endpoint spatial separation 1/16 at velocity zero. The grid has 32 spatial and 64 velocity cells. There are 32 independent paired receiving-cell controls at every source and each of 32 time blocks. Their coefficients lie in [1,10] and are repeated on all periodic aliases; the central second-moment correction shares the first paired coefficient.

This phase uses **128 transport/collision macrosteps**. Each macrostep contains 9 collision Euler substeps, so the collision substep is 1/1152 and the largest outgoing Euler mass is 0.694333. Transport is the same exact positive upwind semigroup, applied in Strang half steps. Its spatial artificial diffusion remains present. The periodic modified velocity equals v on the target velocity region. No spatial/velocity mesh limit is taken in this phase.

Exact new scripts:

- `scripts/challenge_adversarial_branch_search.py`, Git blob `c09872a1f7842d8a04d73e8a2f79317e5119fea1`, SHA-256 `a46ce629754db0f0fa630979c995bb918138427f23461f62d9b1387aa895deb8`.
- `scripts/challenge_branch_compare_frozen_reference.py`, Git blob `621f984f01197c2b2b6d354fd2025fc515a65b52`.
- `scripts/challenge_summarize_branch_search.py`, Git blob `6db54213535d7bb060c874d9c6213400d4c5decf`.

The branch script asserts the imported first-phase base SHA-256 `4fab68db73170e806a4f3dfb7148493c49c2bf3bb06ed5b957d5a20f0bdb1caa`. Both that base and the native paired collision source/wrapper are included in the new manifest. The fixed-field adjoint gradient was checked by centered directional differences at three increments; absolute errors were between 1.3e-12 and 3.8e-12. The released-field objective and gradient agreed exactly with the base implementation. The saved verification is `results/challenge_branch_verification.json`.

The summary script verifies all twelve saved coefficient/initial-field arrays against their JSON hashes, coefficient bounds, every recorded maximum-principle check, covector total mass, and primal/adjoint agreement. Each recorded field stayed in [0,1] to the stated tolerance; mass and dual agreement errors stayed below 1e-12. These checks validate the discrete computations, not the continuum target.

## Executed experiment and achieved values

The six patterns are two checkerboards, two velocity-coupled diagonal/sheared fields, a multiscale field, and a seeded random Fourier field. Their exact formulas and phases are in `initial_pattern`. Each starts from a distinct full-contrast source/time/mark pattern. A pattern is complemented if needed to make its initial oriented objective nonnegative.

Each fixed stage and each free stage has a 180-second runtime allowance and at most 300 updates. All twelve stages ended by runtime budget. The entire six-pattern batch took **2169.423870 seconds** (36 minutes 9.424 seconds), measured by the executed script's monotonic clock. Completion was observed by 10:06:04 UTC. The original fixed project deadline remains 18:09:04 UTC.

| Initial pattern | Fixed-field achieved gap | Free gap before row release | Released achieved gap | Final row directional gap | Relative loss using best vertical half-period |
|---|---:|---:|---:|---:|---:|
| checker 2 x 2 | 0.4763297616 | 0.5706676812 | 0.5765121649 | 5.13e-5 | 1.063e-4 |
| checker 4 x 3 | 0.4705219718 | 0.5712747037 | 0.5765172290 | 5.06e-5 | 1.059e-4 |
| diagonal 1 x 2v | 0.4851435408 | 0.5750290652 | 0.5766030175 | 4.67e-6 | 6.956e-5 |
| sheared 2 x 1v | 0.4953411716 | 0.5694084426 | 0.5766805912 | 7.90e-6 | 6.931e-5 |
| multiscale | 0.5634958962 | 0.5745387491 | 0.5765901766 | 2.19e-5 | 9.052e-5 |
| random spectral | 0.4897610189 | 0.5636835791 | 0.5763046239 | 1.17e-4 | 1.459e-4 |

The third column evaluates the exact free initial optimizer against the row reached at the end of the fixed-field stage, before further row changes. It is not the fixed-pattern objective.

For a saved row, let rho_0 be the pulled-back terminal difference covector. The unconstrained initial objective is sum (rho_0)_+. Among all velocity-independent initial fields, the optimum is sum_x (sum_v rho_0)_+. Among vertical half-period indicators, it is the maximum of the 32 half-period window sums. The last column is the relative difference between the free value and that exact finite set maximum. All six released rows attain their best velocity-independent value with a vertical half-period, up to floating-point roundoff. The leading initial-field Fourier modes are (plus or minus 1,0) and their odd spatial harmonics. Only 1.17% to 2.20% of the binary initial-grid entries disagree with their spatial-row majority, generally where the covector is weak.

Thus all six runs return to nearly the same initial-field geometry. This does not show that their optimized rows are stationary, identical, or globally optimal.

## Correct time-splitting comparison

The first phase's saved paired 32-grid/32-block row used **64 macrosteps**, whereas this branch phase uses 128. The collision substep is identical, but transport splitting differs. Comparing the original 0.583196 directly to the new 0.5765 values would confound these two schemes.

Frozen-row replay makes the distinction explicit:

| Frozen coefficient row | 64 macrosteps | 128 macrosteps |
|---|---:|---:|
| First-phase paired 32-grid/32-block row | 0.5831958309 | 0.5756941103 |
| New checker 2 x 2 released row | 0.5826874709 | 0.5765121649 |

These are frozen coefficient comparisons with the free initial sign chosen for each evaluation, not new coefficient optimizations. They are saved in `results/challenge_branch_time_baseline_comparison.json`.

A separate **same-scheme** warm start from the old front row, now optimized with 128 macrosteps, reached 0.5765214478 in 60 updates and 56.147437 seconds. Its final directional gap was 6.95e-7. The new sheared initialization achieved 0.0001591434 more, about 0.0276% of that baseline. This establishes a slightly better achieved row within this finite experiment. It does not certify distinct global attraction basins, and the free initial geometry remains almost vertical in both cases.

## Preservation, interpretation, and next test

The six pairs of final JSON/JSONL/NPZ files share prefix `results/challenge_branch32_c10_b32_`. Each NPZ retains q, f0, fT, rho0, x, and v. The batch configuration and summary are:

- `results/challenge_branch32_c10_b32_batch.json`;
- `results/challenge_branch_search_summary.json`, Git blob `6d7d3b8730f080ada9fd4e8daeeedf8256c1e934`;
- `results/challenge_branch_run_manifest.json`, Git blob `1eed7ef8a58c4bade14b29e96c0e17d2b7f915ae`, a 50-entry immutable hash snapshot at 10:06:36 UTC.

The manifest also includes the exact same-scheme warm-front files, comparison/verification outputs, and imported first-phase dependencies. It does not overwrite the first manifest.

This phase found no qualitatively different released initial classifier. Finite-dimensional nonconvex search, nonzero directional gaps, grid transport diffusion, mark discretization, periodic tails, and time splitting remain material limitations. No Hölder exponent, failure of every exponent at a fixed tuple, continuum extremizer, or classical PDE counterexample follows.

A useful next numerical action would target an identified new mechanism, rather than merely running the same six seeds longer. For example, one could study the small row asymmetry that improves the sheared-start value under a matched mesh/splitting replay, or add a genuinely new radial/temporal control scale. Neither has been executed in this phase.
