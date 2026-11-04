# Workspace recovery — 4 November 2026

Recovery began at **08:30:32 CET / 07:30:32 UTC** in response to the request
to recover and save everything to the repository. This is preservation work;
the completed eight-hour research window and its mathematical status remain
unchanged. The unrestricted target is still unresolved.

## What was recovered

The restored executor contained an older, selective working copy whose status
stopped at milestone three. The final published research was intact at commit
`9b123a05cd4bb4c34bf60342fd8365dc355758c4`, tree
`88c060e29ec12b4a1e799f96f993e70711938fe3`.

Before refreshing any restored source, the recovery archive preserved all
**169 available research files**, comprising 160 files in the old local
repository materialization and all nine files in `research_sync/`. Their total
original file content is **7,636,454 bytes**. The archive also retains the one
generated Python bytecode file so that the captured snapshot is byte-exact;
that cache is not promoted to an active research source.

Comparison with the final published commit found:

| Restored content | Count | Treatment |
|---|---:|---|
| Repository files already byte-identical to final main | 149 | Preserved; final content retained |
| Older navigation and publication-state files | 6 | Archived exactly, then refreshed from final main |
| Inherited notes with one extra trailing LF | 4 | Original bytes archived; published mathematical content retained |
| Generated Python bytecode file | 1 | Preserved inside the archive |
| Publication recovery files outside the repository | 9 | Preserved inside the archive |

The three full-content publication snapshots contain **107 distinct versions
across 97 paths**. Their summary-prefix files and recursive tree records are
also retained. Five scientific notes that postdated the restored milestone-three
tree were checked against final main; all were already present with their exact
local hashes. No otherwise-unpublished mathematical draft was found in the
available restored workspace.

## Final research restored and checked

The local materialization was refreshed from the immutable final research
commit. All **238 files** in `research/2026-11-03-evening/` are now available
locally, together with the seven root/inherited files that needed refreshing.
Of these 245 targets, 148 were downloaded and 97 were already exact. Every
target was checked against its published Git blob hash after restoration.

An independent read-only check confirmed the final HGR, TCO, LFR, ORF and audit
files; all 222 unique same-directory links in the final source index resolve,
and all 25 source/audit hash pairs in its final milestone section match the
published tree. Historical SVH versions are explicitly reconciled by the
existing scope-revision paragraph. No mathematical result was changed by this
recovery.

The exact authoritative target remains in
[launch_message.txt](../../launch_message.txt) and
[checkpoint.md](../../checkpoint.md). Its retained target-block SHA256 is
`6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64`.

## Preserved files

- [restored_workspace.tar.xz](restored_workspace.tar.xz): exact restored
  snapshot, including all nine external recovery records.
- [restored_workspace_manifest.json](restored_workspace_manifest.json): each
  original path, byte count, SHA256, Git blob hash and comparison with final main.
- [publication_snapshot_inventory.json](publication_snapshot_inventory.json):
  the 107 embedded historical file versions and their content hashes.
- [final_research_manifest.json](final_research_manifest.json): the 245 restored
  targets and their hashes at the immutable final research commit. Navigation
  metadata receives a recovery annotation in the commit containing this record.
- [archive_verification.json](archive_verification.json): archive identity and
  the completed per-entry decompression/hash verification.
- [recovery_receipt.json](recovery_receipt.json): the preserved research head,
  restoration counts, archive identity and scope of this recovery.

The archive is 905,176 bytes. Its SHA256 is
`8e76720b4b35e334aee0f8c6d84a9dc51a76003918fee0c387cf7c49d249cdc3`.
Every extracted entry was checked against the original manifest before upload;
the uploaded archive's Git blob is
`d1b0d050229b3c07d865d1bb5e579ccae9794c9a`.

To inspect the historical snapshot, extract it into a separate empty directory:

```sh
mkdir recovered_snapshot
tar -xJf restored_workspace.tar.xz -C recovered_snapshot
```

The archive intentionally contains the earlier restored working state. The
repository's current overview, checkpoint and proof files remain the research
continuation source. The recovery commit is the commit containing this record;
it preserves the final research tree and adds only preservation artifacts and
recovery-status annotations. Publication uses an expected-head non-force update
and a fresh remote readback. The local directory remains a selective
materialization, rather than a complete Git checkout.
