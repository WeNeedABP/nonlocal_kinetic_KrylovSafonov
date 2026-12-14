# Branch integration — 14 December 2026

This integration brings the remaining simplex-reserve commit into `main` while
retaining the current research narrative and every input version. It adds nine
research notes, six written audits, two provenance records, and six exact
pre-continuation archive files. Eight conflicting navigation versions are
preserved as exact historical copies. The original branches remain available.

## Source branches

| Branch | Source commit | State before this integration |
| --- | --- | --- |
| `main` | [`38d6b5ad`](https://github.com/WeNeedABP/nonlocal_kinetic_KrylovSafonov/commit/38d6b5ad9bbb30f18ec42aa48e7676c974f0f517) | Main baseline |
| `research/2026-11-23-selected-repair` | [`cb0fef11`](https://github.com/WeNeedABP/nonlocal_kinetic_KrylovSafonov/commit/cb0fef1121a04a960378e52bae2e9d1899d216bd) | Already included in main |
| `research/2026-11-24-simplex-reserve` | [`bc51d718`](https://github.com/WeNeedABP/nonlocal_kinetic_KrylovSafonov/commit/bc51d71820b10864d9bdd4e217ffb9b53e21ee88) | One outstanding commit, integrated here |
| `research/2026-11-24-two-slot-reserve` | [`7d34b41d`](https://github.com/WeNeedABP/nonlocal_kinetic_KrylovSafonov/commit/7d34b41dbbc504cb095077e75e19969dcf56d579) | Already included in main |
| `research/2026-12-11-kinetic-continuation` | [`c895129a`](https://github.com/WeNeedABP/nonlocal_kinetic_KrylovSafonov/commit/c895129a1a3a4b6b44584e9148f9f3673fba10b1) | Already included in main |

The [snapshot](snapshot.json) records complete source-tree identities, file
counts, every imported path and blob, and the pinned main and incoming commits.
The [preservation overlay](preservation.json) records all archive destinations,
original paths, source commits, Git blob identities, modes, and sizes. It is
registered in `tools/repository_layout.py`; the inherited migration identity is
retained, and `current_repository` identifies the current GitHub owner.

## Two distinct 24 November research records

The two runs use the same research directory but have separate recorded windows
and source laws. Their acronyms, audit verdicts, and remaining obligations must
be read in their original scope:

- [Existing reserve source index](../../../research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md):
  24 November 16:03:01 UTC to 25 November 02:03:01 UTC; preserved unchanged.
- [Simplex source index](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md):
  24 November 16:50:06 UTC to 25 November 02:50:06 UTC; preserved unchanged.
- [Simplex research overview](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/research/2026-11-24-two-slot-reserve/README.md).

The simplex index retains its original repository paths and exact hashes.
Its research notes, audits, and provenance records now exist at those original
paths. Its historical README hash resolves to the archived simplex overview
through the preservation overlay. Historical `ACTIVE_RESEARCH` labels and
deadlines remain records of earlier work. The merge does not reinterpret
mathematical claims or resume research.

## Conflict resolution

Current `checkpoint.md`, `docs/research/APPROACHES.md`,
`docs/research/CURRENT_STATE.md`, `docs/research/OPEN_PROBLEMS.md`, and the
existing reserve README and SOURCE_INDEX remain byte-for-byte identical to
main. The root README and SUMMARY gain integration navigation while preserving
their existing research content. Their original main versions and the original
layout tool are archived before the small navigation and registration edits.

| Incoming original path | Exact preserved version |
| --- | --- |
| `README.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/README.md) |
| `SUMMARY.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/SUMMARY.md) |
| `checkpoint.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/checkpoint.md) |
| `docs/research/APPROACHES.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/docs/research/APPROACHES.md) |
| `docs/research/CURRENT_STATE.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/docs/research/CURRENT_STATE.md) |
| `docs/research/OPEN_PROBLEMS.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/docs/research/OPEN_PROBLEMS.md) |
| `research/2026-11-24-two-slot-reserve/README.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/research/2026-11-24-two-slot-reserve/README.md) |
| `research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md` | [Archived copy](../../../docs/research/archive/2026-12-14-before-branch-merge/simplex-bc51d718/research/2026-11-24-two-slot-reserve/SOURCE_INDEX.md) |

## Imported research files

These files are copied unchanged from `bc51d718`. Exact blob identities are
listed in the snapshot. The six pre-continuation archive files also retain
their original paths and provenance, including copies whose bytes match an
archive from another run.

| File | Git blob |
| --- | --- |
| [audits/repository_audit_simplex_completion.md](../../../research/2026-11-24-two-slot-reserve/audits/repository_audit_simplex_completion.md) | `e51b7be799d4f76d4bbe489732c215fd044159ba` |
| [audits/root_audit_binary_allocation_and_finite_shift_credit.md](../../../research/2026-11-24-two-slot-reserve/audits/root_audit_binary_allocation_and_finite_shift_credit.md) | `e6ed41714528e744296f9b08fb7e3dfa84ccc954` |
| [audits/root_audit_resonant_shell_variance_obstruction.md](../../../research/2026-11-24-two-slot-reserve/audits/root_audit_resonant_shell_variance_obstruction.md) | `64587fae3e60b9db2e67230d1a4d9da69a244466` |
| [audits/root_audit_simplex_receiver_and_soft_rare_calibration.md](../../../research/2026-11-24-two-slot-reserve/audits/root_audit_simplex_receiver_and_soft_rare_calibration.md) | `11be3d1ac40ba8f414495d63c3a22ef584f2b65f` |
| [audits/root_audit_small_gray_cluster_obstruction.md](../../../research/2026-11-24-two-slot-reserve/audits/root_audit_small_gray_cluster_obstruction.md) | `e3d19dc5596f26cfeaed012e0766fce2a7f5584a` |
| [audits/root_audit_two_atom_enhanced_stable_reserve.md](../../../research/2026-11-24-two-slot-reserve/audits/root_audit_two_atom_enhanced_stable_reserve.md) | `f3889e18d6b3fde670d2b3fc1fe8a04da9652f43` |
| [notes/challenge_simplex_coupled_receiver_relaxation.md](../../../research/2026-11-24-two-slot-reserve/notes/challenge_simplex_coupled_receiver_relaxation.md) | `97fd9e363bef586c86497583001e41d66cae984c` |
| [notes/challenge_small_gray_isolated_cluster_obstruction.md](../../../research/2026-11-24-two-slot-reserve/notes/challenge_small_gray_isolated_cluster_obstruction.md) | `b12788ed9342dc4823b4641268c6d3404b469340` |
| [notes/challenge_soft_rare_simplex_complementary_credit.md](../../../research/2026-11-24-two-slot-reserve/notes/challenge_soft_rare_simplex_complementary_credit.md) | `a22c1a5a11b94c90086e0d35d31a1874ed38c1c4` |
| [notes/occupation_complete_entropy_current_and_signed_replenishment.md](../../../research/2026-11-24-two-slot-reserve/notes/occupation_complete_entropy_current_and_signed_replenishment.md) | `b9e995c5e969aa95c4e1843b6db09309ef9d0d03` |
| [notes/occupation_resonant_shell_variance_telescope_obstruction.md](../../../research/2026-11-24-two-slot-reserve/notes/occupation_resonant_shell_variance_telescope_obstruction.md) | `6f0ee162f5a82684046ab1c6abddfc1b1d56fb71` |
| [notes/reserve_binary_high_response_cross_color_joint.md](../../../research/2026-11-24-two-slot-reserve/notes/reserve_binary_high_response_cross_color_joint.md) | `0eaa652c48043ef72b0ef78a835059e8ed78bd8a` |
| [notes/reserve_finite_shift_one_sided_receiving_credit.md](../../../research/2026-11-24-two-slot-reserve/notes/reserve_finite_shift_one_sided_receiving_credit.md) | `a1448e6a526cc5ac742a0b7d36022bf93183548a` |
| [notes/reserve_two_atom_complete_binary_enhanced_stable_bound.md](../../../research/2026-11-24-two-slot-reserve/notes/reserve_two_atom_complete_binary_enhanced_stable_bound.md) | `9443197870f3d9825e2014edd976e887bb4e04bb` |
| [notes/root_simplex_completion_and_native_history_transfer.md](../../../research/2026-11-24-two-slot-reserve/notes/root_simplex_completion_and_native_history_transfer.md) | `75a082771ff9f6ac2ed8a438f46e1dc0532dfeb0` |
| [provenance/navigation_preservation.json](../../../research/2026-11-24-two-slot-reserve/provenance/navigation_preservation.json) | `1f64723d99181a4fb85edbdc3a48393ffff57c5b` |
| [provenance/repository_recovery.json](../../../research/2026-11-24-two-slot-reserve/provenance/repository_recovery.json) | `1e39de8b683be66e7d01e375c2f82e6ac5cd859b` |

## Preservation checks

The merge is checked against complete committed Git trees, including all five
recorded source heads. For each source path, verification follows the registered
exact-hash preservation mapping and compares Git blob identity, mode, type, and
size. It also checks source ancestry, the 23 imported files, all new archive
records, the 18 exact citations in the preserved simplex index, local links in
maintained navigation, and the unchanged authoritative target.

The repository's inherited gates are run on the committed merge candidate:

```bash
python -B tools/verify_integration.py --manifest docs/research/integration-2026-11-23/snapshot.json
python -B tools/verify_integration.py
python -B tools/repository_layout.py verify
python -B tools/verify_recovery.py
python -B tools/test_repository_layout_preservation.py -v
python -B tools/research_index.py verify
python -B tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python -B tools/research_index.py verify --catalog docs/research/catalog-2026-11-19-integrated
```

These checks establish repository preservation and provenance. They do not
independently re-prove the mathematical results in the historical sources.
