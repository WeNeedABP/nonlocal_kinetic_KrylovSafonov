# Organization and maintenance

## Current inventory and preserved versions

The current inventory is [catalog-2026-11-19-integrated](catalog-2026-11-19-integrated/README.md). Its exact immutable payload is recorded in snapshot.json. The [19 November integration](integration-2026-11-19/README.md) preserves all five input branch trees, 602 added research files, independent main research, all conflicting navigation versions and original commit ancestry. Its explicit preservation overlay supplements the frozen migration and recovery manifests. Use `python tools/verify_integration.py` in a normal full checkout, together with the existing checks below.

The dated frontier distinguishes closed afternoon/late windows from the incomplete morning record. Historical catalogs and claims.json retain their dated scope. The new catalog imports the actual proof/scope/independent-review entry format as source-reported evidence; hashes establish byte identity, not mathematical validity.

## Design

The repository has a large, interlinked historical record. Filenames, exact source hashes, proof/audit pairs, recovery copies and historical link context all carry evidence. The earlier physical cleanup preserved all information; the 6 November recovery adds the deleted-branch work within that structure. The [5 November migration](migration-2026-11-05/README.md) therefore moves existing blobs into a clear layout and records every original path and exact preserved destination. Earlier path-preserving navigation remains archived.

The root holds six entry files. `research/legacy-root/notes/<filename-session>/` groups historical notes and audits together without inferring mathematical status or an author's date. `undated` means no session token appears in the filename. Checkpoints and session records have separate directories. Existing dated research windows remain intact. `experiments/legacy-root/` keeps numerical scripts, data and outputs together because scripts import one another across dates; its [family indexes](../../experiments/legacy-root/README.md) provide finer navigation.

There are three complementary views:

| View | Purpose | Authority |
|---|---|---|
| [Current state](CURRENT_STATE.md), [results](RESULTS.md), [open obligations](OPEN_PROBLEMS.md) | Learn the frontier and choose the next useful task. | Curated synthesis of cited sources; not a new proof. |
| [Approach ledger](APPROACHES.md), [timeline](TIMELINE.md) | Learn what was attempted, what changed, and why a route stalled. | Historical evidence with explicit scope and reopening conditions. |
| [Integrated catalog](catalog-2026-11-19-integrated/README.md), dated source indexes; historical [claims.json](claims.json) | Retrieve exact files, versions, source/audit pairs, and preserved summaries. | Git byte identities plus separately labeled source-reported metadata. |

Maintained navigation and retrieval tools are updated for the new paths. Every edited existing file has an exact archival copy from the applicable cleanup or recovery baseline, and every file from the 5,267-file pre-cleanup baseline has an individual entry in the frozen migration manifest. Later recovered files and navigation versions are recorded in the recovery manifests. Mathematical source notes, computations, output files, old indexes, catalogs and existing branches retain their contents and identity. See [PROVENANCE](PROVENANCE.md).

Historical notes and manifests keep their original path strings. Their raw relative links are not rewritten; use the lookup tool or immutable original-layout view. The exporter makes ordinary copies, so `Path(__file__).resolve()` sees the historical layout. Never substitute symlinks or execute historical publication/recovery scripts during organization.

## Suggested layout for new research

Use a descriptive dated directory such as `research/YYYY-MM-DD-native-overlap/`. It may contain:

| Path within a new directory | Contents |
|---|---|
| `README.md` | Exact task, starting source versions, result, blockers and next action. |
| `notes/` | Proofs, derivations, failed constructions and corrected statements. |
| `audits/` | Version-specific independent or root reconstructions. |
| `experiments/` | Code, input configuration and an explanation of what was actually tested. |
| `outputs/` | Actual outputs and certificates, with reproduction/source links. |
| `SOURCE_INDEX.md` | Short entries with exact source blob hashes and scopes. |

Create only the directories needed for real work. Preserve old directory layouts. A new file should have a descriptive topic name; an acronym alone is not a stable global identifier.

## Minimum research record

Use [NOTE_TEMPLATE.md](NOTE_TEMPLATE.md) for a new serious claim or attempt. Record:

1. The precise statement and how it connects to the original target.
2. The exact assumptions, extra premises, law/profile identity, constant dependencies and limiting order.
3. Claim status, separately from audit status and artifact provenance.
4. What was derived or tested, with the supporting proof or actual experiment.
5. The earliest missing or failed step; consequences for dependent claims.
6. A precise next test or condition for revisiting the route.
7. Source/audit paths and the exact versions reviewed.

For a negative finding, state whether it refutes a lemma, a particular construction, a generic auxiliary premise, or the actual target. For a numerical result, record the grid, parameter values, algorithm, precision and error/certification scope. An unexecuted script is a proposal.

## Update protocol

When new work changes the frontier, update the relevant result/approach/open-obligation entry and the short root summary together. Do not copy an expired deadline forward. Keep the exact target block unchanged unless the user explicitly changes the mathematical task.

The current integrated inventory is `docs/research/catalog-2026-11-19-integrated`. The 6 November recovered catalog is a frozen historical snapshot. The recovered `docs/research/catalog-2026-11-05-milestone2` is an earlier historical snapshot. Both older catalogs retain their original bytes.

The frozen catalog at `docs/research/catalog` records the source tree at `63db8e10`. It deliberately excludes later organization files. It should remain available as an integrity baseline. A subsequent research session can build a new, explicitly dated snapshot in a new directory:

~~~bash
python tools/research_index.py build \
  --ref HEAD \
  --out docs/research/catalog-YYYY-MM-DD \
  --include-source-headers
~~~

The command resolves the ref to an immutable commit, reads the selected Git tree and source indexes, and refuses to overwrite an existing output directory. It includes every file in that selected tree, including any older catalog files. Label the new snapshot's scope and update the navigation link deliberately. Choose `--main-ref <commit>` only when a comparison baseline is useful.

Search a different snapshot explicitly:

~~~bash
python tools/research_index.py search "overlap" \
  --catalog docs/research/catalog-YYYY-MM-DD
~~~

Summary freshness and mathematical correctness are separate. The tool retains multiple historical index entries. It does not infer proof status from filenames, choose the newest audit from text order, or certify mathematics.

## Verification before sharing organizational changes

Run the preservation check from a real checkout:

~~~bash
python tools/research_index.py verify
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/repository_layout.py verify
python tools/verify_recovery.py
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-19-integrated
python tools/verify_integration.py
~~~

This compares the frozen source inventory to the selected current Git tree. Every catalog source must retain its exact blob, mode and type at its original or explicitly mapped preservation path. The catalog's older original-navigation archives remain a separate hash-specific version layer. Run `python tools/repository_layout.py verify` as well: it checks all 5,267 pre-cleanup files, including navigation and tools, and reconstructs the immutable baseline tree from the manifest. The final organization verification additionally checks new document links, exact target equality, source/audit hashes, and the complete published tree.

A later legitimate mathematical source edit will cause this strict frozen-baseline check to fail. That is a signal to inspect and document the change, preserve the previous version, and establish a new appropriate verification baseline; it is not permission to overwrite the record or call a changed proof unchanged.

## Historical material to treat carefully

Old publication/update scripts may rewrite old active-window state. Do not run them during organization. An `initial_README.md` describes the state inherited at the start of its directory's window, not necessarily that window's final results.

The old numerical archive is intentionally partial; this task does not reconstruct or retry its missing uploads. Recovered intermediate drafts and copied parent checkpoints remain provenance, distinct from the final reviewed handoffs.

## Recovered branch version layer — 6 November 2026

The [recovery report](recovery-2026-11-06/README.md) records the seven-commit chain through `b84ef4c` and its bounded completeness. The 97-file native-overlap directory and 24-file milestone-two catalog retain their exact original blobs. Updated main navigation/tools and the five original branch navigation files have separate byte-exact archives.

The frozen 5 November migration remains unchanged. `recovery-2026-11-06/preservation.json` supplements it with exact `(original_path, git_blob_sha)` versions; current navigation is never substituted for a historical version merely because its path matches. `verify_recovery.py` checks the complete organized-main and recovered-tip trees, all recovered additions, original commit ancestry and current source/audit identities. A complete supplied tree JSON can be used for preservation verification when a local Git checkout is unavailable; ancestry must then be checked separately against GitHub.

The new catalog records the immutable integration payload before the catalog itself and its verification receipt were added. Its metadata names that exact input. It inventories every file in that payload and preserves imported historical summaries, including different-version entries. A source's historic active-window wording is not a current instruction.
