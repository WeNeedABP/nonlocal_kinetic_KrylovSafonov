# SC-OVP30-A1 — Scope and provenance check for HAO v3 and HBP v3

Date: 2026-11-18. Reviewer: `/root/repository_identity`.
Status: **Scope/provenance revisions checked; no mathematical estimate changed.**

## HAO30 v3

The exact authoritative version is `76724138506cf16803e04fc7a75944d89e85531f`, `root_homogeneous_angular_kernel_occupation_estimate.md`. Its exact local bytes have that Git blob hash. Version 2 is preserved at `1ea2739e3064b519b0eebe5ff54d780806b3b267`.

A section-by-section comparison verifies that Sections 2--7 and 9, including every estimate (2)--(18), are byte-identical to version 2. Section 1 adds the explicit exclusion of a continuous velocity martingale part to the already stated zero symmetric-truncation velocity drift. This is precisely the pure-jump weak equation used throughout the proof; it removes an ambiguity rather than adding a new proof claim. Section 8 replaces the previously outstanding proper-class Holder interface notice by an explicit reference to the now completed HMC30 proof, `184e39a61669320a86be09b4da6d97b60743d16f`. It still separates that selector/exit/growth argument from the occupation estimate itself.

The introductory provenance now explicitly credits AHE, `bb5dd8a68045c68edd1230d1c2add19aca887eea`, its audit `3cb462fbc1216085e84b1124bf59507840214851`, AWH, `0b64fc679584db026487d014aca8e9a77b1a8181`, and its audit `594d54a21e0ccaf56b9eae7f1e95897979a083b9`. These sources were read in full during this run. They contain the prior angular/Hilbert L log L and proper-class Holder route, including weighted-square radial remainders. The revision correctly identifies the quantitative improvement here as an L^gamma occupation estimate with arbitrary initial probability and no initial moment assumption. It does not claim first angular occupation or first angular Holder regularity.

The existing HAO independent mathematical audits remain applicable to all unchanged proof steps, including the moment-free weak-chain addendum `bbabbf8ac31ca89bcc846a48e7d697a90615aeec`.

## HBP30 v3

The exact authoritative version is `d3f7122132df16179a50cae55ad02bc1c5fd9ab0`, `scalar_anchored_hilbert_feature_occupation.md`. Version 2 is preserved at `57031d3a3b7f1aea83aec39792d3c71b42963e1f`, with independent mathematical audit `8c91c741054d41627a9d29c59b056b1641a86f69`.

Version 3 adds the same recovered AHE/AWH attribution and distinguishes the L^gamma/no-initial-moment quantitative result from the older qualitative Hilbert/angular regularity scope. It records the precise directional issue: AHE's displayed Hilbert label is direction-independent, but its direction-uniform posterior estimate may be applied separately to each member of a bounded angular family before finite-sphere integration. No unbounded angular point-evaluation construction is asserted. The actual theorem, anchored projection proof, Gaussian bridge, cascade, and strict comparison with HFC summable-coordinate boxes are unchanged.

This paragraph is a version-content certification, not a replacement for the independent HBP mathematical review. Its existing v2 audit continues to cover the unchanged proof.

## Remaining scope

Neither provenance correction broadens the actual coefficient hypotheses to arbitrary measurable radial rows. The intrinsic radial-feature obstruction remains valid, and the unrestricted repository target remains open.
