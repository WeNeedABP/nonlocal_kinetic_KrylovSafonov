# Legacy numerical workspace

This directory keeps the original numerical programs, configurations, recorded outputs and figures together. Filenames and file bytes are unchanged. The groups below are browsing aids inferred from filenames and script imports, not mathematical classifications or proof verdicts.

## Find a computation

| Family | Loose files | Python programs | Starting points |
|---|---:|---:|---|
| Assignment, projective and signed transport | 122 | 42 | [Projective profile](projective_exact_overlap_corrected_probe_20261026.py), [unequal-mass assignment](unequal_mass_assignment_policy_20261026b.py), [signed mass-box duality](signed_mass_box_duality_probe_20261026b.py), [spline profile tools](spline_profile_tools_20261026b.py) |
| Coupling and feedback | 59 | 11 | [Coupling grid](coupling_grid_probe.py), [coupling policy](coupling_policy_probe.py), [feedback renewal](feedback_renewal_probe.py), [full-baseline feedback](full_baseline_feedback_probe.py), [uniform switching](uniform_switching_bellman_probe.py) |
| Discrete kinetic diagnostics | 221 | 14 | [Spacetime model](kinetic_spacetime_milp_20261026.py), [temporal policy](kinetic_spacetime_temporal_policy_20261026.py), [source-driven probe](kinetic_source_driven_probe_20261026.py), [Bellman certificate](kinetic_bellman_certificate_20261026.py) |
| Extremal profiles | 46 | 3 | [Profile policy](extremal_profile_policy_probe_20261025b.py), [slow flow](extremal_profile_slow_flow_20261025b.py), [saved-profile validation](extremal_profile_validate_20261025b.py) |
| Fibre occupation and shared overlap | 50 | 6 | [Fibre occupation](fibre_occupation_bellman_probe_20261027a.py), [shared-kernel overlap](shared_kernel_overlap_probe_20261027a.py), [direct audit](shared_kernel_overlap_direct_audit_20261027a.py), [figures](shared_kernel_overlap_plot_20261027a.py) |
| Hilbert, quadrant and exact algebra checks | 19 | 9 | [Cubic commutator](check_cubic_commutator_20261025b.py), [phase-area barrier](check_phase_area_barrier_20261025b.py), [Hilbert circulation](check_hilbert_circulation_coefficient_20261025c.py), [quadrant collision](probe_quadrant_collision_20261025c.py) |
| Preservation records | 4 | 0 | [Cantor recovery](audit_cantor_recovery_manifest_20261026.json), [persistence check](persistence_verification_20261024.json), [transport provenance](signed_transport_recovery_provenance_20261026.json), [window recovery](window_recovery_manifest_20261025c.json) |
| **Total loose files** | **521** | **85** | Inputs, outputs and figures remain beside their programs. |

The separately preserved [numerical archive](numeric_archive_20261027a/) contains 145 files, including 143 available parts. The [recovery record](recovery_20261028/) contains 64 files and keeps its original internal layout. These subtrees are additional to the loose-file counts above.

[Complete file index by family](INDEX.md). For the known archive gap, read the [original status record](../../research/legacy-root/session-records/numeric_archive_upload_status_20261027a.md).

## Why programs and outputs share a directory

The programs use local Python imports, bare relative filenames, matching filename stems and `__file__`-relative paths. They also depend on results from earlier research windows. For example, the 26b assignment rechecks import the 26 projective profile implementation. Separating programs from data or splitting them by date would break these relationships.

The organization audit read all 85 loose Python programs, checked their exact Git blob hashes and parsed their syntax without executing them. It found 61 local-import relationships across 45 programs. All of those program names remain in this one directory. This is a structural preservation check, not a rerun of the experiments or a validation of their conclusions.

Historical commands that assume the old repository root can be interpreted with this workspace as their working directory. Programs may overwrite their recorded outputs; use a separate writable copy for any explicitly requested rerun. Paths copied into historical notes and provenance records remain historical and can be resolved through the repository migration map.

## Recovery limitations are historical

The archive is incomplete in the baseline repository. Its restoration script expects `numeric_archive_20261027a/` beside it, so the two remain together. The cleanup does not reconstruct missing parts or execute recovery scripts.

Some recovery verifiers refer to files from the original recovery environment that were never present at those paths in the baseline checkout. In particular, `reproduced_middle/verify_middle.py` assumes an original-repository sibling and local archive/manifest files, and `reproduced_tail/verify_reproduction.py` has a historical default for `--original-dir`. Their exact contents are retained as provenance; they are not presented as immediately runnable in a fresh checkout.

## Resolve historical paths

Use `python tools/repository_layout.py locate <old-path>` from the repository root. The [original-layout export](../../docs/research/migration-2026-11-05/README.md#historical-paths-and-original-layout) reconstructs all baseline paths as ordinary copies without executing any historical program.
