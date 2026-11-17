# Repository recovery and integrity check — 17 November 2026

**Result: no missing recorded research artifacts or unique uncommitted local work were found.**

Scope: preservation and checkout recovery following the completed ten-hour research window. The exact target remains **unresolved**, and ORD26 retains its **independent-audit-pending** status. No new mathematical research or proof certification occurred during this check.

## Authoritative snapshot

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`, branch `main`.
- Closing research commit: [`f36c484b0c52868078fbdf9f4ee579695e81073a`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/f36c484b0c52868078fbdf9f4ee579695e81073a).
- Root tree: `de7fb0112fa0ea106d1eeee6da3f63e1c14fd12e`.
- Research baseline: `bcaa06dfac7acafb2a8d45dcef2bbbc588573dc3`.
- Recovery began at 07:31:57 UTC (08:31:57 Europe/Zurich) on 17 November 2026.
- The machine-readable record supplies the observed verification timestamp.

The complete, untruncated remote tree contains **7,479 file paths**, including **433 files** in `research/2026-11-16-evening-continuation/`. Comparison with the 7,046-file baseline found exactly those 433 additions, six updated existing navigation documents, and **zero deletions**. These counts describe the research snapshot before this recovery record was added.

## Evidence checked

| Check | Result |
|---|---|
| Publication history | All 16 research commits form one uninterrupted chain from the recorded baseline |
| Publication receipts | `publication_01.json` through `publication_15.json` agree with actual commit, tree, and parent objects |
| Closing publication | The closing commit and `research_window_closed.json` agree with the fixed window and final publication state |
| Source-index object references | All 424 distinct referenced blob hashes occur in the final tree |
| Indexed path/version references | All 342 explicit records resolve; five superseded original-path records retain their exact blobs under `versions/` |
| Latest milestone records | All 65 checked path/blob pairs match exactly |
| Navigation links | All 383 relative file links across the root README, checkpoint, window README, and source index resolve |
| Exact problem statement | The marked 1,508-byte target block is identical in `launch_message.txt`, `docs/research/TARGET.md`, and `checkpoint.md` |
| Final artifacts | PFF, ZPT, NRC, NVR, RFP, AFP, OEX, OAF, the six final challenge audits, and required preserved versions are present at their recorded hashes |
| ORD26 | The final note exists; its pending independent review is correctly recorded throughout navigation |

The exact target block has SHA-256 `6471c5b268738d6b7e19b5de5acaef919cb66a382863228ea0baac238ef8ce64`. Its original formatting, including `&#x20;`, is preserved.

There is no separate `publication_16.json`: the designated closing authorities are the final commit and closing JSON record. No replacement receipt has been invented.

## Local recovery

The environment had restored an older local branch at publication 2, `59a6d4e15277688d754535e72f53d01667b795a5`. Of its 210 materialized files, 202 already matched the closing remote snapshot exactly. The other eight were unchanged older tracked navigation files. Every locally untracked research file was already present remotely with the same blob hash.

The checkout was backed up before any changes. Recovery retrieved and independently hash-verified 370 files, including the resumed binary numerical output. It restored all 433 files from the current research window and the selected source dependencies and navigation files. Every one of the resulting **572 materialized files** matches its remote Git blob hash. The complete 7,479-entry index reproduces the exact published root tree. Local `main` and `origin/main` were advanced to the closing commit, and the working tree was clean before adding this report.

The older archive remains selectively materialized: 6,907 historical file paths are indexed locally and present in the verified remote tree. The local commit history is explicitly shallow at the pre-window baseline; older history remains on GitHub. The pre-recovery local tip is retained in `refs/recovery/pre-2026-11-17`.

## Continuation state

The original research window remains closed at **17 November 2026 05:39:07 UTC**. The [checkpoint](../../../checkpoint.md), [overview](../../../README.md), and [source index](../../../research/2026-11-16-evening-continuation/SOURCE_INDEX.md) retain the mathematical obligations and next research action. ORD26 needs an independent audit before its status can be promoted. The broader unresolved task is still the joint signed pressure/score estimate and its connection from the verified fine family to a positive coarse observation.

The accompanying [machine-readable verification record](2026-11-17-repository-integrity.json) contains commit/parent/tree bindings, exact hashes, restoration counts, and the limits of this preservation check. This recovery commit adds the report and links to it; the mathematical notes and research-window artifacts retain their closing bytes.
