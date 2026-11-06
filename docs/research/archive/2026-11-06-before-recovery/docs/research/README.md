# Research navigation

This is the maintained map of a preserved research archive. Sources retain their exact original bytes, hashes and provenance. The user-requested [physical cleanup](migration-2026-11-05/README.md) places legacy notes, checkpoints and computations in dedicated folders and records every old-to-new location. Current navigation uses the new paths; historical notes retain their original link context, available through lookup and original-layout export.

## Choose a reading depth

**Orientation:** [SUMMARY](../../SUMMARY.md), [target](TARGET.md), [current state](CURRENT_STATE.md). This establishes the problem, what is unresolved, and the latest genuine progress.

**Planning:** [results](RESULTS.md), [approach ledger](APPROACHES.md), [open obligations](OPEN_PROBLEMS.md). These separate reusable theorems from incomplete bridges and identify attempts that need a changed ingredient before repetition.

**Proof work:** follow a specific result's source and matching audit, checking versions in [claims.json](claims.json) or the [catalog](catalog/README.md). A summary is a retrieval aid; load-bearing arguments require the full statement, proof, assumptions, and audit scope.

**History and integrity:** [timeline](TIMELINE.md), [provenance](PROVENANCE.md), and original window indexes. These explain how claims evolved and which copies are drafts or recovered records.

## Status vocabulary

| Status used here | Meaning |
|---|---|
| `OPEN_TARGET` | The unrestricted exact theorem is unresolved. |
| `REPORTED_PROVED_IN_SCOPE` | The repository records a proof and review of the stated restricted result; this organization has not re-proved the whole theorem. |
| `AUDITED_AUXILIARY` | A reusable intermediate result has written review in its exact scope. |
| `CONDITIONAL` | An implication is available; one or more premises remain open. |
| `METHOD_OBSTRUCTION` | A specified inference or construction fails in the demonstrated class. It does not automatically refute the target. |
| `NEEDS_RECONCILIATION` | Existing statements or scope claims need a recorded consistency check before promotion. |
| `HISTORICAL` | Preserved checkpoint, draft, superseded interface, or earlier reviewed version. This is a provenance/version label; age alone does not invalidate a mathematical result. |

These labels are distinct from file roles such as proof, audit, checkpoint, experiment, numerical output, or publication receipt. The machine claim ledger uses corresponding lowercase names with explicit scopes and audit evidence.

## Source precedence

The mathematical target comes from the exact marked block in [launch_message.txt](../../launch_message.txt). The latest recorded handoff comes from [the final 4 November backup overview](../../research/2026-11-04-window/regularization_backup_overview.md) and [checkpoint](../../research/2026-11-04-window/regularization_backup_checkpoint.md), which include later work than the old root overview.

For an individual result, use the exact source version and its matching audit. A newer filename or an impressive status word does not override an explicit correction. Old source-index entries remain historical evidence; the actual selected Git tree determines current bytes.

The organization snapshot includes every file at `63db8e10ba659bfc621ec38b95b4eaa33ad7ee22`, which is two commits ahead of the original main baseline. The last recorded research window is closed. This map does not create a new timed research authorization.
