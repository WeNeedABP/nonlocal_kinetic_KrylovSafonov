# Physical cleanup and complete preservation map — 5 November 2026

The cleanup gives the research repository a usable physical layout while keeping
every piece of existing information. It starts at merged main
[`8a4de38661f3fbb25ac5ae613f63a1bc90751685`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/tree/8a4de38661f3fbb25ac5ae613f63a1bc90751685),
Git tree `09727a198c0d232c3584ea1e38d64c674f5f6241`. All **5,267 baseline files** have distinct exact preservation
locations. No mathematical statement, historical source, numerical output or
frozen catalog record is edited by a move.

## Layout and scope

| Area | Treatment |
|---|---|
| Root | Reduced from 1,906 files to six entry files: README, AGENTS, SUMMARY, checkpoint, launch statement and research procedure. |
| `research/legacy-root/notes/<filename-session>/` | Former root notes and audits together; literal session tokens and an undated group. |
| `research/legacy-root/checkpoints/` | All historical root summaries and before-session checkpoints. |
| `research/legacy-root/session-records/` | Historical launches, execution windows, closeouts and preservation reports. |
| `research/YYYY-MM-DD-*/` | Existing research windows retain their internal structure and exact bytes. |
| `experiments/legacy-root/` | All loose numerical scripts, data, figures and solver artifacts stay together; archive and recovery subtrees move as units beneath it. |
| `docs/research/` | Current navigation uses the new locations; the older scientific inventory stays frozen. |
| `docs/research/archive/2026-11-05-before-cleanup/` | Exact originals of all edited navigation and tooling. |

| Preservation action | Baseline files |
|---|---:|
| Unchanged path and bytes | 3,145 |
| Moved with identical blob/mode/type | 2,109 |
| Navigation/tool updated, exact original separately archived | 13 |
| Total baseline files accounted for | 5,267 |

Duplicates remain separate files. The map does not merge records because their
blobs happen to be identical. Filenames, status wording, original hashes and
all historical variants remain available in the organized tree, beyond their
continued availability in Git history.

## Complete machine-readable record

- [snapshot.json](snapshot.json) identifies the immutable baseline and manifest.
- [files.jsonl](files.jsonl) has exactly one entry per pre-cleanup path.
- `original_path` records the baseline location.
- `preserved_path` contains the exact original bytes and matches `git_blob_sha`, `mode` and `object_type`.
- `current_path` identifies the current working/navigation location; for edited navigation it differs from the preservation archive.
- `action` distinguishes unchanged, moved, and archived-before-edit entries.

The manifest includes the 38 organization files beyond the older 5,229-file
scientific catalog. Its original entries reconstruct the complete baseline
Git tree, so a matching count alone is never the preservation proof.

## Find an old file

Run from a normal checkout with Python 3.10 or later; no extra packages are needed:

```bash
python tools/repository_layout.py locate small_contrast_holder.md
python tools/research_index.py search "copy heat"
python tools/research_index.py search "contact" --collection 2026-11-04-window
```

Lookup gives the exact preserved location, hash and immutable original URL.
The research search retains the original catalog path and source-index identity
while reporting current accessible paths. The older catalog's three original
navigation documents are resolved by their older hashes, not confused with the
later pre-cleanup root versions. Curated `claims.json` retains original paths
alongside the new source/audit locations; claim scope and hashes are unchanged.

## Historical paths and original layout

Historical notes, manifests and catalog records retain their exact text, including
old relative links, path strings and command examples. Those links are **not all
rewritten in the sorted tree**. Maintained navigation and generated folder
indexes use current locations. For original link context, browse
[the immutable baseline tree](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/tree/8a4de38661f3fbb25ac5ae613f63a1bc90751685) or use a
file's original URL from `locate`.

To materialize the entire original filesystem layout from preserved files:

```bash
python tools/repository_layout.py export-original-layout ../nonlocal-kinetic-original-layout-2026-11-05
```

The destination must not exist and must be outside the organized repository.
The exporter validates the manifest, checks every source hash, and makes ordinary
copies at the original paths. It does not use symlinks or run any historical
script. This keeps `Path(__file__).resolve()` and original relative paths in
their original context. It reproduces the baseline, including pre-existing
missing numerical archive parts and external-input limitations; it does not
claim to repair historical experiments.

## Verify preservation

```bash
python tools/repository_layout.py verify
python tools/research_index.py verify
```

The first check verifies every baseline object at its exact preservation path,
unique source/destination coverage and the reconstructed original Git tree.
The second verifies the older 5,229-source scientific inventory through
hash-specific migration and archive lookup. Both accept a complete GitHub
recursive tree JSON for connector-only review. Changed or missing preserved
bytes must fail verification; a newer version at `current_path` cannot substitute
for its archived original.

Current navigation links and curated source/audit hashes are checked separately.
The exact target block is preserved. All 85 numerical Python scripts retain their
original blobs; static import inspection motivated keeping their shared workspace.
No mathematical proof review, experiment execution, numerical regeneration or
archive restoration was performed as part of this organizational change.

## Known pre-existing limits

The numerical archive contains **143 of 167 parts**, with 0115–0123 and
0152–0166 already absent. Every available part and all recovery records are
preserved. Original reports describe this gap; it was not caused by the cleanup.
The unrestricted Hölder-continuity target remains unresolved in the recorded
research, and old execution-window deadlines remain historical metadata.
