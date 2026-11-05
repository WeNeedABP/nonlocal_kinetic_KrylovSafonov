# Closeout recovery and evidence availability

This is a persistence/provenance record, not a new mathematical investigation.
The authorized research window was 2026-10-25T20:31:28Z to
2026-10-26T00:31:28Z. Workers reported final scientific files and integrity
checks before the deadline. The parent next observed the clock at08:57:58Z;
that resumption did not renew the research window.

The resumed shared filesystem contained an older snapshot with105 matching
task files. All workers independently saw the same loss. The cause of the
snapshot change is not established here. A pending intermediate Git tree
contained34 task files, but the later files had not been committed/pushed.
Some frozen blobs were also checked remotely and were absent.

Recovery used only retained exact creation or full-read records, followed by
Git blob checks against the in-window hashes. No fresh mathematical rewrite
was presented under a lost source's original hash. The exact problem statement
was preserved throughout and rechecked byte-for-byte against launch_message.txt.
All available task files, recovered files, numerical outputs, and these records
are included in the final base-tree commit; unrelated files remain unchanged.

## Exact recovered evidence and how to use it

The machine-readable [inventory](window_recovery_manifest_20261025c.json)
records expected frozen hashes, actual present hashes and availability for68
late items. It is a targeted late-file inventory, not the entire repository.
The principal late source SRE1–6, BCE, the RTB source and complete audit,
QFH/OSD source proofs, HKS source, GSF/GSL sources, and many Galilean-current
sources were recovered exactly. Available audit reports retain their own
frozen source hashes and limitations. Separate LLM review is scrutiny, not
formal certification or external expert review.

[Partial SRE review excerpts](recovery_sre_audit_fragments_20261025c.md)
are explicitly PARTIAL. The complete final SRE/BCE audit was reported with
NO_GAP_FOUND in-window at blobc0631ce4086d4b281b8c2faa909b068dc3464753,
but its full bytes were not recovered. The excerpts and reviewer completion
messages must not be represented as that complete report. Root additionally
read the complete recovered SRE source during closeout; this is self-checking,
not a substitute independent whole audit.

The signed-transport [recovery note](signed_transport_recovery_provenance_20261026.md)
and [detailed provenance](signed_transport_recovery_provenance_20261026.json)
retain the historical review scopes and supporting dependency losses. Their
presence fields are dated intermediate inventories; the global inventory
above is the final reconciliation.

## Unavailable exact full files

The following files were reported written during the window, but exact full
bytes are unavailable in the closeout snapshot. Most audit rows have an
in-window NO_GAP_FOUND completion message with the shown frozen hash; that
historical attestation is retained, but is not a recovered full report.
CFR and the tube-capacity corollary were author-checked/conditional rather
than independently completed whole reviews. No target resolution was reported.

| Missing file | Expected frozen Git blob |
| --- | --- |
| `one_sided_defect_holder_audit_20261025c.md` | `0f3c3a8edac79911dcbfa809d059082066228b19` |
| `quadratic_form_holder_criterion_audit_20261025c.md` | `1731b526eddb54ec406eb4263416b37fb8b9d88a` |
| `actual_law_spatial_label_charge_audit_20261025c.md` | `d00fcbf60975a16e5dfe7658fee1544acc244d98` |
| `geometric_shell_focus_integrability_audit_20261025c.md` | `695f063d71c70f048be2e18d123e7a185ec0cd87` |
| `geometric_shell_singular_stationary_limit_audit_20261025c.md` | `eab47c62d5abc79909352c0546828f2aec76e9bc` |
| `fractional_potential_transport_commutator_audit_20261025c.md` | `25a12b4719e0a39278dc18946b73dbef658f011c` |
| `single_reset_entropy_transfer_audit_20261025c.md` | `c0631ce4086d4b281b8c2faa909b068dc3464753` |
| `convex_flux_reset_realization_20261025c.md` | `89e1e90d709230eae737c13702308928f6a827f2` |
| `hard_killed_spread_cutoff_audit_20261025c.md` | `9723a040745d5d8bbd3420ab95500765e89770ae` |
| `time_weighted_spread_cutoff_20261025c.md` | `b5e97d478923fbf4b42c854aaee74c0e3a6a1557` |
| `time_weighted_spread_cutoff_audit_20261025c.md` | `e6fc55f9c54716c559dc2366704f747b6d5b7a0b` |
| `spread_cutoff_tube_capacity_20261025c.md` | `UNKNOWN` |
| `convex_pair_killed_cutoff_20261025c.md` | `3f4c631424a2628a26af9093506867cd33a12f5a` |
| `direct_cutoff_concentration_refinement_20261025c.md` | `46df04e566ed6d3123a6fb68b26d12d855fe15c1` |
| `direct_cutoff_concentration_audit_20261025c.md` | `272c28a928189416aa1b61651359e24d20b940b3` |
| `renewal_lorentz_concentration_20261025c.md` | `ad17153e7fb01cc67a9360b4aace6ca905905260` |
| `pressure_trace_martingale_values_20261025c.md` | `1925f3fd7de45697200dbabef927830e02c1bff8` |
| `pressure_trace_martingale_values_audit_20261025c.md` | `044e94f5f2a2004d71ec61dfed2af82c801b07f5` |
| `galilean_velocity_potential_geometry_20261025c.md` | `f5962b505c937e639335687f06918ad845c0a343` |
| `galilean_velocity_potential_geometry_audit_20261025c.md` | `e97fe3458eded0575138c1c4902e3a3d73d23008` |
| `galilean_record_joint_bv_audit_20261025c.md` | `7da3fe5a9fe4836e496c9fbbcec4cda1fcafbf12` |
| `galilean_record_uniform_integrability_audit_20261025c.md` | `2497aef31dd63b5cf1c9b12d431926b326ce9a68` |

## Earlier version retained, with known difference

| File | Present blob | Final recorded blob |
| --- | --- | --- |
| `galilean_pressure_reset_audit_20261025c.md` | `d494a4e6a87aad97848379d7a5d44ffdfd4544e3` | `4c608342682cf455f7fb5dbea479ebf44cf0a380` |

The GPR audit's missing final appendix checked the added absolute-physical-clock
convention. Its earlier complete forward-law audit remains available. GJB was
subsequently recovered at its exact final reviewed hash c3a18a06820a839d5be8eda531e5ba3be6fc829a,
including the gate/survival factor in the straight-path example; it is no longer
an earlier-version recovery gap.

HKS's restored final concentration paragraph cites the missing DCR threshold
calculation. Its exact source and historical review are retained, but the
restored files alone should not be described as reproducing every lost
supporting derivation. The same caution applies wherever a surviving frozen
note cites an unavailable source in the inventory above.

The [audit recovery manifest](audit_cantor_recovery_manifest_20261026.json)
preserves the reviewer's exact availability/provenance inventory. Some fields
record intermediate observations; this global reconciliation is later. All
reviewers and authors finished recovery and froze their files before the final
snapshot. No CFR/BFC whole audit was performed before the research deadline.

## Continuation and preservation limitation

The unrestricted Holder target remains unresolved. The immediate research
front is preserved in checkpoint.md, the SRE source, and the complete
conditional RTB source/audit. It still requires a uniform translation modulus
for the SAME joint-clock reset records and a justified positive crossing
success probability. Historical partial results do not discharge these gaps.

The final response reports commit/push status separately. This record is an
honest loss inventory: exact recovered proofs are preserved, unavailable full
files are not fabricated, and a later continuation must reread the surviving
proofs and repair missing evidence before relying on it.
