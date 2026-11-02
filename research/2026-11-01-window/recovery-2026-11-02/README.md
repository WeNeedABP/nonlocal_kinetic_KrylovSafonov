# Recovery and complete repository preservation — 2 November 2026

This is a recovery operation requested after the completed research window. It does not restart the window or change the unresolved mathematical conclusion.

The final research commit `83d314a129743970505c21e1cce96b93c5e002a5` and its complete tree were intact on `main`. The available workspace had reverted to an older partial copy. Recovery restored 241 missing files and replaced 16 older or extra-newline copies from the exact Git blobs; all 257 restored files passed byte-level Git-blob SHA checks. All 573 materialized canonical files matched that published tree before this archive was added.

An independent inventory checked 351 distinct surviving source variants against the initial tree and all twelve published milestone trees. Of these, 341 already occur in published history, six differ only by an extra trailing newline, and the following four intermediate drafts were not found in that published history. Their exact bytes are preserved here; the later audited files at their original paths remain canonical.

## Superseded intermediate drafts

These are archival drafts, not newly established results. Their mathematical content has not been promoted over the canonical versions.

| Recovered draft | Original Git-blob SHA |
|---|---|
| [lower_activity_global_receiver_future_values.md](intermediate_drafts/lower_activity_global_receiver_future_values.md) | `ebd34edac0c72fc15e2305bbb83d0f2acb189549` |
| [direct_hps_allorders_spatial_gain.md](intermediate_drafts/direct_hps_allorders_spatial_gain.md) | `be4ab67aaea8b947b2dfd754303a806cea83ad02` |
| [stable_diagnostic_conditional_palm_energy.md](intermediate_drafts/stable_diagnostic_conditional_palm_energy.md) | `51e40daf7a6e8fc19dae7ac57dca9cae701d332b` |
| [carrier_packing_moving_terminal_palm_energy.md](intermediate_drafts/carrier_packing_moving_terminal_palm_energy.md) | `fb7b0ed608c35cf8e098c3194f4fedf99f2ef70a` |

## Publication and recovery evidence

- [Recovery manifest](recovery_manifest.json): restored/verified canonical files, exact draft hashes and publication metadata.
- [Independent provenance inventory](provenance_report.json): comparison with published historical trees.
- [Final research verification recovered from this conversation](milestone12_verification_from_conversation.json).
- `publication_metadata/`: every surviving external milestone manifest (2–5), plus the surviving milestone5 tree-write payload. Duplicate source copies in those snapshots are retained in Git history and are reconstructible from their blob hashes.

The main overview, authoritative target, final checkpoint, proofs, audits, code and computational outputs remain in their established locations. The root checkpoint records the recovery without changing the completed eight-hour window. No unrelated upstream file is removed or replaced.
