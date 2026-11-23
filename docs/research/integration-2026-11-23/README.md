# Lossless branch integration — 23 November 2026

This record reconciles every branch visible at the start of the user-requested
integration onto main. It changes navigation and preservation tooling only.
The unrestricted mathematical target remains OPEN.

## Input source heads

| Branch | Exact commit | Root tree | Files |
|---|---|---|---:|
| `main` | `0a04d2e31ea495a6d9a360483f42154d694d959e` | `209c2d04f890b4857533c63340e6bfc2950658ae` | 10145 |
| `research/2026-11-20-duality-contact` | `a2746f4ec8ccca01bb07594adb5ea683807063c0` | `0fe8b12e777bf9399758edd1bb5303d0ace82f64` | 10428 |
| `research/2026-11-21-communication` | `b85c88e5b674c27b735844ca1719683a597674fc` | `45524506c614fef07b4117bf9dedbdce644b7bdc` | 10640 |
| `research/2026-11-22-native-repair` | `003e48f1d40be17af2b647050ea35fbce0ff05d2` | `b57b3005cbea2b5f98658bf9d2ddc29d47047b6c` | 10876 |
| `research/2026-11-22-rigorous-transfer` | `003e48f1d40be17af2b647050ea35fbce0ff05d2` | `b57b3005cbea2b5f98658bf9d2ddc29d47047b6c` | 10876 |

The 20 November contact tip is an ancestor of the 21 November communication tip.
The latter and the 22 November tip diverged from the original main. The two
22 November ref names identify one commit. A real merge retains both distinct
continuations and therefore every recorded input commit.

## Exact preservation

The complete union has **11,371 original file paths**.
Only seven paths had competing source versions: the three root handoffs,
CURRENT_STATE, OPEN_PROBLEMS, APPROACHES and repository_layout.py. No dated
research proof, audit, source index, experiment or data file conflicts.

The merged tree retains every original research/data object at its original
path. Ten maintained navigation/tool paths are updated; all four source heads'
versions of each are retained as **40 exact branch-specific archive
copies**, with original SHA, mode, type, size and source commit in
[preservation.json](preservation.json). Existing archives and historical
manifests are unchanged. Identical blobs at different source paths retain their
separate provenance. Archive destinations are under
[the pre-integration archive](../archive/2026-11-23-before-integration).

The archive resolver now accepts multiple destinations for one path/version
only when the full object identity agrees. It retains all attestations, chooses
a deterministic canonical resolution, verifies every destination and rejects
cycles including noncanonical branches. Explicit same-window version archives
also support recorded shortened labels with a matching 7–40 character hash
suffix and unchanged extension. Eleven focused regression tests cover the
actual duplicate versions, historical naming convention and invalid cases.

The exact target/launch bytes and the marked target in the new checkpoint are
checked independently. All three imported window inventories and their indexed
source hashes are verified. The combined mathematical navigation is the
[integrated frontier](RESEARCH_FRONTIER.md); inherited catalogs remain frozen.

## Reproduce the preservation gates in a normal checkout

```bash
python -B tools/test_repository_layout_preservation.py -v
python tools/repository_layout.py verify
python tools/research_index.py verify
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-05-milestone2
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-06-recovered
python tools/research_index.py verify --catalog docs/research/catalog-2026-11-19-integrated
python tools/verify_recovery.py
python tools/verify_integration.py
python tools/verify_integration.py --manifest docs/research/integration-2026-11-23/snapshot.json
```

Connector verification uses the same tools' complete-tree JSON mode, exact
materialized manifest/index/navigation bytes and GitHub ancestry comparisons.
An omitted local Git ancestry check is explicitly distinguished from the
separate remote ancestry receipt. Verification checks preservation and
provenance; it does not re-prove mathematics or rerun numerical experiments.

The [snapshot](snapshot.json) records every input branch and its full tree
identity. Original branches are retained. Historical Markdown copies preserve
their original bytes and relative-link context; browse the recorded original
commit for that context or use the current exact-version locator.
