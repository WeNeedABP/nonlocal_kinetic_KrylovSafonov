# Catalog snapshot — second 5 November research milestone

This immutable snapshot inventories all **5,292 files** at research commit
`959cde99729f511cc6d5b5e7b9a63c9c71a4cafa`, tree
`1fdf230796e8ba1522b892216e1d6906663da51d`. It includes every inherited
path and the research added through that milestone. It does not inventory
this catalog itself or work committed after that source commit.

The inventory of paths, blob identities, modes, types and available sizes
comes from the complete, non-truncated authenticated GitHub tree. The
standard repository indexing tool imported **42 matching-version summaries**
and **47 source-header excerpts** from the selectively materialized exact
source files. Missing historical indexes are explicitly listed in
`snapshot.json`; their summaries remain available in the older frozen
[historical catalog](../catalog/README.md). This new snapshot has a complete
file inventory, not a newly comprehensive mathematical summary or audit.

No main-branch comparison was requested for this build. Accordingly the
tool's default comparison baseline is the snapshot itself; its `main`
provenance label means equality to that baseline, not a claim that these
research-branch files were merged into upstream main.

Search this snapshot explicitly:

~~~bash
python tools/research_index.py search "coercive minimum" \
  --catalog docs/research/catalog-2026-11-05-milestone2
~~~

The [current research source index](../../../research/2026-11-05-native-overlap/SOURCE_INDEX.md)
records newer exact proof/audit identities as research continues. Matching
bytes establish version agreement only. Read the actual proof and matching
review before relying on a mathematical claim. The unrestricted target
remains unresolved.
