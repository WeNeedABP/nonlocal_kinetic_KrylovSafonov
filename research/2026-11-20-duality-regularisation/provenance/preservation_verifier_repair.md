# Preservation verifier repair during the 20 November continuation

The inherited 19 November preservation overlay already contains the exact
earlier proof version
`research/2026-11-19-duality-regularisation/versions/challenge_positive_matrix_brier_risk_log_coercivity_3c2c2d1.md`
with full blob `3c2c2d115d14b0a7ea09f0dfe0fb458bf1744cd5`.
The inherited verifier nevertheless accepted only destinations under
`docs/research/archive/`. Therefore its path gate rejected this existing
record before inspecting any new research. The previous checkpoint also
reported that final Python checks had not been rerun after interruption.

The repair admits this repository's exact proof-version convention:
`research/<same-window>/versions/<original-note-stem>_<first-seven-hash-digits><suffix>`.
It still requires a valid full object hash and source commit, distinct
canonical relative paths, identical window and note name, and the complete
object identity and mode checks. Other destinations remain rejected. The
focused positive and negative cases are recorded in
`preservation_path_guard_checks.json`.

The previous verifier is preserved byte-for-byte at
`docs/research/archive/2026-11-20-before-continuation/tools/repository_layout.py`,
blob `347c8773558b8750046759abb529829ab01e15e8`.
The new window's explicit overlay registers that archive and the three
initial root navigation files. No historical proof, catalog, migration
manifest, or old overlay was rewritten to obtain a passing result.

Complete migration, recovery, integration and all three catalog inventory
gates were then run against a complete candidate Git-tree inventory.
Those inventory gates passed. Commit ancestry is checked separately using
the authenticated GitHub history; an inventory-only pass is not described
as a complete ancestry verification.
