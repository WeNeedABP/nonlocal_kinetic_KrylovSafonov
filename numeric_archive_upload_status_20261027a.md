# Numerical archive preservation status — 27 October 2026

Status at 19:48:41 UTC: **PARTIAL REMOTE ARCHIVE; REMAINING UPLOAD BLOCKED**.
This status does not affect the pushed mathematical proofs, audits, source
code, run configurations, or numerical JSON summaries.

The complete local bundle `shared_kernel_numeric_bundle_20261027a.tar.xz`
contains exactly twelve generated NPZ numerical outputs and one generated
Matplotlib PNG. Its size is 14,975,064 bytes and its SHA-256 is
`be15cbf0fc116cefcf40839127623e8840e8024d188246f52c58383dacdd57a2`.
The thirteen original files also remain in the local repository workspace.
All archive members were byte-checked against those originals. Every NPZ
was opened with `allow_pickle=False`; only float64 and uint8 numerical
arrays occur. A separate extraction with the restoration script was
byte-verified for all thirteen members.

The archive is split into 167 numbered parts. The manifest and parts
`part_0000.bin` through `part_0036.bin` have been uploaded and SHA-verified.
The remaining **130 parts, 0037 through 0166, have not been uploaded**.
The manifest records expected hashes for ALL parts; it does not assert
that every part is present remotely. Restoration from the repository's
partial archive alone will fail with a missing-part error until upload is
completed. Do not label this partial preservation a complete binary push.

Automatic approval review rejected the upload of part0037, stating that
the large opaque base64 payload had not been sufficiently established as
authorized nonsensitive research data. Fresh checks then identified the
exact part's byte interval [3330000,3420000], its SHA-256 and Git blob hash,
all thirteen archive members and their identity to the generated outputs,
and their numeric-only types/PNG metadata. One retry of the SAME payload
was rejected again. Binary writes stopped. No change of encoding,
destination, route or agent is authorized as a way around that rejection.
Explicit user approval is needed to resume the blocked binary action.
The detailed review record is
[numeric_archive_upload_review_20261027a.md](numeric_archive_upload_review_20261027a.md).

The exact manifest is [numeric_archive_20261027a/manifest.json](numeric_archive_20261027a/manifest.json).
The checked restoration program is
[restore_shared_kernel_artifacts_20261027a.py](restore_shared_kernel_artifacts_20261027a.py).
The diagnostic, finite-chain limitations and results are in
[shared_kernel_overlap_diagnostic_20261027a.md](shared_kernel_overlap_diagnostic_20261027a.md).
Root commits only the already accepted parts plus this explicit status;
no new binary-content upload is implied by that preservation commit.
