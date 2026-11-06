# Nonlocal kinetic Krylov–Safonov research

**Goal:** prove or refute uniform interior Hölder continuity for the kinetic Kolmogorov equation with arbitrary measurable, increment-even, stable-comparable diffusion in nondivergence form.

**Current mathematical status: UNRESOLVED.** The repository contains substantial results for restricted classes, audited auxiliary arguments, conditional reductions, and obstructions to particular methods. It contains no recorded complete proof of the unrestricted target and no fixed-parameter counterexample defeating every positive exponent.

This navigation was organized on **5 November 2026** from main `3a339cb0` and the later backup tip `63db8e10`. The latter includes 76 additional files and the closed 4 November handoff. Old research-window deadlines are historical metadata.

## Start here

| Question | Read |
|---|---|
| What is the exact problem, including its quantifiers? | [Target and scope](docs/research/TARGET.md), with the verbatim [original statement](launch_message.txt) |
| Where should a research AI resume? | [SUMMARY.md](SUMMARY.md) → [checkpoint.md](checkpoint.md) → [current state](docs/research/CURRENT_STATE.md) |
| What has already been established, under which assumptions? | [Results by scope](docs/research/RESULTS.md) |
| What approaches have been tried, and why did they stop? | [Approach ledger](docs/research/APPROACHES.md) |
| What exact steps remain? | [Open obligations and acceptance criteria](docs/research/OPEN_PROBLEMS.md) |
| Where is a particular proof, audit, experiment, or old checkpoint? | [5 November milestone catalog](docs/research/catalog-2026-11-05-milestone2/README.md), [historical catalog](docs/research/catalog/README.md), and [chronological map](docs/research/TIMELINE.md) |
| How should new work be recorded? | [AI instructions](AGENTS.md), [organization and maintenance](docs/research/ORGANIZATION.md), [research procedure](mathematical_research_goal.md) |
| What was preserved, and what historical gaps exist? | [Provenance and preservation](docs/research/PROVENANCE.md) |

## Latest research frontier

**Active continuation, 5 November:** the audited [native propagation theorem](research/2026-11-05-native-overlap/notes/receiving_geometry_dense_finite_spatial_projections.md) shows that each color's finite spatial projection is dense at every positive time. On a fixed compact region, radius-`r` approximation costs height at most `C r^(-(d+sigma))`. This uses actual minimum fibers and selected source-paid paths. The divergent height cost does not give finite-level interior or overlap; [the audit](research/2026-11-05-native-overlap/audits/root_audit_dense_finite_spatial_projections.md) keeps these distinctions explicit.

The supporting chain supplies source `C/(2+t)`, the full minimum-defect measure, bounded relative-height paths, and common receiving-ball initialization. [Brownian convex-gradient overlap](research/2026-11-05-native-overlap/notes/root_brownian_overlap_time_integrated_receiver_seed.md) now holds in every dimension for deterministic time-dependent receiver profiles with only a time-integrated receiver seed. Dependence on evolving position remains open. The actual native scheme also has a [positive Gaussian Bregman budget](research/2026-11-05-native-overlap/notes/root_native_gaussian_bregman_budget.md) that restricts adaptive center curvature.

The [common native union profile](research/2026-11-05-native-overlap/notes/native_overlap_union_profile_energy_ledger.md) retains receiver energy and center work on one actual scheme. Its current color has strong time compactness; [NTR](research/2026-11-05-native-overlap/notes/native_overlap_transport_and_reselection_ledger.md) now pays ordinary flight variation and isolates the unpaid velocity-reselection trace. [NEL](research/2026-11-05-native-overlap/notes/receiving_geometry_native_exponential_positive_ledger.md) gives simultaneous exponential tails for the whole positive ledger. In one dimension, [SOF](research/2026-11-05-native-overlap/notes/native_overlap_scalar_source_paid_outward_fan.md) pays an ordered fan whose outer endpoints bracket a common interval. Absolute continuity of its limiting parameter maps remains open.

The Gibbs route still needs an upper bound for its necessary signed two-fan debit; low-height center localization retains an indefinite level term. On the actual-jump route, [QPS/QPE](research/2026-11-05-native-overlap/notes/krylov_actual_core_palm_relative_power.md) give a genuine short-time relative-power comparison, while [QOC](research/2026-11-05-native-overlap/notes/krylov_actual_own_field_source_cohort_budget.md) gives own-phase deficit control and decoder fidelity at each fixed positive source age. [QBT](research/2026-11-05-native-overlap/notes/krylov_actual_ballistic_own_field_transfer.md) transfers that deficit to ballistic tests but retains an incompatible polynomial cost in the tested macroscopic matching argument. Exact scopes and audits are in the [current source index](research/2026-11-05-native-overlap/SOURCE_INDEX.md).

**The central remaining step is source-controlled spatial overlap at finite height.** Read [CURRENT_STATE.md](docs/research/CURRENT_STATE.md) and [OPEN_PROBLEMS.md](docs/research/OPEN_PROBLEMS.md) for the precise receiver-trace and actual-law conditional-velocity obligations.

## Find existing work

From a normal checkout, using Python 3.10 or later and no additional packages:

~~~bash
python tools/research_index.py search "copy heat"
python tools/research_index.py search "contact" --collection 2026-11-04-window
python tools/research_index.py search "near_local" --role audit-or-reconstruction
python tools/research_index.py verify
~~~

The historical catalog inventories **5,229 source files**. The new [milestone-two snapshot](docs/research/catalog-2026-11-05-milestone2/README.md) inventories all **5,292 files** at commit `959cde9`, with its selective summary-import coverage explicitly recorded. Newer work is indexed in the current research directory. File names and catalog roles are retrieval hints, never proof verdicts.

## Preservation

All existing research paths, computations, data, manuscripts, and archives are retained. Only the three root navigation documents were replaced; their original exact Git blobs are preserved under [archive/2026-11-04-main](docs/research/archive/2026-11-04-main/README.md), with original-location links recorded in [PROVENANCE.md](docs/research/PROVENANCE.md). Existing branches and history remain intact.

The numerical archive already had a documented gap: 143 of 167 parts are present. This organization preserves the available parts and records that limitation; see [the original archive status](numeric_archive_upload_status_20261027a.md).

“Checked” and “NO_GAP_FOUND” refer to the written review documented in a source and its version-matched audit. They do not mean formal verification. This organization provides a complete inventory and a selective, source-linked research synthesis.
