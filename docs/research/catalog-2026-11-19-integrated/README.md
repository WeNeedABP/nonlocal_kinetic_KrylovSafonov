# Complete integrated research catalog — 19 November 2026

This frozen catalog inventories **all 9,291 files** in integration payload commit [`36a438db4701bc79751c1d228da652343cb53d08`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/36a438db4701bc79751c1d228da652343cb53d08). Its actual root tree is `d13bc2e533bb90a2239953400b9443f47b3b81db`. Its merge ancestry connects original main `da2eb315` and research tip `393ad2a`; the latter includes the late tip and both recovery branches are already in main's history.

The payload preserves both new research windows (**602 files**) and all **296 independent main-only research files**, their source/audit pairs, numerical outputs, inherited material, historical versions and every existing file. [Integration report](../integration-2026-11-19/README.md) · [Research frontier](../integration-2026-11-19/RESEARCH_FRONTIER.md).

## Exact scope and evidence

- [snapshot.json](snapshot.json) records the immutable input, all shard names/counts and exact source-index inputs.
- 43 exact source-index inputs were materialized and hash-checked. No source index was unavailable.
- 6,851 source-reported summary entries cover 6,427 files. 6,799 match the inventoried source version; 52 are explicitly retained historical different-version entries.
- The new morning proof/scope/independent-review format contributes every one of its 245 cited occurrences across 121 claim headings. Repeated reviews retain separate claim/line provenance. All 26 older source-index parser outputs remained unchanged in the corpus regression check.
- Every file has its Git blob identity, mode, object type and size. Filename-based roles and imported summaries are retrieval aids. A hash match does not validate a mathematical argument; the integration does not re-prove historical claims or run experiments.

The catalog inventories the named payload **before this catalog's own files and the verification receipt were added**. Those later administrative artifacts are separately verified against their published tree; they are not misrepresented as members of this earlier snapshot. All prior catalogs remain unchanged. The `backup_additions` field uses the index tool's historical comparison categories and is not a count of new theorems or a replacement for the 602-file addition manifest.

## Retrieval and verification

```bash
python tools/research_index.py search "forecast" --catalog docs/research/catalog-2026-11-19-integrated
python tools/research_index.py search "source" --collection 2026-11-19-morning-continuation --catalog docs/research/catalog-2026-11-19-integrated
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-19-integrated
python tools/verify_integration.py
```

Use `--include-historical --json` to inspect separately labeled historical version entries. Retrieve the full source and exact matching audit before reusing a result. Source-reported CHECKED or NO_GAP_FOUND is a written-review outcome, not formal verification. The unrestricted target remains OPEN.
