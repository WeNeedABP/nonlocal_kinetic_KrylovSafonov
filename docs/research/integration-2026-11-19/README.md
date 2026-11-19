# Branch integration and preservation — 19 November 2026

This integration combines every branch tip visible in the recorded inventory into main while preserving existing repository structure, all source versions, and Git history. The [research frontier](RESEARCH_FRONTIER.md) records the mathematical synthesis. The unrestricted target remains OPEN.

## Exact source boundaries

| Branch | Input commit | Files in complete source tree | Treatment |
|---|---|---:|---|
| `main` | `da2eb315fe6bf071c5ed886ea092eadf9d1b9da7` | 8,655 | Preservation base; 13 independent main commits retained |
| `recovery/integrate-native-overlap-2026-11-06` | `cb6e8a7ba09fe00082f28f9e55929dcd68931331` | 5,484 | Already an ancestor of original main |
| `recovery/native-overlap-2026-11-06` | `b84ef4c26ed4f389b0c84f55ad7003303ccbf232` | 5,388 | Already an ancestor of original main |
| `research/2026-11-18-late-continuation` | `58482afd6e5d44c392ac7366aed5ec78f7a97da8` | 8,671 | All 312 new files retained; ancestor of morning tip |
| `research/2026-11-19-morning-continuation` | `393ad2a2350cc0a40926cce1cfc1db86b02f1de3` | 8,961 | All 290 additional files retained; merge parent includes all 29 research commits |

The research branches diverged from main at `5d2ae5fd7aec1f5b8a934a75274aeae9fe74bbe2`. Main has 296 research files absent from the newer branches. These stay unchanged, alongside the 602 branch additions. GitHub's comparison file list stopped at 300 entries; integration instead uses complete, untruncated recursive trees and reconstructs their actual Git tree identities. The tree endpoint's top-level SHA echoed the requested commit, so actual root identities are obtained independently from each Git commit's `tree.sha`.

## Preservation decisions

- Use the complete original main tree as the base; reuse exact Git objects for the two new dated research subtrees. No historical research, numerical output or catalog is edited or deleted.
- Preserve every replaced main navigation/tool version under `docs/research/archive/2026-11-19-before-integration-main/`.
- Preserve both research-tip root README, SUMMARY and checkpoint versions under `docs/research/archive/2026-11-19-branch-tips/nov18/` and `nov19/`.
- Keep main's later afternoon source index at its current path; preserve the earlier index inherited by both research branches under the shared branch-tip archive.
- Preserve seven missing historical catalog navigation mappings under `docs/research/archive/2026-11-06-catalog-navigation/`, using their exact blobs from recovery integration tip `cb6e8a7`. Existing inherited copies remain untouched.
- Connect original main and the latest research tip with a merge commit. Nov18 is already an ancestor of Nov19; both recovery tips are already ancestors of original main. Original commits remain reachable from the integrated history.

The [snapshot](snapshot.json) fixes all five source commits, their actual tree hashes and file counts. The [addition manifest](files.jsonl) records all 602 imported paths, hashes, modes, sizes and source commits. The [preservation overlay](preservation.json) records every original-path/version destination. An identical blob at two original paths retains distinct path provenance. Repeated attestations of the same path/version use one explicit archival destination.

## Navigation and research recording

Current README, SUMMARY, checkpoint and maintained ledgers reconcile all three windows. The exact marked target is unchanged. The whole original append-only main summary is archived; the current summary has unique unquoted FILE/SOURCE_HASH records accepted by the existing recovery checker. The index importer now recognizes proof/scope/independent-review bullet entries in the morning source index, while retaining historical formats and separate versions.

The [19 November catalog](../catalog-2026-11-19-integrated/README.md) inventories its explicitly identified immutable integration payload. The catalog and verification receipt are added afterward and are described separately; the catalog does not claim to inventory its own final files. Every historical catalog and the 6 November claims.json retains its original bytes and scope. A matching source hash means exact byte identity, not mathematical truth.

## Verification and publication

The [verification receipt](verification.json) records the checked payload commit/tree, complete branch preservation, ancestry evidence, historical verifiers, exact target equality and current source-index checks. It also records the catalogue verification. The final publication is reviewable through the merge history and pull request; no branch is deleted by this task.

In a complete Git checkout, run:

```bash
python tools/repository_layout.py verify
python tools/research_index.py verify
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-05-milestone2
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-19-integrated
python tools/verify_recovery.py
python tools/verify_integration.py
```

Connector-only checks use complete tree JSON inputs and independently fetched commit identities. Ancestry is checked separately against GitHub and can be supplied as an exact comparison receipt; it is never inferred from file hashes. The local working materialization is selective, so the checks refer to complete Git inventories, not a claim of a complete offline clone.

Before deleting a source branch later, check that its current tip is an ancestor of the then-current main. The recorded input tips are preserved, but a branch that gains new commits needs a fresh check. This integration covers all currently visible branch records, not unknown deleted commits, unpublished work or a claimed recovery of missing historical experiment uploads. Historical active-window language is not new authorization.
