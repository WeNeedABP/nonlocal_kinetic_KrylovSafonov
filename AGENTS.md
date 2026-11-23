# Working in this research repository

## Current integration — 23 November 2026

Read `docs/research/integration-2026-11-23/RESEARCH_FRONTIER.md` and the same
directory's README and preservation snapshot before choosing a research route.
All source heads recorded there are integrated with exact version preservation.
The 20–21 November native-particle route and the independent 22 November capped
optimizer route have different laws and surviving obligations; their resources
are not interchangeable. The unrestricted target remains open.

Run `python tools/verify_integration.py --manifest docs/research/integration-2026-11-23/snapshot.json`
alongside the inherited preservation gates and
`python -B tools/test_repository_layout_preservation.py -v`. The layout verifier
checks every distinct archive destination, including identical versions retained
on independent branches. Do not collapse those provenance copies.

The 19 November catalog is the latest inherited frozen searchable catalog,
not an inventory of the subsequent windows. The dated 23 November snapshot and
unchanged 20–22 November SOURCE_INDEX files cover those additions. Older
integration/catalog statements below describe their historical snapshot scopes.
Historical ACTIVE text, deadlines and launches never authorize new work.

## Historical integration — 19 November 2026

Read `docs/research/integration-2026-11-19/RESEARCH_FRONTIER.md` and its preservation report before choosing a research route. The integrated catalog is `docs/research/catalog-2026-11-19-integrated`; older catalogs and the 6 November claims.json remain historical. Main afternoon, late continuation, and morning continuation have different source laws and surviving obligations. The unrestricted target is still open. The morning tip is a partial available record, with no closeout found; historical launch instructions never authorize a new run.

Run `python tools/verify_integration.py` as well as the earlier preservation checks. Every edited current navigation/tool version has an exact hash-specific archival copy. The 19 November overlay explicitly preserves the two branch navigation sets and their inherited earlier afternoon index, and repairs seven older catalog navigation mappings without changing the old catalogs.

## First read

1. Read `SUMMARY.md`, the exact target in `docs/research/TARGET.md` or `launch_message.txt`, and the current `checkpoint.md`.
2. Read `docs/research/CURRENT_STATE.md` and the relevant entry in `docs/research/OPEN_PROBLEMS.md`.
3. Before trying a method, search `docs/research/APPROACHES.md` and the catalog. Retrieve the exact proof and matching audit for each load-bearing claim.
4. For mathematical research, also read `mathematical_research_goal.md`. The current user's task controls scope. Historical “ACTIVE,” deadlines, launches, and commit instructions are records of earlier work; they do not authorize a new research window or override current instructions.

## Mathematical contract

The unrestricted target is unresolved in the integrated records through original main `da2eb315fe6bf071c5ed886ea092eadf9d1b9da7` and research tip `393ad2a2350cc0a40926cce1cfc1db86b02f1de3`. Preserve all hypotheses and quantifiers. In particular, increment evenness is not source–receiver symmetry; constants must depend only on the permitted fixed parameter tuple; and a refutation must defeat every positive exponent for one fixed tuple.

Keep the Euclidean norm, full receiving tails, actual classical-solution hypotheses, true exit values, law/profile identity, and limiting order explicit. Retain extra premises on every proper-class theorem. `sigma=2s` is common notation; acronyms are reused across windows, so identify claims by window and path.

## Evidence discipline

- Distinguish a target theorem, restricted theorem, auxiliary lemma, conditional implication, method obstruction, numerical diagnostic, and open obligation.
- Record claim status separately from audit evidence and provenance. A source header saying “audit requested” can have a later matching audit. An audit of old bytes does not automatically cover new bytes.
- “CHECKED” / “NO_GAP_FOUND” describe the written review performed; neither means formal verification.
- A failed proof invalidates that argument, not automatically its conclusion. A process-level or density counterexample need not meet the classical target. A contrast-dependent exponent ceiling does not refute all positive exponents at a fixed tuple.
- The catalogs preserve historical summaries and hashes. The current integrated catalog is `docs/research/catalog-2026-11-19-integrated`; the recovery catalog, default catalog and milestone-two catalog are older frozen baselines. `matches_snapshot` means byte-version agreement, not mathematical validity. Read the actual source and audit before reuse.
- When correcting a claim, record the earliest invalid step, affected dependencies, valid surviving scope, and what would justify reopening it.

## Preservation and updates

Preserve every historical source/data blob and its provenance. The user-authorized physical cleanup is recorded in `docs/research/migration-2026-11-05/`: every pre-cleanup file has an exact `preserved_path`, original Git hash, mode and type. A separate `current_path` identifies updated navigation. Do not delete, deduplicate, overwrite historical checkpoints, execute old publication scripts, or run old experiments simply to “clean up.” Identical blobs at different paths carry distinct provenance.

Use `tools/repository_layout.py locate <old-path>` for historical names. Frozen notes, catalogs and source indexes retain their original path strings and hash context. Maintained navigation uses the new locations; an original-layout export makes ordinary copies for historical relative links and script paths. Do not recreate thousands of root stubs or assume a relocated historical command has been tested.

New research belongs in `research/YYYY-MM-DD-topic/`, using the structure in `docs/research/ORGANIZATION.md`. Add a short result/attempt record, exact source hash, precise assumptions, proof/audit links, blocker, and next test. Update current navigation when the frontier changes; keep historical windows frozen.

Use a review branch for organizational changes. Preserve full base trees and existing history, inspect concurrent changes, and use non-force updates. No merge, force push, branch deletion, external message, or binary archive recovery is implied by this file.

## Recovery boundary

The 6 November recovery reconnects seven known commits and preserves 97 native-overlap files plus a 24-file historical catalog. The user recalled about 10–15 deleted commits. The recovered tip is explicitly mid-window; do not claim that later work was found or that the window closed. Its active-window text is historical. See `docs/research/recovery-2026-11-06/README.md`.

Maintained navigation reflects SOF endpoint-map regularity, NUP/NTR/NEL work/reselection scopes and QOC fixed-age spatial fidelity and QBT ballistic observable costs. Preserve the exact age, dimension and law/profile restrictions. The recovery version map preserves every edited main file and the five branch navigation originals; tools resolve archives by exact hash. Never rewrite a frozen catalog merely to make a newer claim appear in it.

## Retrieval and verification

~~~bash
python tools/research_index.py search "source cohort" --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py search "entropy" --collection 2026-11-03-window --limit 15
python tools/research_index.py search "Hölder" --include-historical --json
python tools/research_index.py verify
python tools/repository_layout.py verify
python tools/verify_recovery.py
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-19-integrated
python tools/verify_integration.py
python tools/repository_layout.py locate small_contrast_holder.md
~~~

The full cleanup manifest covers all 5,267 files from merged main `8a4de38661f3fbb25ac5ae613f63a1bc90751685`. Its verifier reconstructs the original Git tree identity and checks every preserved object. The older frozen catalog covers research through backup commit `63db8e10ba659bfc621ec38b95b4eaa33ad7ee22`. The recovered additions are recorded in current navigation and `docs/research/catalog-2026-11-06-recovered`. Future additions require another dated snapshot. Do not quietly describe this inventory as current after later research has been added.

This recovery reconciled existing written work; it did not resume mathematical research, rerun the numerical archive, or independently re-prove every note.
