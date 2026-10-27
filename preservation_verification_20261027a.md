# Preservation verification for the 27 October 2026 research window

The complete original remote tree at
`6612122f04d0fb6c9613e2093ce3c4e904ce10ac` was retrieved recursively and
compared with the complete tree at
`169fe39e8e4c549446d5010c072123c30b248407`.
All **1629 original blob paths remain present**. The only original paths
whose content hashes changed are `README.md`, `SUMMARY.md`, and
`checkpoint.md`, the established navigation files. Other research changes
are additions. Expected-head non-force ref updates preserve the existing
branch history and unmaterialized files.

The full inherited checkpoint is retained as
`checkpoint_before_20261027a.md`. The entire previously pushed large
summary is retained byte-for-byte as `SUMMARY_archive_at_055480d.md`, using
its existing blob `b79b285396a2880ffb0740d37e712b90fd7bade5`.
Current-window index parts record exact Git blob hashes of source bytes.
Frozen proof hashes in scoped audit headers were checked against those
sources. The authoritative target marker contents in `checkpoint.md`
remain byte-identical to `launch_message.txt`, including encoded spaces.

The complete local numerical bundle is 14,975,064 bytes, SHA-256
`be15cbf0fc116cefcf40839127623e8840e8024d188246f52c58383dacdd57a2`.
Its thirteen members are byte-identical to the generated twelve NPZ outputs
and one PNG. The restoration program was run to a separate directory and
all restored member bytes were compared. Every NPZ has only float64/uint8
arrays and was read with `allow_pickle=False`. The bundle hash was checked
again at the final preservation stage.

The archive manifest and37of167parts are committed. The remaining130parts
were NOT uploaded after automatic approval review rejected part0037 and
an evidence-based retry. This is an explicitly partial remote archive,
not a successful complete binary push. See
`numeric_archive_upload_status_20261027a.md` for the exact remaining action,
review reason, and restoration limitation. All original numerical outputs
and the full archive remain in the local workspace.

Final navigation and the execution boundary are recorded in `checkpoint.md`
and `execution_window_20261027_8h_a.md`; their final commit is the latest
ordinary successor in main, verified by a separate ref/tree readback.
This record describes preservation evidence, not a formal verification of
any mathematical proof or a claim that the unrestricted target is solved.
