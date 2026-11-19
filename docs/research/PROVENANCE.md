# Current integration provenance — 19 November 2026

The [integration report](integration-2026-11-19/README.md), [input snapshot](integration-2026-11-19/snapshot.json), [602-file addition manifest](integration-2026-11-19/files.jsonl), and [exact version overlay](integration-2026-11-19/preservation.json) record all five branch tips inspected for this merge.

The full original main tree is the preservation base. New research subtrees keep their exact Git objects, paths and modes. Main's independent afternoon window is retained. Each replaced main navigation/tool version, both research-tip root navigation sets, and the older afternoon index inherited by both research branches have explicit archival destinations. Merge parents retain all original commits; no history is squashed or force-updated.

The existing 6 November catalog had seven historical navigation versions without recognized mappings after later work. Their exact source blobs are now explicitly archived and mapped from the already recorded recovery integration tip `cb6e8a7`; the old catalog bytes remain unchanged. Original main SUMMARY's append-only repeated/backticked records are preserved whole, while the new current SUMMARY uses unique valid paths/hashes required by the existing recovery verifier.

The [19 November catalog](catalog-2026-11-19-integrated/README.md) names its immutable input payload. All older catalogs and the 54-claim 6 November claims.json retain their historical scope. New source-reported summaries are imported into the dated catalog, including the morning proof/scope/review format; no written review is promoted to formal verification.

The older deleted-branch recovery boundary below remains a separate historical limitation. This integration covers every branch tip visible in the recorded snapshot; it cannot establish the existence or contents of unknown deleted commits or unpublished local work. Existing branch refs are left for the user's later deletion after the published ancestry verification.

---

## Earlier preservation record

# Provenance and preservation

## Latest recovery — 6 November 2026

Seven original branch commits through `b84ef4c26ed4f389b0c84f55ad7003303ccbf232` are reconnected with organized main `c747b08b2d998cc936ae8bfee9d74942d7809563`. They share ancestor `8a4de38661f3fbb25ac5ae613f63a1bc90751685`; the research side has seven commits and the organization side has two. The recovery keeps both histories through a merge and retains the organized folder layout.

The branch delta is **121 additions, five navigation modifications and no deletions**. The 97-file research window contains 48 notes and 43 audits, plus six target/navigation/initial records. Its 24-file milestone-two catalog is frozen at `959cde9`. Current navigation records the latest recovered mathematical scopes; the target remains unresolved.

All 5,300 organized-main files and all 5,388 recovered-tip files have exact preserved versions. The [recovery report](recovery-2026-11-06/README.md), [seven-commit list](recovery-2026-11-06/commits.json), [delta manifest](recovery-2026-11-06/files.jsonl), and [exact navigation version map](recovery-2026-11-06/preservation.json) make the integration reviewable. The [recovery catalog](catalog-2026-11-06-recovered/README.md) inventories the integrated payload; both older catalogs remain available.

**Recovery boundary:** the known tip was a mid-window milestone and explicitly said research was continuing. Only seven of the estimated 10–15 commits could be identified. No successor was found through accessible refs, PR history, workflow/release records or commit searches; the connector could not read repository events and personal context was disabled. These limits do not prove that later commits never existed. A later hash or surviving clone may extend recovery. Original active/deadline text is preserved as history, without declaring the window closed or renewing it.

## Historical source and cleanup baselines

The original scientific catalog is based on the complete research snapshot at
`63db8e10ba659bfc621ec38b95b4eaa33ad7ee22`. A later, user-requested physical
cleanup uses merged main `8a4de38661f3fbb25ac5ae613f63a1bc90751685`, tree
`09727a198c0d232c3584ea1e38d64c674f5f6241`, as its 5,267-file baseline.
Every file from that baseline retains an individual exact preserved copy;
the [migration manifest](migration-2026-11-05/README.md) records its location.
The complete pre-cleanup version of this document is also archived. The mathematical target remains
unresolved. The 4 November window was closed; the recovered 5–6 November tip does not establish closure of its later window. For the research
conclusions, start with [current state](CURRENT_STATE.md), then the exact
source and audit for the result you intend to use.

This document records the source baseline and preservation contract. The
existing [publication record](PUBLICATION.json) concerns the earlier navigation
organization; it is retained as historical evidence. Historical cleanup checks
are documented in [the migration guide](migration-2026-11-05/README.md).
Neither record should be interpreted as a new mathematical certification.

## The later backup is part of the research record

The original main baseline is an ancestor of the final backup. There is no
divergent research conflict to resolve:

| Snapshot | Commit | Git tree |
|---|---|---|
| Original main baseline | `3a339cb02ff17627835fc1773b24c6b6ffbb56cd` | `bd96712cad5a9e3410352d79e960a83e6905e0ce` |
| First late-window backup | `cb29b2c7eb06ffe3ae3527554e235360230a8cb4` | `39e4e9bf8c5bf12d24bce343e95ce8b3472e96c0` |
| Final late-window backup; catalog baseline | `63db8e10ba659bfc621ec38b95b4eaa33ad7ee22` | `2375bb6fc311a3b1aa804a763b3745ba4223155f` |

That 4 November backup is **two commits ahead of its original main baseline and zero
behind**. Its branch name at inspection was
`research/2026-11-04-window-child-backup-1530`. The two commits add **76 files:
70 Markdown notes and six JSON records**, all in
`research/2026-11-04-window/`. Complete, nontruncated recursive Git trees
confirmed that every inherited file retained its path, blob, mode and type.
There were no deletions or changes to inherited files. See the
[immutable comparison](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/compare/3a339cb02ff17627835fc1773b24c6b6ffbb56cd...63db8e10ba659bfc621ec38b95b4eaa33ad7ee22)
and the
[backup publication record](../../research/2026-11-04-window/regularization_backup_publication.md).

Those additions matter to the scientific handoff. The backup deliberately
left root navigation and the earlier window index unchanged. The
[final backup overview](../../research/2026-11-04-window/regularization_backup_overview.md)
and
[final backup checkpoint](../../research/2026-11-04-window/regularization_backup_checkpoint.md)
therefore contain later results and closure information than the old root
documents. The parent drafts preserved as
`regularization_preserved_root_checkpoint.md` and
`regularization_preserved_publication_log.md` remain historical drafts.

## What was checked

The [catalog snapshot](catalog/snapshot.json) identifies the immutable input
and all [catalog shards](catalog/README.md). An independent inventory check
compared every catalog row with the complete backup tree.

| Baseline check | Result |
|---|---:|
| File paths on original main | 5,153 |
| File paths in the final backup | 5,229 |
| New backup paths | 76 |
| Inherited file changes or deletions | 0 |
| Unique catalog paths | 5,229 |
| Catalog blob, mode, type or size discrepancies | 0 |
| Source indexes imported and hash-checked | 18 |
| Unavailable source indexes | 0 |

The backup's
[final manifest](../../research/2026-11-04-window/regularization_backup_final_manifest.json)
lists 75 files and explicitly excludes itself. All 75 listed blob hashes and
byte sizes match the final backup tree; the manifest itself is the 76th added
file. The exact text between the target markers in the backup checkpoint was
also compared with [launch_message.txt](../../launch_message.txt) and is
identical. This checks the preserved target statement, not a proof of it.

## Earlier navigation archive: three originals from the research snapshot

The earlier navigation organization replaced `README.md`, `SUMMARY.md` and
`checkpoint.md`. Their complete original contents remain unchanged under
`docs/research/archive/2026-11-04-main/`. This is the older version layer used
by the frozen 5,229-file catalog. The physical cleanup separately archives
every maintained file it edits under
`docs/research/archive/2026-11-05-before-cleanup/`, with exact path/hash records
in its manifest. Ordinary research moves preserve the original blobs.

| Original document | Exact archival copy | Original Git blob |
|---|---|---|
| `README.md` | [README.md](archive/2026-11-04-main/README.md) | `890a994e082ab5666aba10e71e531cef896f7f6e` |
| `SUMMARY.md` | [SUMMARY.md](archive/2026-11-04-main/SUMMARY.md) | `8acf5e0306c9cd9ec6b725808de54d7b4ddb17a0` |
| `checkpoint.md` | [checkpoint.md](archive/2026-11-04-main/checkpoint.md) | `02a5e862425455b3dafb8fce520db81ab296236f` |

The archival copies intentionally retain their original relative links.
Interpret those links from the **repository root**, where the files originally
lived. To browse the originals with the correct link context, use their
immutable original locations:
[README](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/3a339cb02ff17627835fc1773b24c6b6ffbb56cd/README.md),
[SUMMARY](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/3a339cb02ff17627835fc1773b24c6b6ffbb56cd/SUMMARY.md)
and
[checkpoint](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/3a339cb02ff17627835fc1773b24c6b6ffbb56cd/checkpoint.md).
Rewriting these archival links would change the preserved original bytes.

The [catalog preservation tool](../../tools/research_index.py) resolves each
source by its recorded hash, using its older navigation archive when needed
and the physical migration map for moved objects. It does not substitute a
newer document merely because the filename is unchanged. The
[full migration verifier](../../tools/repository_layout.py) separately checks
all 5,267 pre-cleanup files, unique destinations, blob/mode/type equality and
the reconstructed original Git tree. Commit ancestry and remote publication
are checked separately.

## Duplicate files and earlier recovery records remain meaningful

The frozen scientific baseline has **5,229 paths containing 5,212 distinct blob objects**:
13 groups share identical blobs, accounting for 17 additional path
occurrences. These paths are retained. Reproduction scripts, repeated outputs
and historical copies can have identical bytes while documenting different
events or locations.

Earlier preservation work remains accessible in its original context:

| Record | What it preserves |
|---|---|
| [29 October consolidation](../../research/2026-10-29-branch-consolidation/README.md) | Both earlier research histories and all six original versions of the three conflicting root documents. Its archived root files also retain their original link context. |
| [2 November recovery](../../research/2026-11-01-window/recovery-2026-11-02/README.md) | Restored canonical files, publication metadata and four explicitly superseded intermediate drafts. |
| [4 November recovery](../../research/2026-11-04-recovery/README.md) | An older restored workspace snapshot, its exact archive and manifests, and verification against the final prior research window. |
| [Historical snapshot tooling](../../research/2026-10-29-window/preservation/README.md) | Earlier scripts and inputs that wrote historical checkpoint states. They are archival tooling, not the maintenance command for the current navigation. |

The present organization does not reclassify archived drafts as established
results. It also does not claim to have independently re-proved every
inherited theorem or decompressed and checked every binary archive again.
The final backup explicitly excludes one unconfirmed late candidate save;
no recovery of that unavailable payload is claimed.

## Known numerical archive gap predates this organization

The
[numerical archive status](../../research/legacy-root/session-records/numeric_archive_upload_status_20261027a.md)
records an intentionally partial upload: **143 of 167 binary parts** are in
`experiments/legacy-root/numeric_archive_20261027a/`. The current baseline tree confirms the 143
present parts. The absent parts are **0115–0123 and 0152–0166**, totaling
**2,105,064 bytes**. Their identities remain in the
[pending-parts record](../../experiments/legacy-root/recovery_20261028/pending_archive_parts.json).

The historical record states that the user declined the further transfer.
This organization preserves the existing parts and their status; it does not
retry that transfer or replace original outputs with regenerated data. The
**repository-only numerical archive is not restorable** while those parts are
absent. “All existing repository files preserved” must not be read as “every
historical output was completely uploaded.”

## Coverage and interpretation limits

The original catalog covers every path in its frozen scientific baseline; the later migration manifest separately covers all 5,267 pre-cleanup files. Its text is a retrieval aid:

- **4,424 paths** have imported summaries from the 18 frozen source indexes.
- **86 additional paths** have explicitly labeled source-header excerpts,
  including all 70 Markdown additions from the late backup.
- **719 paths** have inventory metadata without either kind of excerpt.
- There are **4,550 imported summary entries**: 4,527 recorded target hashes
  match the selected snapshot and 23 refer to different versions.

The different-version entries remain preserved as historical evidence.
A matching hash establishes which bytes an index describes; it does not
establish current review status or mathematical truth. An unchanged source
can still say “audit requested” while a later separate audit records a
completed review. Header excerpts can carry the same historical wording.

Use the maintained [research navigation](README.md) and
[current state](CURRENT_STATE.md) to select a route, then inspect the complete
source and its relevant audit. The catalog retains provenance so those
judgments remain reviewable.
