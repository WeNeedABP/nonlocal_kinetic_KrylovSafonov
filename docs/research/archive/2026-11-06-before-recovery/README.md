# Nonlocal kinetic Krylov–Safonov research

**Goal:** prove or refute uniform interior Hölder continuity for the kinetic Kolmogorov equation with arbitrary measurable, increment-even, stable-comparable diffusion in nondivergence form.

**Current mathematical status: UNRESOLVED.** The repository contains substantial results for restricted classes, audited auxiliary arguments, conditional reductions, and obstructions to particular methods. It contains no recorded complete proof of the unrestricted target and no fixed-parameter counterexample defeating every positive exponent.

The research map was assembled on **5 November 2026** from main `3a339cb0` and the later backup tip `63db8e10`, including 76 additional files and the closed 4 November handoff. The subsequent physical cleanup uses merged main `8a4de386` as its complete **5,267-file preservation baseline**. Old research-window deadlines remain historical metadata.

## Start here

| Question | Read |
|---|---|
| What is the exact problem, including its quantifiers? | [Target and scope](docs/research/TARGET.md), with the verbatim [original statement](launch_message.txt) |
| Where should a research AI resume? | [SUMMARY.md](SUMMARY.md) → [checkpoint.md](checkpoint.md) → [current state](docs/research/CURRENT_STATE.md) |
| What has already been established, under which assumptions? | [Results by scope](docs/research/RESULTS.md) |
| What approaches have been tried, and why did they stop? | [Approach ledger](docs/research/APPROACHES.md) |
| What exact steps remain? | [Open obligations and acceptance criteria](docs/research/OPEN_PROBLEMS.md) |
| Where is a particular proof, audit, experiment, or old checkpoint? | [Complete catalog](docs/research/catalog/README.md) and [chronological map](docs/research/TIMELINE.md) |
| How should new work be recorded? | [AI instructions](AGENTS.md), [organization and maintenance](docs/research/ORGANIZATION.md), [research procedure](mathematical_research_goal.md) |
| What was preserved, and what historical gaps exist? | [Provenance and preservation](docs/research/PROVENANCE.md) |

## Repository layout

| Location | Contents |
|---|---|
| Root entry files | This guide, AI instructions, current summary/checkpoint, the exact launch statement, and the research procedure. |
| [Research](research/README.md) | Existing dated research windows and their internal provenance, retained together. |
| [Legacy research](research/legacy-root/README.md) | Former root notes and matching audits grouped by literal filename session, plus checkpoints and session records. |
| [Experiments](experiments/README.md) | Legacy numerical code, inputs, outputs, figures, solver artifacts, archive parts and recovery records. Related scripts and data remain together. |
| [Research map](docs/research/README.md) | Target, current state, results, attempted approaches, open obligations and chronology. |
| [Cleanup and path map](docs/research/migration-2026-11-05/README.md) | Every original file's exact preserved location and hash, original-layout export, and verification commands. |
| [Tools](tools/repository_layout.py) | Offline search, old-path lookup, no-loss checks and a copied historical layout. |

Folder names express provenance and artifact function. They do not certify a proof or decide whether an attempt is useful.

## Latest research frontier

The late 4 November work constructs synchronized native limits, stronger source barriers, receiving-fiber initialization, and genuine finite contacts for each color. **The central remaining step is source-controlled spatial overlap of the two finite-height lower-contact projections.** Contact existence and endpoint tubes alone do not prove that overlap.

Actual envelope-law overlap and the exact signed finite-core response remain alternative routes. Each has an explicit unpaid interface. Read [CURRENT_STATE.md](docs/research/CURRENT_STATE.md) before choosing a route; [OPEN_PROBLEMS.md](docs/research/OPEN_PROBLEMS.md) gives concrete success and failure criteria.

## Find existing work

From a normal checkout, using Python 3.10 or later and no additional packages:

~~~bash
python tools/research_index.py search "copy heat"
python tools/research_index.py search "contact" --collection 2026-11-04-window
python tools/research_index.py search "near_local" --role audit-or-reconstruction
python tools/research_index.py verify
python tools/repository_layout.py locate small_contrast_holder.md
python tools/repository_layout.py verify
~~~

The catalog inventories **5,229 existing source files**. Search uses matching-version inherited summaries by default; historical versions remain available explicitly. File names and catalog roles are retrieval hints, never proof verdicts.

## Preservation

Every one of the **5,267 pre-cleanup files** has an exact, individually mapped preserved copy in the organized tree. Moves reuse the original Git blobs, filenames, modes and types. Identical files at different paths retain separate provenance; nothing is deduplicated. Exact pre-cleanup copies of edited navigation and tooling live in [the preservation archive](docs/research/archive/2026-11-05-before-cleanup/INDEX.md). Existing branches and commit history remain intact.

Historical source text, recorded hashes, numerical outputs and the frozen 5,229-source catalog retain their exact bytes. Consequently, historical path spellings and relative links retain their original context. Maintained navigation links use the new locations. Use `repository_layout.py locate` to resolve an old path, or [browse/export the original layout](docs/research/migration-2026-11-05/README.md#historical-paths-and-original-layout) when following a historical note's links or commands.

The numerical archive already had a documented gap: **143 of 167 parts** are present. All existing parts remain; [the original status record](research/legacy-root/session-records/numeric_archive_upload_status_20261027a.md) and recovery evidence are retained. The cleanup does not regenerate experiments or retry missing uploads.

“Checked” and “NO_GAP_FOUND” refer to the written review documented in a source and its version-matched audit. They do not mean formal verification. This cleanup changes organization and navigation; the mathematical target and recorded scientific conclusions are unchanged.
