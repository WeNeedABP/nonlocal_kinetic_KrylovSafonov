# Exact sparse recovery of the current research repository

Scope: repository access and preservation; no mathematical claim is established here.

The selected GitHub connector resolved `nonlocal_kin_krylov` to
`lukasniebel/nonlocal_kinetic_KrylovSafonov`. The observed default branch was
`main`, at commit `37ab354a2f503457eb4a375cb8c360be4b3418cf`; its complete root
tree was `ceb06fd58cfec770d02cd6f7976833f3bea6a62d`.

There was no existing local checkout. Direct HTTPS Git clone lacked CLI
credentials. The authorized connector supplied the recursive tree and Git commit
metadata. The recursive response was not truncated. It contains 5,943 blob
entries and 98 child trees. All 99 tree objects, including the root, were
reconstructed from exact entry names, types, modes and object IDs and matched
their expected Git SHA-1 values.

The exact commit object was reconstructed and its SHA-1 matched the observed
head. Its author and committer timezone offsets are both `+0100`; the GitHub
JSON normalizes the timestamps to UTC, so the original offsets were recovered
by checking candidate encodings against the known digest. The commit message
has no terminal newline. No commit identity was fabricated or replaced.

The local branch is `main`, with upstream `origin/main` and remote URL
`https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov.git`. The full
base tree remains in the index. Unmaterialized historical entries have
`skip-worktree`; the exact current commit is a shallow boundary. Historical
blob bytes are fetched only when needed. This is an exact sparse local
representation of the current tree, not a claim that all historical blob
contents or the entire commit history were downloaded.

At completion of the initial reconstruction, 21 existing working files matched
their exact base blobs. `checkpoint.md` was already being updated by the parent
worker and was preserved. No working file was overwritten by reconstruction.

## Exact materialization protocol

Use the GitHub connector's `fetch_file` at the frozen commit, or `fetch_blob`
with an expected SHA obtained from the exact tree. Save a JSON object containing
`path`, `sha`, `content`, and `encoding` (`utf-8` or `base64`); preserve the
returned content string exactly. JSON can be written with `apply_patch` because
any newline added to the JSON container is outside the encoded content string.

Run `python research/2026-11-10-transport/provenance/materialize_connector_blob.py response.json`.
It verifies the blob hash and HEAD path, imports the exact Git object, writes
only absent files, refuses to overwrite edited files, and clears `skip-worktree`
for the materialized path. A list of such response objects is accepted for a
batch. New research files are ordinary working files and do not use this helper.

Whole-tree integrity is preserved by keeping the full original index and by
publishing only task-owned deltas against the observed upstream tree. Do not
stage missing historical files as deletions. No publication was performed by
this recovery worker.
