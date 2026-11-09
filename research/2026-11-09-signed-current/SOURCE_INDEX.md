# Exact sources and scoped reviews — 9 November 2026

Target remains unresolved. Eight frozen new source/review pairs below have written scoped reviews. CHECKED describes that review, not formal verification. Read the source and matching audit before reuse. Ongoing drafts are separate.
## OPRT

FILE: [notes/ordinary_posterior_cadlag_receiving_trace.md](notes/ordinary_posterior_cadlag_receiving_trace.md)

SOURCE_HASH: `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. A common strong Markov family has a canonical ordinary posterior on every actual receiving measure. Full jump energy is bounded by physical Bayes-risk increase; true birth loss and ordinary receiving refit are both paid.

REVIEW: [audits/root_audit_ordinary_posterior_receiving_trace.md](audits/root_audit_ordinary_posterior_receiving_trace.md), blob `f8ebd377492dce6dd5eddc03628be838bda30ab3`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: Common family and actual compensator are inputs; no copied-prior refit or spatial communication.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## OPE

FILE: [notes/ordinary_posterior_entropy_and_birth_refit.md](notes/ordinary_posterior_entropy_and_birth_refit.md)

SOURCE_HASH: `7e75527099130cefe69ec7695c68548b51a0f2f1`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. Convex posterior jump dissipation, incoming-to-receiving Bernoulli KL, and exact birth entropy/refit splitting. Native budget is C D log(e/D); subsequent observation contraction uses one receiving prior.

REVIEW: [audits/root_audit_ordinary_posterior_entropy.md](audits/root_audit_ordinary_posterior_entropy.md), blob `8ed454bfdf1720487f90b57009e16c89b10c3bf3`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: OPRT; changing the phase prior from mu to muG after observation remains unpaid.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## OPS

FILE: [notes/ordinary_posterior_stopping_time_version.md](notes/ordinary_posterior_stopping_time_version.md)

SOURCE_HASH: `7490f296ef82a89051d6499fedfb818e1a974ef1`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. One deterministic future-trace version works at every fixed bounded actual stopping time. Reverse-supermartingale maximal inequality gives E sup|I-B| squared <=4 r(T).

REVIEW: [audits/root_audit_stopping_posterior_version.md](audits/root_audit_stopping_posterior_version.md), blob `9b9a31c622ec441bbecdc9db569ad57bd84d2b5f`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: OPRT; full phase only. No spatial-only singular-crossing trace or unbounded selected-count weight.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## LSTL

FILE: [notes/last_source_partition_trace_limit.md](notes/last_source_partition_trace_limit.md)

SOURCE_HASH: `e4b4481eee1b993dd8e5a911f419b56ac5b8a142`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. The old last-source partition square converges to actual posterior jump energy; its endpoint refit converges separately to the canonical receiving refit.

REVIEW: [audits/root_audit_last_source_trace_limit.md](audits/root_audit_last_source_trace_limit.md), blob `c8004d787c43a4e60947fc1860beba4ad65e05df`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: OPRT and exact independent-clock interlacing; fix law and finite-clock prefix before partition refinement.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## LHV

FILE: [notes/local_high_velocity_occupation_and_spatial_risk.md](notes/local_high_velocity_occupation_and_spatial_risk.md)

SOURCE_HASH: `95e55f1f376c6c09b45a84e560550b4e779a189e`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. Critical local high-velocity tail R^(-sigma-1) and an OPRT-based local spatial-risk exponent (sigma+1)/(2sigma+1). Both actual time faces retained.

REVIEW: [audits/receiving_trace_audit_local_velocity_spatial_risk.md](audits/receiving_trace_audit_local_velocity_spatial_risk.md), blob `aa2487b2471cfc219ddb6ccbd4be8dc449b9afb6`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: Weak-critical initial velocity tail and actual kinetic law. Earlier local moments and exponents >1/2 are credited in the provenance addendum; no global improvement over sqrt(D).

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## WPR/SW/TR

FILE: [notes/coefficient_risk_refit_and_time_switch_test.md](notes/coefficient_risk_refit_and_time_switch_test.md)

SOURCE_HASH: `14c9dacc02e6e0e34e5cca846a994f94bd2bdc65`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. Optimizing a weighted posterior leaves an exact native-predictor refit; instantaneous rough-row potentials face an atom test. Conditional closure needs a paid fine trace, not Q<=CR everywhere.

REVIEW: [audits/root_audit_coefficient_risk_tests.md](audits/root_audit_coefficient_risk_tests.md), blob `ed784fc4688796bd40fce13ea51f64e86c34b0c3`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: Method obstruction and conditional criterion only; no closing potential or target counterexample.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## MHC

FILE: [notes/future_mark_history_risk_chronology.md](notes/future_mark_history_risk_chronology.md)

SOURCE_HASH: `3bfbcf49dcd1dbed4cb03c30656ff523669e5cc3`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. Correct future-window chronology subtracts receiving hiding J, not incoming revelation G. Exact rational Z4 certificate and an infinite-activity phase-revelation example test the naive history potential.

REVIEW: [audits/receiving_trace_audit_future_mark_history.md](audits/receiving_trace_audit_future_mark_history.md), blob `528fe8d90420b4de9ec095da04ddb6cb3969e8ab`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: Finite model is not the target PDE; no ban on all selective histories. Later signed/partial-history variants require new work.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## CFC

FILE: [notes/common_folded_finite_core_native_ledger.md](notes/common_folded_finite_core_native_ledger.md)

SOURCE_HASH: `966b16f01d30b931d803960e5880c3ec7f4e21b1`

SUMMARY: CHECKED in the stated auxiliary/conditional/method scope. A common folded outer selector with literal constant core has its own density, raw-curvature/BV/risk estimates and OPRT receiving energy, with an explicit small-core error.

REVIEW: [audits/root_audit_common_folded_finite_core.md](audits/root_audit_common_folded_finite_core.md), blob `8f91797479777936114901c47f99e3ba925f1b7d`.

DEPENDENCIES_AND_OPEN_OBLIGATIONS: Classical field plus integrability/localization assumptions. A shrinking core loses fixed-radius compactness; native error versus overlap remains incompatible without a new estimate.

READ_NEXT: Source final scope/next-test section; the indicated unresolved interface.
## Provenance and supporting review

FILE: [notes/local_velocity_provenance_addendum.md](notes/local_velocity_provenance_addendum.md)

SOURCE_HASH: `bf7475a6939c8a4fc799d5c25a1b7fc4edfbd5a8`

SUMMARY: Root-checked attribution: older LVM already gave local moments, true spatial flux and exponents above one half; LHV is the weak endpoint/OPRT refinement.

FILE: [audits/receiving_trace_audit_positive_age_last_source.md](audits/receiving_trace_audit_positive_age_last_source.md)

SOURCE_HASH: `4a78dab5d52ed502657ffebafa595c1042b875f2`

SUMMARY: Separate-agent reconstruction of the inherited finite-cell identity; its originally open instantaneous limit is now addressed by LSTL.

FILE: [experiments/future_history_one_step_exact.py](experiments/future_history_one_step_exact.py)

SOURCE_HASH: `5408a77fdd6b9dd7a3ec4fb5f5b4604ad3191ed8`

SUMMARY: Exact rational arithmetic for MHC; run from repository root. Its finite diagnostic scope is retained.

FILE: [outputs/future_history_one_step_exact.json](outputs/future_history_one_step_exact.json)

SOURCE_HASH: `afef05daf281b620ea923b4cd6dd3ac830d7854e`

SUMMARY: Actual output of the exact MHC calculation, independently reproduced in its audit.

## Preserved versions and inherited navigation

These preserve exact prior bytes; their historical status wording is not a current instruction.

| File | Git blob | Scope |
|---|---|---|
| [versions/backward_window_label_shift_at_actual_jumps_v1.md](versions/backward_window_label_shift_at_actual_jumps_v1.md) | `dc580fab35c38d8239fc907cc6d64edf7edfcda4` | Preserved prior version/navigation |
| [versions/ordinary_posterior_cadlag_receiving_trace_v1.md](versions/ordinary_posterior_cadlag_receiving_trace_v1.md) | `9c084f07865380343b1c898285e706af1d0a57eb` | Preserved prior version/navigation |
| [versions/ordinary_posterior_stopping_time_version_v1.md](versions/ordinary_posterior_stopping_time_version_v1.md) | `941f8615e3adf089aa42256e526d6666a0e3a9ef` | Preserved prior version/navigation |
| [versions/ordinary_posterior_stopping_time_version_v2.md](versions/ordinary_posterior_stopping_time_version_v2.md) | `d444564019610c59260ca6061ac762069427bf51` | Preserved prior version/navigation |
| [inherited/README.md](inherited/README.md) | `6c499b419f2b9f7f629544950948f7afed0e7f5e` | Preserved prior version/navigation |
| [inherited/SUMMARY.md](inherited/SUMMARY.md) | `59050f7c736c8f982e3a7ae7756a082b857e88ca` | Preserved prior version/navigation |
| [inherited/checkpoint.md](inherited/checkpoint.md) | `584f887648ac632c95a20806224f85c4b5b7cea8` | Preserved prior version/navigation |
| [inherited/docs/research/APPROACHES.md](inherited/docs/research/APPROACHES.md) | `f132e2486ab8c96bfea4d1ea1241982233e65159` | Preserved prior version/navigation |
| [inherited/docs/research/CURRENT_STATE.md](inherited/docs/research/CURRENT_STATE.md) | `c38c019d6e0b9102b14717fddba3e92cf37302eb` | Preserved prior version/navigation |
| [inherited/docs/research/OPEN_PROBLEMS.md](inherited/docs/research/OPEN_PROBLEMS.md) | `151c9e620b8fae01141e5a29135ad876b9b54060` | Preserved prior version/navigation |

## Load-bearing inherited entry points

The preceding window has its own frozen [102-source index](../2026-11-08-endpoint-communication/SOURCE_INDEX.md). Current source files record their additional exact dependencies. The following directly inspected inputs identify the active interfaces.

| File | Exact Git blob | Scope / next use |
|---|---|---|
| [docs/research/TARGET.md](../../docs/research/TARGET.md) | `7cec0ec9965a2ec783f4c80b2af915ee29632f24` | Complete exact target and quantifiers |
| [mathematical_research_goal.md](../../mathematical_research_goal.md) | `64805277286a091ae28f0cbea6b485e5fb8ce8d3` | Research procedure; current launch renews the window |
| [research/2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md](../../research/2026-11-08-endpoint-communication/notes/coefficient_risk_potential_and_mark_diagonal.md) | `3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5` | Conditional closing inequality; no actual potential |
| [research/2026-11-08-endpoint-communication/notes/original_law_two_source_student_ledger.md](../../research/2026-11-08-endpoint-communication/notes/original_law_two_source_student_ledger.md) | `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171` | One unchanged law and source split |
| [research/2026-11-08-endpoint-communication/notes/vanishing_weight_student_native_ledger.md](../../research/2026-11-08-endpoint-communication/notes/vanishing_weight_student_native_ledger.md) | `83abcf0a852fb2d5de3db0c0ee7b8052f577771f` | Exact remaining current and retained negative squares |
| [research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md](../../research/2026-11-08-endpoint-communication/notes/pointwise_folded_pucci_row_native_realization.md) | `7c1ff7b4ed5a69584c75f81e158f04698308def3` | Common pointwise Hunt family and its native ledger |
| [research/2026-11-08-endpoint-communication/notes/fixed_common_hunt_input_for_student_ledger.md](../../research/2026-11-08-endpoint-communication/notes/fixed_common_hunt_input_for_student_ledger.md) | `e59fbe5b3beaa2ae2de2892eb043fef18a75efb7` | Precise common-family transfer into OSW |
| [research/2026-11-08-endpoint-communication/notes/common_hunt_physical_information_and_source_clock_dissipation.md](../../research/2026-11-08-endpoint-communication/notes/common_hunt_physical_information_and_source_clock_dissipation.md) | `4b634b0f797637932076ec6346b7230dd28641f6` | Physical reverse posterior identities |
| [research/2026-11-08-endpoint-communication/notes/unobserved_source_birth_information_gap.md](../../research/2026-11-08-endpoint-communication/notes/unobserved_source_birth_information_gap.md) | `e9554427202a5e77a289860b99f52c0c53e6714d` | Earlier ordinary true birth gap; OPRT adds receiving refit |
| [research/2026-11-08-endpoint-communication/notes/native_clipped_curvature_and_relative_birth_refit.md](../../research/2026-11-08-endpoint-communication/notes/native_clipped_curvature_and_relative_birth_refit.md) | `6f50d7b5b3974bedba713b407994f87787f7adf0` | Native-field relative-refit payment |
| [research/2026-11-08-endpoint-communication/notes/positive_age_receiving_trace_followup.md](../../research/2026-11-08-endpoint-communication/notes/positive_age_receiving_trace_followup.md) | `d9f2d4d359e0e77030599d850fe99c5595254f7b` | Inherited positive-age limit question; LSTL answers its fixed-law scope |
| [research/2026-11-02-evening/trace_actual_local_velocity_moments.md](../../research/2026-11-02-evening/trace_actual_local_velocity_moments.md) | `40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878` | Inherited local moments and un-killed spatial balance |
| [research/2026-11-02-evening/root_local_moment_and_current_audit.md](../../research/2026-11-02-evening/root_local_moment_and_current_audit.md) | `565d6e6c309a1a5c51d132947069d3a052246a4b` | Earlier local exponents and unresolved hidden-shear current |
