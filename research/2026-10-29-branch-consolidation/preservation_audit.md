# Independent branch-preservation audit

Reviewer: /root/branch_preservation_audit. Read-only remote inspection.

Observed branch tips:
- main: f62fa76e18f1267d1e91537ea6df645377f91140
- continuation: 247f0f270712f281955e2aae3af8bb18bd715df2
- synthesis: 4bbe38c2bbda7deee471ab9a54a3104078af6fd1

The main/continuation merge base is334618b78943dc99502a3a640645c4ce9b95ac32. Main has3 additional commits and continuation has12. Main's delta contains74 files, all additions or modifications, no deletion. The synthesis tip is already an ancestor of both branches. Retaining main and continuation as merge parents preserves the complete three-branch history.

Main's changed existing files are README.md, SUMMARY.md, checkpoint.md, execution_window_20261028_8h_a.md, and research/2026-10-28-window/{README.md,SOURCE_INDEX.md,manifest.json,entropy_approximation_post1234_result_map.md}. The last five are main-only changes and should be retained at their original paths unchanged. The three root summaries have independent updates on both sides; reconcile them and retain exact originals in a preservation subdirectory. All main-only added proofs and audits must remain at their original paths.

Both checkpoints mark the unrestricted target UNRESOLVED; their complete authoritative marked target blocks are byte-for-byte equal. Do not adopt any summary wording that implies a complete solution. Closed windows remain historical, not newly activated by this branch merge.

Main's later mathematical additions that must remain visible in the consolidated overview/checkpoint:

1. CWH/RCH/LPW proper classes: bounded deterministic radial-channel complexity and square approximation on long logarithmic windows, with log-periodic and some aperiodic tiling corollaries. Shared deterministic geometry and bounded complexity are additional hypotheses. Keep these alongside the continuation's different accelerated/focal/algebraic classes.
2. UCE: conditional occupation entropy passes both actual-law limits and finite-channel removal. This pays an interface; it does not derive unrestricted entropy input.
3. BCI/FFR9: exact fixed-annulus binary current and fixed-prior smoothing limit. No uniform rate across varying sharp-profile priors or infinite-activity passage is supplied.
4. IPB: intrinsic posterior-band information budget of order alpha^(1/6) for arbitrary actual priors. Between-tag coefficient covariance and physical compensator remain unpaid; within-tag bands do not pay them.
5. IPR/IPH: conditional inverse-pressure/flux criterion and exact heat identity. Initial inverse pressure, third/fourth moment flux, and boundary passage remain unresolved.
6. AAP/AMV additive replacement calibration is velocity-only under additive actual dynamics. The spatial kinetic extension and wrapped centered-current candidate remain conditional/unverified.

No semantic contradiction was found between these late main claims and the continuation's unresolved-target status. Preserve separate result maps and audits instead of silently treating the later continuation as superseding all main-only results.

Recommended final verification: complete recursive tree coverage (not GitHub compare's300-file cap); every original leaf retained at its original path or exact archived blob; both tips ancestors of final main; byte-equal target; only after verifying those facts delete the two obsolete branch references. Branch deletion then removes names, not commits or research.
