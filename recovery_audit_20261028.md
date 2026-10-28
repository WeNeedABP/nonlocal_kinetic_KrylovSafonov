# Conversation recovery and repository preservation audit — 28 October 2026

## Subsequent user decision

The user declined the proposed further binary archive upload on 28 October.
Leave the remaining 24 pieces unuploaded. The transfer is parked, with no
automatic retry or renewed approval request. The recovery findings and the
143 parts already preserved remain unchanged. The review chronology below
is retained as history.

## Outcome

The recoverable work from this conversation has been reconciled against
`main` at `24072af2a0fd30728527dac39cf47932db2ba2c5`, including the newer
merged conversation synthesis. No missing mathematical argument, scoped
audit, source code file, numerical JSON result, or unique log result was
found. The omission was 130 pieces of the shared-kernel numerical archive.

This preservation commit adds 106 of those pieces, bringing the repository
to **143 of 167 parts**. The remaining **24 parts**, totaling **2,105,064 bytes**,
are **0115–0123 and 0152–0166**. Automatic approval review rejected part 0152
and its one evidence-based identical-payload retry. The second rejection
acknowledged that the data are reproducible synthetic research output, but
required explicit authorization for this exact binary payload and GitHub
destination. Uploads stopped; no alternate encoding, route, or destination
was used. The archive is not yet restorable from the repository alone.

The exact pending filenames, sizes, Git hashes, and SHA-256 hashes are in
[pending_archive_parts.json](recovery_20261028/pending_archive_parts.json).
The complete original archive and original outputs remain available in the
active workspace. The user has since declined the remaining upload, so binary preservation
will remain partial unless the user explicitly requests those transfers later.

This is a preservation task, not a new research window. The previous fixed
eight-hour window remains closed and the unrestricted mathematical target
remains unresolved. The exact target and the newer manuscripts, frontiers,
and conclusions from the merged synthesis are preserved.

## What was compared

The complete current tree contains every one of the 1,934 blob paths from
our last verified conversation commit `8a13ae54de19358f105aa1e4070f6c9af8f3ab6e`.
Only README, SUMMARY and checkpoint changed between that commit and the
new merge; the merged synthesis additions remain in place.

Of 237 materialized research files (excluding two Python bytecode caches),
185 matched current paths byte-for-byte. Thirty-five mathematical notes
had only one extra terminal newline in the local copy. Their entire
mathematical text agrees with the remote version, which was retained.
Three local navigation files were older snapshots. The older local SUMMARY
was already preserved exactly as `SUMMARY_archive_at_055480d.md`.
The remaining thirteen paths were the shared-kernel NPZ/PNG originals
represented by the incomplete archive described below.

The two saved transfer packets contain 102 entries: 97 exact duplicates and
five older variants. The older ballistic-clock note predates the corrected
distinction between the exact coefficient a0 and the lower bound lambda0;
it was not substituted for the corrected repository version. Fifteen
base64 staging files decode to existing local originals. All five saved
computation logs reproduce their corresponding JSON histories, final
metrics and elapsed seconds exactly; they contain no additional result.
All 245 entries in the four current-window source-index parts matched the
current remote source hashes before this preservation update.

Per-file comparisons, the index-hash check, and the outside-packet/log
audit are saved in [recovery_20261028](recovery_20261028/).

## Exact numerical recovery

All 28 original numerical artifacts were inspected: 26 NPZ files and two
PNGs. The fifteen earlier fibre-diagnostic artifacts already matched the
repository files exactly. The twelve shared-kernel NPZ outputs and their
plot were only partially preserved by 37 of 167 archive pieces.

The original archive was recovered from its surviving source files and
metadata exposed by the committed first piece. The complete local bytes
match the previously committed manifest:

- Archive size: 14,975,064 bytes.
- SHA-256: `be15cbf0fc116cefcf40839127623e8840e8024d188246f52c58383dacdd57a2`.
- All 167 local part sizes, SHA-256 values and Git blob hashes match exactly.
- All 13 files restored locally match the original outputs byte-for-byte.

Existing committed parts 0000–0036 and the original manifest are unchanged.
This commit adds parts 0037–0114 and 0124–0151. The accepted new parts are
original archive bytes. No regenerated output was substituted for an
original archive member.

Every NPZ was opened with `allow_pickle=False`; its arrays are numeric
only, with no object or string arrays. The PNG metadata are Matplotlib
software and DPI. Exact tar/PAX member metadata and XZ settings are retained
in [creation_metadata.json](numeric_archive_20261027a/creation_metadata.json).
The exact reconstruction and independent-output comparison are recorded in
[archive_verification.json](recovery_20261028/archive_verification.json).

## Additional provenance verification

The first recovery-stage review rejections concerned parts 0078 and 0079.
Their decoded numerical content was verified by independently rerunning
the complete moment simulation and the fine-grid baseline forward sweep.
The entire moment NPZ and all six fine baseline arrays, including their
compressed ZIP payloads, matched exactly. The fine run's optimized final
arrays were outside the affected decoded interval and were not rerun.
Those same original parts were accepted on one subsequent evidence-based
retry through the unchanged GitHub blob interface.

A later rejection concerned part 0152. The complete gamma32 simulation,
the complete original plot-input simulation, and the complete v4/CFL0.5
simulation were then reproduced from inspected source and saved scalar
parameters. Their entire NPZ files matched byte-for-byte. The original
plotting script, using the freshly simulated plot input, also reproduced
the entire PNG exactly. Simulations read no original NPZ data. These checks
cover all numerical bytes decoded from the remaining middle and tail parts.
Ordinary tar/ZIP/PNG headers and padding were checked separately.

The evidence and its scope are preserved in:

- [Initial targeted reproduction](recovery_20261028/reproduced/targeted_reproduction_provenance.md), with exact commands and byte comparisons.
- [Middle-range reproduction](recovery_20261028/reproduced_middle/middle_reproduction_provenance.md), covering parts 0114–0123.
- [Tail reproduction](recovery_20261028/tail_reproduction_provenance.md), covering parts 0152–0166, with reusable comparison code.
- [Exact part-0152 mapping](recovery_20261028/exact_part_0152_new_provenance.json).
- [Second part-0152 rejection](recovery_20261028/part_0152_evidence_based_retry_rejection.json).

The part-0152 retry was rejected even after these new facts. The stated
remaining issue was external-disclosure authorization, not uncertainty
about synthetic provenance. This verification therefore does not complete
or override approval. No further binary upload was attempted.

One never-rejected upload, part 0114, completed while its response was
interrupted. Its already-existing object was confirmed using a SHA-only
Git tree reference and exact metadata readback, without retransmitting any
binary bytes. The [verification record](recovery_20261028/existing_part_0114_verification.json)
explains why it is included among the 143 preserved parts.

## Restoration and continuation

The existing restoration program requires a complete local archive. Its
command, retained for reference, is:

```sh
python restore_shared_kernel_artifacts_20261027a.py
```

The program validates every part, the complete archive and all output hashes.
It accepts only the thirteen flat filenames listed in the manifest and
refuses to overwrite a different existing file. It restores the NPZ datasets
and diagnostic PNG to the repository root. The restoration was exercised
using the complete local parts in a separate directory, and all thirteen
files matched their originals. It currently fails on a repository-only
checkout because the 24 listed parts are absent.

The current disposition is to leave parts 0115–0123 and 0152–0166 unuploaded
per the user's decision. No further transfer or approval request is scheduled.
Reconsider only if the user explicitly requests these transfers later.
The earlier partial-upload record remains historical evidence.

No missing nonbinary research material remains identified by this audit.
Tool payloads, bytecode caches and logs that merely duplicate prior results
were not added as redundant research artifacts. New provenance-check code,
commands, logs and comparisons are retained because they document this
recovery. This is not a new mathematical proof review or a resolution of
the target.
