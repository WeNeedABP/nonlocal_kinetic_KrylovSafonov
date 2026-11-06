# Complete catalog of the recovered integration payload

This frozen catalog inventories **all 5,458 files** in integration commit [`4a85324`](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/4a853244d39f5d46ad0f94310c2a2eb8d11ba3a7), tree `2f722669fd8a7bf14dae7ea7e612097469cf97e0`. That commit has organized main `c747b08` and recovered tip `b84ef4c` as parents. The catalog itself and the later verification receipt are added in a following documentation commit and are intentionally outside their own input snapshot.

It includes the complete organized repository, all 97 native-overlap research files, the 24-file milestone-two catalog, exact prior navigation versions and the recovery records. It does not claim recovery of unidentified later descendants of `b84ef4c`. See [the recovery report](../recovery-2026-11-06/README.md).

## Exact coverage

| Inventory field | Value |
|---|---:|
| Integrated payload files | 5,458 |
| Organized-main comparison files | 5,300 |
| Catalog shards | 23 |
| Imported source indexes | 24 |
| Unavailable source indexes | 0 |
| Files with imported summaries | 4,573 |
| Files with available source-header excerpts | 29 |
| Imported summary entries | 4,782 |
| Matching-version summary entries | 4,766 |
| Different-version historical entries | 16 |

Every file has its exact Git blob SHA, mode, object type, byte size and collection. The complete input tree was read back from GitHub and matched to the verified candidate. Source indexes were read in full and hash checked. Header excerpts are present only where source bytes were materialized; this does not limit inventory coverage. The metadata field `backup_additions` uses source-context comparison for archived versions and is not the count of newly added physical paths; the recovery payload adds 158 physical paths and updates 16 maintained files relative to organized main.

## Search and verify

From the repository root:

~~~bash
python tools/research_index.py search "source cohort" --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py search "fan" --catalog docs/research/catalog-2026-11-06-recovered --collection 2026-11-05-native-overlap
python tools/research_index.py search "exponential" --catalog docs/research/catalog-2026-11-06-recovered --include-historical --json
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/verify_recovery.py
~~~

Search returns matching-version source summaries by default and can retain historical entries explicitly. The original [5,229-source catalog](../catalog/README.md) remains the tool's default for baseline compatibility. Select this directory for the recovered integrated state. The [milestone-two catalog](../catalog-2026-11-05-milestone2/README.md) is an earlier frozen view and can also verify through its exact archived versions.

## Interpretation and maintenance

Imported summaries and headers are **source-reported retrieval aids**, not newly adopted mathematical verdicts. Role labels come from filenames. A matching hash identifies bytes; it does not prove a theorem, establish that a later audit covers all dependencies, or renew a historical research window.

Use [CURRENT_STATE](../CURRENT_STATE.md), [RESULTS](../RESULTS.md), [OPEN_PROBLEMS](../OPEN_PROBLEMS.md) and [claims.json](../claims.json) for the current scoped synthesis, then inspect the actual proof and matching audit. Preserve this snapshot after future work; build another explicitly dated catalog instead of rewriting history.

[Snapshot metadata and shard list](snapshot.json) · [Preservation provenance](../PROVENANCE.md)
