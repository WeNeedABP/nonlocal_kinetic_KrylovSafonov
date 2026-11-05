# Exact source materialization record

Date: 2026-10-26. Parent verification during milestone7 preparation.

Two fetched historical sources had acquired one extra terminal newline in
local materialization. Their bytes excluding trailing whitespace were
compared and found identical to the canonical GitHub blobs. The original
canonical bytes have been restored; no mathematical edit was made.

| Source | Local materialized hash cited in some new notes | Canonical repository blob |
|---|---|---|
| velocity_slab.md | 59ae9843af5ab056e8dc9808e5e761868002d73b | 3f65b913c359299715b94c7002dc9d2f8d9a5619 |
| fractional_dispersion_core_transfer_20261025.md | e670808a2c7a55e0e38609c7ff28f04163d58a83 | 4935fbb17dbd82daf7f7bf61d6c0ac31c3d2d4de |

Frozen new proofs and reports retain the hashes of the exact local copy
actually read. This table records the byte-level correspondence. The
canonical old sources will not be rewritten merely to normalize a local
fetch artifact.
