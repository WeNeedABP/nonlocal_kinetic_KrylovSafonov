# Working in this research repository

## First read

1. Read `SUMMARY.md`, the exact target in `docs/research/TARGET.md` or `launch_message.txt`, and the current `checkpoint.md`.
2. Read `docs/research/CURRENT_STATE.md` and the relevant entry in `docs/research/OPEN_PROBLEMS.md`.
3. Before trying a method, search `docs/research/APPROACHES.md` and the catalog. Retrieve the exact proof and matching audit for each load-bearing claim.
4. For mathematical research, also read `mathematical_research_goal.md`. The current user's task controls scope. Historical “ACTIVE,” deadlines, launches, and commit instructions are records of earlier work; they do not authorize a new research window or override current instructions.

## Mathematical contract

The unrestricted target is unresolved in the latest recorded research. Preserve all hypotheses and quantifiers. In particular, increment evenness is not source–receiver symmetry; constants must depend only on the permitted fixed parameter tuple; and a refutation must defeat every positive exponent for one fixed tuple.

Keep the Euclidean norm, full receiving tails, actual classical-solution hypotheses, true exit values, law/profile identity, and limiting order explicit. Retain extra premises on every proper-class theorem. `sigma=2s` is common notation; acronyms are reused across windows, so identify claims by window and path.

## Evidence discipline

- Distinguish a target theorem, restricted theorem, auxiliary lemma, conditional implication, method obstruction, numerical diagnostic, and open obligation.
- Record claim status separately from audit evidence and provenance. A source header saying “audit requested” can have a later matching audit. An audit of old bytes does not automatically cover new bytes.
- “CHECKED” / “NO_GAP_FOUND” describe the written review performed; neither means formal verification.
- A failed proof invalidates that argument, not automatically its conclusion. A process-level or density counterexample need not meet the classical target. A contrast-dependent exponent ceiling does not refute all positive exponents at a fixed tuple.
- The catalog preserves historical summaries and hashes. `matches_snapshot` means byte-version agreement, not mathematical validity. Read the actual source and audit before reuse.
- When correcting a claim, record the earliest invalid step, affected dependencies, valid surviving scope, and what would justify reopening it.

## Preservation and updates

Preserve every historical source/data blob and its provenance. The user-authorized physical cleanup is recorded in `docs/research/migration-2026-11-05/`: every pre-cleanup file has an exact `preserved_path`, original Git hash, mode and type. A separate `current_path` identifies updated navigation. Do not delete, deduplicate, overwrite historical checkpoints, execute old publication scripts, or run old experiments simply to “clean up.” Identical blobs at different paths carry distinct provenance.

Use `tools/repository_layout.py locate <old-path>` for historical names. Frozen notes, catalogs and source indexes retain their original path strings and hash context. Maintained navigation uses the new locations; an original-layout export makes ordinary copies for historical relative links and script paths. Do not recreate thousands of root stubs or assume a relocated historical command has been tested.

New research belongs in `research/YYYY-MM-DD-topic/`, using the structure in `docs/research/ORGANIZATION.md`. Add a short result/attempt record, exact source hash, precise assumptions, proof/audit links, blocker, and next test. Update current navigation when the frontier changes; keep historical windows frozen.

Use a review branch for organizational changes. Preserve full base trees and existing history, inspect concurrent changes, and use non-force updates. No merge, force push, branch deletion, external message, or binary archive recovery is implied by this file.

## Retrieval and verification

~~~bash
python tools/research_index.py search "native finite"
python tools/research_index.py search "entropy" --collection 2026-11-03-window --limit 15
python tools/research_index.py search "Hölder" --include-historical --json
python tools/research_index.py verify
python tools/repository_layout.py verify
python tools/repository_layout.py locate small_contrast_holder.md
~~~

The full cleanup manifest covers all 5,267 files from merged main `8a4de38661f3fbb25ac5ae613f63a1bc90751685`. Its verifier reconstructs the original Git tree identity and checks every preserved object. The older frozen catalog covers research through backup commit `63db8e10ba659bfc621ec38b95b4eaa33ad7ee22`. New files after that snapshot must be recorded in current navigation and a new catalog snapshot. Do not quietly describe this inventory as current after later research has been added.

This task organized sources; it did not resume mathematical research, rerun the numerical archive, or independently re-prove every note.
