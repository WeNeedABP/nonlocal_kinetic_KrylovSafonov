# Exact rendering-only source repairs

Date: 2026-11-09 UTC. Auditor: `/root`.

I compared the complete old and new bytes for the two files below.
The exact previous sources are preserved in `versions/`. The earlier
mathematical reviews remain associated with their recorded hashes;
this record identifies the corrected current renderings.

## SLP

- Previous source `7879700e381e7b3ac2a2572ad3c697e79888163c`,
  preserved as `versions/sublinear_overlap_linear_tensor_potential_v1.md`.
- Current source `a5d0e9798b7d8e8057903733d72a059622422968`,
  `notes/sublinear_overlap_linear_tensor_potential.md`.
- The ONLY change replaces a literal form-feed followed by `rac12`
  with the intended LaTeX command `\frac12` in SLP4's second term.
  The coefficient is the same one explicitly reconstructed in the
  independent audit `native_audit_sublinear_overlap_and_linear_cutoff.md`,
  blob `5e377b1f5b5673b3adb3a3754caa2dd9aafa11c8`.

The reviewed identity, all hypotheses, subsequent formulas and scope
are unchanged. Historical dependencies naming the old hash continue
to identify that exact old source, now also available in `versions/`.

## PMN

- Previous source `b9c58385608b8546470960ece48fd1f19bc3c014`,
  preserved as `versions/probability_mark_normalization_retains_critical_label_action_v1.md`.
- Current source `07baeac69ee3203a15e67b79a809827a5c9bb664`,
  `notes/probability_mark_normalization_retains_critical_label_action.md`.
- The ONLY changes insert the missing backslash in `\mathcal B`
  in PMN4 and replace a literal vertical-tab followed by `arepsilon`
  with `\varepsilon` in PMN6.

The root mathematical audit of PMN names the corrected source hash.
No estimate, sign, coefficient or mathematical scope was changed by
these rendering repairs.
