# Numerical archive preservation status — partial; further upload declined

**User decision, 28 October 2026: leave the remaining archive pieces unuploaded.**
The user declined the proposed further binary transfer. This upload task is
parked; no automatic retry or renewed approval request is scheduled.

**PARTIAL: 143 of 167 archive parts are preserved.** This recovery adds
106 original pieces to the 37 already committed. The remaining **24 parts**
are **0115–0123 and 0152–0166**, totaling **2,105,064 bytes**.

Automatic approval review rejected part 0152 and its one evidence-based
identical-payload retry. The second rejection acknowledged that the data
are reproducible synthetic research output, but required explicit approval
for this exact binary payload and GitHub destination. No further binary
upload, alternate route, or alternate encoding was attempted.

The complete local original archive contains twelve shared-kernel NPZ
datasets and one diagnostic PNG. It is 14,975,064 bytes, with SHA-256
`be15cbf0fc116cefcf40839127623e8840e8024d188246f52c58383dacdd57a2`.
All 167 local parts match the original manifest. Local restoration in a
separate directory reproduced all 13 original files exactly. No regenerated
output was substituted for an original archived output.

The [pending-parts record](recovery_20261028/pending_archive_parts.json)
lists every missing filename, size, Git hash and SHA-256 hash. The
[manifest](numeric_archive_20261027a/manifest.json) remains unchanged.
[Creation metadata](numeric_archive_20261027a/creation_metadata.json)
records the exact original tar/PAX and XZ settings.

The repository-only archive is **not restorable** in its deliberately partial
state. The existing restoration program can be used with a complete local
archive; its command is:

```sh
python restore_shared_kernel_artifacts_20261027a.py
```

The [restoration program](restore_shared_kernel_artifacts_20261027a.py)
checks every part, the whole archive and every output. It currently reports
missing parts when used with this partial repository archive.

The prior window's rejection is preserved in
[numeric_archive_upload_review_20261027a.md](numeric_archive_upload_review_20261027a.md).
During this recovery, parts 0078/0079 were accepted after targeted synthetic
reproduction; part 0152 remained blocked even after further full simulations
and the plot reproduced exactly. The [recovery audit](recovery_audit_20261028.md)
records the entire chronology, reproduction evidence, file comparison and
preserved newer merge. The exact
[second rejection](recovery_20261028/part_0152_evidence_based_retry_rejection.json)
is also retained.

Disposition: retain the existing 143 parts and leave the other 24 unuploaded
per the user's decision. Reconsider this transfer only if the user explicitly
requests it later.
The [numerical diagnostic](shared_kernel_overlap_diagnostic_20261027a.md)
retains its finite-chain scope and mathematical limitations.
