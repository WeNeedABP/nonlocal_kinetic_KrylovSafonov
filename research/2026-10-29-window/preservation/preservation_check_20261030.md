# Preservation check — 30 October 2026

Observed check: 2026-10-30 07:01:37 CET (2026-10-30T06:01:37Z).
Scope: recover saved work, verify repository persistence, archive any missing work, then pause. No mathematical investigation was resumed.

## Verified repository state

Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov, branch main.
Upstream checked before this preservation commit:
f27205b57490488f60d89579e36ea579b7e9e4a3;
complete tree 3d9a06036fb90b27f366a0a6573f32093715645b, 3050 entries, not truncated.

All 231 files in the final research manifest were present upstream with exactly the recorded Git blob hashes. The complete authoritative target was unchanged and matched the marked launch_message.txt block exactly.

## Local recovery

The local materialization had reverted to an older snapshot. Its initial 286 files had no paths absent from upstream. There were 11 differing files: seven older navigation/checkpoint/index documents, plus four historical mathematical files with only one extra final newline. None contained missing substantive mathematical work.

Thirty-three indexed files were absent locally but already present upstream. The 33 missing and 11 differing files were restored locally from the final upstream blobs, verifying all 44 downloaded byte hashes. Prior local copies were retained as temporary recovery backups. No older local state was pushed over the final research state.

An independent read-only worker also checked the workspace outside the repository. It found no unique mathematical draft, proof, computation result, or agent deliverable there. All 48 content records in the recovery payloads and separate four-file comparison matched the recovered repository exactly. All 25 tenth-configuration and 14 eleventh-configuration research definitions pointed to existing files.

## Additional work preserved

The five historical snapshot-tooling files listed below existed only in the workspace. They are now archived byte-for-byte in this directory, with their original meanings and limitations documented in README.md.

- snapshot_update.py: Git blob 6a14737884b668ae052c158e6300868370373de5.
- tenth_cfg.json: Git blob d56cc4129d5d730b4ed54270719f9d1e39fccd82.
- eleventh_cfg.json: Git blob 708152742eb29bb7ed1bebc6d9b686cb9a563cf7.
- tenth_remote_tree.json: Git blob 52f8dd20854ee341a446f2ba7bd10d94a5359f2f.
- eleventh_remote_tree.json: Git blob 7951b373ecdb17a3b040c5f0120875750d41fe6e.


Other outside files were reproducible Git inventories, upload change lists, an obsolete last-push record, or copies created for this recovery. They contained no additional research. They are not authorities for the current branch or mathematical status.

## Pause and handoff

The original research boundary remains 2026-10-30T00:16:04Z, after its fixed eight-hour window. This later operation is solely a preservation check authorized by the user; it does not renew that research window.

Outcome: all available substantive research is in the repository, remaining historical snapshot tooling has been archived, and research is PAUSED BY USER. The next mathematical obligations remain in ../root_final_continuation_obligations.md. This preservation commit is built on the complete verified upstream tree and uses a non-force expected-head update.
