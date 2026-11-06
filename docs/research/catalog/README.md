# Research file catalog

> **Physical cleanup, 5 November 2026.** The JSON/JSONL catalog snapshot remains
> byte-for-byte frozen at its scientific baseline. Its paths are historical.
> `tools/research_index.py search` and `verify` now resolve the exact recorded
> versions through the [complete migration map](../migration-2026-11-05/README.md).
> Use `tools/repository_layout.py locate <old-path>` for a current location and
> immutable original URL; use `export-original-layout` for old relative links
> and execution context. The original version of this catalog guide is archived.

This is a complete, frozen inventory of the **5,229 files** at commit
`63db8e10ba659bfc621ec38b95b4eaa33ad7ee22`, with source-reported text to help
find relevant work. Catalog paths retain their historical spelling; the migration overlay resolves physical moves. The catalog describes that
immutable source snapshot, including the 76 later backup additions; it does
not inventory the new organization files themselves.

For scientific status, start with [research navigation](../README.md) and
[current state](../CURRENT_STATE.md). For file preservation and branch
history, see [provenance](../PROVENANCE.md). This catalog is not a proof
certificate.

## Snapshot and coverage

[snapshot.json](snapshot.json) records the input commits, summary-index
identities, archive exceptions, coverage counts and shard list.

| Coverage | Count |
|---|---:|
| Unique source-file paths | 5,229 |
| Paths already present unchanged on the original main baseline | 5,153 |
| Added paths from the later backup | 76 |
| Paths with imported source-index summaries | 4,424 |
| Additional paths with source-header excerpts | 86 |
| Paths with inventory metadata only | 719 |
| Imported summary entries | 4,550 |
| Entries with a matching target hash | 4,527 |
| Entries referring to a different target version | 23 |
| Source indexes imported; unavailable indexes | 18; 0 |

The 86 header records and 4,424 summary-covered paths are disjoint. A missing
excerpt is a coverage fact, not evidence that a file lacks useful results.
Every path remains searchable by its name.

## Search from the repository root

The [command-line tool](../../../tools/research_index.py) uses Python 3.10 or
later and the standard library. Searching the committed JSONL catalog needs
no network access.

```sh
python tools/research_index.py search "finite lower contact" --limit 10
python tools/research_index.py search "deterministic inner compensator" --collection 2026-11-04-window
python tools/research_index.py search "inverse pressure" --include-historical --limit 20
python tools/research_index.py search "finite lower contact" --json
```

Search is case-insensitive. Every whitespace-separated query term must occur
somewhere in the path, eligible summary/dependency text, or available header
excerpt. Terms are substring matches, not a mathematical semantic search.
`--collection` filters the collection name by substring;
`--role` accepts an exact role hint, such as
`audit-or-reconstruction` or `computation-source`.

By default, summary text contributes to matching only when its recorded
target hash matches the snapshot. `--include-historical` also searches the
other preserved summary versions. Paths and available source headers remain
searchable in both modes.

Text output shows one bounded source-reported excerpt, its index and locator,
and retained scope/obligation text when available. The displayed entry is
selected from parser order; it is not declared the newest mathematical
verdict. `--json` prints the complete matching file record, including **all**
its tagged summary versions. The search filter does not remove historical
evidence from that JSON record.

## Read the version labels correctly

| Label | Meaning |
|---|---|
| `matches_snapshot` | The target hash recorded in the source index equals the file's blob hash in this frozen snapshot. |
| `different_version` | The source index records a different version of that path. Retain it as historical evidence and inspect the relevant version before using its claim. |
| `not_recorded` | A supported entry supplied no target hash. The parser supports this label; there are no such imported entries in this snapshot. |

A matching hash does **not** turn “candidate,” “audit requested,” “proved,” or
“superseded” into a current authoritative verdict. For example, a frozen
source may retain “audit requested” while a separate audit already reports
its result. The catalog preserves both. Check the maintained result map and
the actual source/audit relationship before relying on a theorem.

`artifact_role_hint` is also separate from mathematical status: it comes
from the filename and extension. A file with “audit” in its name is a likely
audit document, not automatically a successful audit.

## Record schema

Each `files-*.jsonl` shard contains one JSON object per line and exactly one
record per path. Different summary versions belong to that record rather
than creating duplicate file records.

| Field | Meaning |
|---|---|
| `path` | Original repository-relative POSIX path in the frozen source snapshot. |
| `git_blob_sha`, `mode`, `object_type`, `size_bytes` | Git object identity and file metadata used for preservation checks. |
| `collection` | Original snapshot research window or archive grouping; former root files keep `root` after physical migration. |
| `artifact_role_hint`, `role_basis` | Filename-based retrieval hint with an explicit limitation. |
| `provenance` | `main` for an identical baseline object; `backup_addition` for a path absent from the supplied baseline; `modified_from_main` for changed content/mode/type at an existing baseline path. This snapshot contains no `modified_from_main` records. |
| `mathematical_review` | States that the organization has not independently re-proved the source. |
| `source_summaries` | Zero or more imported source-index entries, preserving versions and their provenance. |
| `source_header_excerpt` | Optional labeled opening-text excerpt for a Markdown file with no imported summary; otherwise `null`. |

Each summary entry records `index_path`, `index_blob_sha`, `locator`,
`recorded_target_blob_sha`, `hash_status`, `summary_excerpt` and
`dependencies_excerpt`. The locator identifies a FILE entry, heading,
table line or bullet line in the exact index blob. Source excerpts may
already be abbreviated in their original index; the importer further
compacts whitespace and labels its own truncation.

A source-header record contains `source_blob_sha`, `excerpt` and a meaning
label. Its source bytes were checked against that blob before extraction.
It is **opening text from the source, with whitespace compacted and possible
truncation**, not a newly written summary, a complete statement, or an audit
verdict. The 70 late-backup Markdown files all have such header excerpts.

## Stable paths and original navigation versions

These rows describe the frozen snapshot even when a later navigation change
occupies the same path. The earlier navigation organization replaced exactly
three root documents. Their older bytes are retained through the
`original_navigation_archives` mapping in `snapshot.json`:

| Frozen source path | Exact original |
|---|---|
| `README.md` | [Archived README](../archive/2026-11-04-main/README.md) |
| `SUMMARY.md` | [Archived SUMMARY](../archive/2026-11-04-main/SUMMARY.md) |
| `checkpoint.md` | [Archived checkpoint](../archive/2026-11-04-main/checkpoint.md) |

The archival copies retain links written relative to their original
**repository-root location**. For working original link context, browse
[README](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/3a339cb02ff17627835fc1773b24c6b6ffbb56cd/README.md),
[SUMMARY](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/3a339cb02ff17627835fc1773b24c6b6ffbb56cd/SUMMARY.md)
or
[checkpoint](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/3a339cb02ff17627835fc1773b24c6b6ffbb56cd/checkpoint.md)
at the immutable original commit. The later physical cleanup moves legacy
research and computation paths with exact bytes intact. Use its manifest to
resolve the new preservation location; later edited navigation has a separate
pre-cleanup archive and is never substituted for these older catalog versions.

To inspect exact historical bytes in a Git checkout, use the snapshot commit
rather than assuming the working file is the same version:

```sh
git show 63db8e10ba659bfc621ec38b95b4eaa33ad7ee22:checkpoint.md
```

## Verify preservation or build another snapshot

After the organization changes are committed, this checks the selected Git
tree against the frozen catalog:

```sh
python tools/research_index.py verify --ref HEAD
```

The check compares committed tree objects, **not uncommitted working-tree
edits**. Every baseline object/mode/type must be present at its original or
explicitly mapped preservation path. The three older navigation originals must
still exist in their designated archive. Version-specific lookup prevents a
newer file at the same name from satisfying an older hash. New files are allowed.
Run `python tools/repository_layout.py verify` as well to check the complete
5,267-file pre-cleanup baseline, including later navigation and tooling. A complete candidate tree
obtained through GitHub can be checked with `--tree-json PATH` instead;
the caller must supply the tree from the intended commit. Truncated tree
responses and duplicate paths are rejected.

To rebuild the original source snapshot into a new directory in a complete
Git checkout:

```sh
python tools/research_index.py build \
  --ref 63db8e10ba659bfc621ec38b95b4eaa33ad7ee22 \
  --main-ref 3a339cb02ff17627835fc1773b24c6b6ffbb56cd \
  --include-source-headers \
  --navigation-archive-prefix docs/research/archive/2026-11-04-main \
  --out docs/research/catalog-2026-11-04-rebuilt
```

The output directory must not already exist. The command does not rewrite
research sources or overwrite an earlier catalog. Choose a new directory for
each future snapshot; use its own immutable commit and intended baseline.
For a future snapshot that keeps its entry files unchanged, omit
`--navigation-archive-prefix` rather than inheriting the old archive
exception.

The shipped catalog was built from complete Git trees plus selectively
materialized, hash-checked text. A full-checkout rebuild with
`--include-source-headers` may add header excerpts for more of the
summary-free Markdown files; the complete path/hash inventory and imported
index summaries are the reproducible baseline. Header availability is not a
review-status distinction.

For connector-based builds, `--tree-json`, `--main-tree-json` and
`--source-root` accept complete tree records and exact selected source
bytes. The builder checks each text blob it uses, records unavailable
indexes, and never treats a missing local text file as a missing remote
research file.

## Shards

Shards follow the physical collections of the frozen scientific snapshot.
They remain historical provenance groups after physical moves; neither the
catalog nor the migration deduplicates source files.

| Collection | Files | Shard |
|---|---:|---|
| Root research and early checkpoints | 1,905 | [files-root.jsonl](files-root.jsonl) |
| 2026-10-28 manuscripts and integration | 43 | [files-2026-10-28.jsonl](files-2026-10-28.jsonl) |
| 2026-10-28 continuation | 356 | [files-2026-10-28-continuation.jsonl](files-2026-10-28-continuation.jsonl) |
| 2026-10-28 window | 274 | [files-2026-10-28-window.jsonl](files-2026-10-28-window.jsonl) |
| 2026-10-29 branch consolidation | 9 | [files-2026-10-29-branch-consolidation.jsonl](files-2026-10-29-branch-consolidation.jsonl) |
| 2026-10-29 window | 240 | [files-2026-10-29-window.jsonl](files-2026-10-29-window.jsonl) |
| 2026-10-29 wrap-up | 3 | [files-2026-10-29-wrapup.jsonl](files-2026-10-29-wrapup.jsonl) |
| 2026-10-30 second window | 221 | [files-2026-10-30-second-window.jsonl](files-2026-10-30-second-window.jsonl) |
| 2026-10-30 window | 209 | [files-2026-10-30-window.jsonl](files-2026-10-30-window.jsonl) |
| 2026-11-01 window and recovery | 496 | [files-2026-11-01-window.jsonl](files-2026-11-01-window.jsonl) |
| 2026-11-02 evening | 287 | [files-2026-11-02-evening.jsonl](files-2026-11-02-evening.jsonl) |
| 2026-11-02 strategy | 1 | [files-2026-11-02-strategy.jsonl](files-2026-11-02-strategy.jsonl) |
| 2026-11-02 window | 266 | [files-2026-11-02-window.jsonl](files-2026-11-02-window.jsonl) |
| 2026-11-03 evening | 238 | [files-2026-11-03-evening.jsonl](files-2026-11-03-evening.jsonl) |
| 2026-11-03 window | 297 | [files-2026-11-03-window.jsonl](files-2026-11-03-window.jsonl) |
| 2026-11-04 recovery | 7 | [files-2026-11-04-recovery.jsonl](files-2026-11-04-recovery.jsonl) |
| 2026-11-04 window, including late backup | 168 | [files-2026-11-04-window.jsonl](files-2026-11-04-window.jsonl) |
| Numerical archive | 145 | [files-numeric_archive_20261027a.jsonl](files-numeric_archive_20261027a.jsonl) |
| 2026-10-28 recovery | 64 | [files-recovery_20261028.jsonl](files-recovery_20261028.jsonl) |
| **Total** | **5,229** | |

The numerical shard includes 143 binary parts and two metadata files. It does
not imply that the original archive is complete: the
[known 24-part gap](../PROVENANCE.md#known-numerical-archive-gap-predates-this-organization)
remains documented.

