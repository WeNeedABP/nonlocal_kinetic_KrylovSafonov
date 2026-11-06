# Deleted-branch recovery — 6 November 2026

**Seven original commits through `b84ef4c26ed4f389b0c84f55ad7003303ccbf232` have been recovered and integrated with the organized repository.** The exact mathematical target remains unresolved. This work restores and reconciles existing sources; it does not start a new research window or certify all proofs.

## Commit history and structural reconciliation

The research branch and organized main share ancestor `8a4de38661f3fbb25ac5ae613f63a1bc90751685`. At inspection, main `c747b08b2d998cc936ae8bfee9d74942d7809563` was two commits ahead of that ancestor; the recovered research tip was seven ahead. The reference `recovery/native-overlap-2026-11-06` already pointed to the seed before this recovery began.

The integration commit uses organized main as its first parent and the recovered tip as its second. This makes all seven original commits part of the combined ancestry, without rebasing, cherry-picking or rewriting their identities. The organized folder structure is retained.

| Original commit | Recorded time (UTC) | Subject |
|---|---|---|
| [`b93ceaa`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/b93ceaa68b314bea64e36961b26708a4cd81d870) | 2026-11-05 21:10:15 | Resume native overlap research with decaying-source barrier and logarithmic collision budget |
| [`959cde9`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/959cde99729f511cc6d5b5e7b9a63c9c71a4cafa) | 2026-11-05 21:44:03 | Pay common-time minimum geometry and audit the covariance observation interface |
| [`6d33790`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/6d33790bb633cf4aac1727c1a0bd931cb95a1c59) | 2026-11-05 21:54:53 | Record the complete tree catalog for the second research milestone |
| [`73db292`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/73db292e6728e12144706dfd6a860388004b0dcb) | 2026-11-05 22:53:03 | Prove exact-time finite projection density and audit native overlap interfaces |
| [`d697a3e`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/d697a3e7897b687764c903a1d6b32534b49413f1) | 2026-11-06 00:12:28 | Prove time-integrated Brownian overlap and retain native curvature and posterior budgets |
| [`52a269c`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/52a269c5a20c075b5b29a2b63eb8a947b72d31ec) | 2026-11-06 00:51:42 | Retain native color time compactness and quantify center work and posterior costs |
| [`b84ef4c`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/b84ef4c26ed4f389b0c84f55ad7003303ccbf232) | 2026-11-06 01:33:32 | Pay scalar outward range and actual source-cohort fidelity with exponential native ledgers |

[Machine-readable commit chain](commits.json) · [Immutable history comparison](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/compare/c747b08b2d998cc936ae8bfee9d74942d7809563...b84ef4c26ed4f389b0c84f55ad7003303ccbf232)

## Recovered content

The complete comparison against the shared ancestor contains **121 additions, five navigation modifications, and no deletions**. All added paths were absent from organized main, so none collides with the physical cleanup.

| Material | Files | Treatment |
|---|---:|---|
| Native-overlap notes | 48 | Exact original blobs at `research/2026-11-05-native-overlap/notes/`. |
| Matching audit records | 43 | Exact original blobs at `research/2026-11-05-native-overlap/audits/`. Some audits cover more than one note. |
| Window navigation, initial-state records and exact target | 6 | Exact original blobs in the recovered window. Historical active/deadline wording is preserved. |
| Milestone-two catalog | 24 | Exact historical snapshot at `docs/research/catalog-2026-11-05-milestone2/`; input commit is `959cde9`. |
| Recovered tip's modified navigation | 5 | Exact originals separately archived; maintained documents reconcile their conclusions with organized main. |

[Recovered window](../../../research/2026-11-05-native-overlap/README.md) · [Original source index](../../../research/2026-11-05-native-overlap/SOURCE_INDEX.md) · [Exact delta manifest](files.jsonl)

The maintained README, summary, checkpoint, current state, results, approaches, open obligations, claim records, timeline, provenance, research index and maintenance instructions now reflect the recovered work. The claim ledger retains all 29 earlier records and adds 25 curated recovered records, for **54** total. The original fifteen restricted Hölder regimes remain distinct from the new auxiliary and conditional results.

The central updates are SOF's paid scalar outward range with endpoint-map regularity still open; NUP/NTR/NEL's common-profile work and remaining reselection scope; QOC's fixed-positive-age spatial fidelity versus QPS/QPE's short-age comparison; QBT's separate ballistic observable bound and unresolved source/noise costs; and GCF/GLC's retained signed drift and height-level payment. See [current state](../CURRENT_STATE.md) and [open obligations](../OPEN_PROBLEMS.md) for exact source/audit links and acceptance criteria.

## Preservation contract

All **5,300 organized-main files** and all **5,388 files at the recovered tip** have exact preserved versions in the integrated tree. These are overlapping source snapshots, not a count of distinct new files. The combined repository preserves each original path's provenance even when two files have identical content.

The frozen [5 November physical migration](../migration-2026-11-05/README.md) still covers the same 5,267 pre-cleanup files. It is unchanged. The new [preservation overlay](preservation.json) records **28 exact versions**:

- 16 navigation/tool originals from organized main, under `docs/research/archive/2026-11-06-before-recovery/`.
- Five navigation originals from recovered tip `b84ef4c`, under `docs/research/archive/2026-11-05-native-overlap-navigation/`.
- Seven superseded milestone-two navigation/index versions, under `docs/research/archive/2026-11-05-milestone2-navigation/`, so its frozen catalog can also verify against the combined tree.

The lookup, export and catalog tools resolve each archived version by its exact path and Git blob hash. They do not substitute current navigation for an older document. Archive contents and historical source indexes retain their original links and hashes; the archive INDEX files provide immutable original URLs.

The [new complete catalog](../catalog-2026-11-06-recovered/README.md) records the immutable integration payload before that catalog and its verification receipt were added. Both older catalogs stay frozen. Catalog excerpts are source-reported navigation, not current proof verdicts; different-version entries remain explicitly historical.

## Verification

From a normal complete Git checkout:

~~~bash
python tools/repository_layout.py verify
python tools/research_index.py verify
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-05-milestone2
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/verify_recovery.py
~~~

The recovery verifier checks the complete main and recovered trees, the exact added-file manifest, archived versions, source/audit identities, current summary hashes, target-block equality and original commit ancestry. The migration verifier reconstructs the pre-cleanup tree and checks its 5,267 files. The catalog checks use their exact frozen versions, including the newly preserved milestone-two originals.

For connector-only verification, `verify_recovery.py` accepts `--tree-json`, `--main-tree-json`, `--recovered-tree-json` and `--skip-ancestry`. This mode requires complete nontruncated inventories, reconstructs both immutable source trees and clearly reports that ancestry must be checked separately. It does not pretend a partial local checkout is complete. The publication receipt records the remote tree and ancestry readback. No numerical experiments or historical publication scripts are executed by these checks.

## Recovery boundary

The user recalled roughly 10–15 deleted commits and supplied `b84ef4c` as an example. **Only seven commits could be identified after the shared ancestor.** Their six mathematical milestones and catalog commit are all preserved.

The original branch is recorded as `research/2026-11-05-native-overlap`. The recovered checkpoint last observed **01:31:09 UTC on 6 November** and says research was continuing toward **06:48:53 UTC**; the commit itself was recorded at 01:33:32 UTC. It is a mid-window milestone, not evidence that the investigation ended there.

Accessible heads, merged PR refs, commit ancestry, associated pull requests, workflow runs, releases and commit searches revealed no later descendant. Commit search omitted even the known seed and therefore cannot prove completeness. Repository events were unavailable through the connector; earlier conversation context was also unavailable. These are retrieval limits, not evidence that later commits never existed.

A later full or abbreviated commit hash, surviving clone/reflog, publication receipt, or PR reference may permit recovery of additional descendants. Do not mark the estimated 10–15 commits as fully recovered or silently claim closure of the research window. The existing numerical archive gap (143 of 167 parts) is a separate older limitation.

[Snapshot and search scope](snapshot.json) · [Maintained provenance](../PROVENANCE.md) · [Current repository entry](../../../README.md)
