# Order dependence • 13 December 2026

See the [root checkpoint](../../checkpoint.md) for the precise target and clock.
**DISPROVED in general.** Read the [proof](proof/order_transition.pdf), [TeX](proof/order_transition.tex) and [resolution audit](audits/author_review.md).
All reviews are written AI assessments. Auxiliary routes are separate from this proof.
See [the preservation map](provenance/preservation.json) for prior navigation hashes.

FILE: research/2026-12-13-order-transition/proof/order_transition.pdf
SOURCE_HASH: 42c4b2dcb6ed2646dc9bb81804118f7ad16c19af
SUMMARY: Typeset standalone proof of Theorem 1 for sufficiently high dimension and contrast uniformly on compact intervals in 0 < s < 3/4.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Built from the accompanying TeX. No assertion of sharpness.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order-transition/proof/order_transition.tex
SOURCE_HASH: 7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b
SUMMARY: CHECKED. Theorem 1 gives no uniform modulus across half order. Lemma 2 uses moving offsets and iterative square estimates. The last section constructs genuine classical solutions.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Standalone. The iteration needs P/2 < min(P,2P−1). No conclusion at s = 3/4.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order-transition/audit_packet.md
SOURCE_HASH: bdda749bc5b40d61276e056448b3602765f9dc9a
SUMMARY: Exact target and identifiers for the current full proof.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: The original launch file supplies the marked text. See order_release.md for the matching audit.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order-transition/audits/author_review.md
SOURCE_HASH: d9d9844a029eb5f18bbf2998d4b78839d60ab5cb
SUMMARY: Author reconstruction of the main estimates, version comparisons and provenance of all written reviews.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: No formal certification. Theorem 1 requires sufficiently large dimension and ratio.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order-transition/audits/order_final.md
SOURCE_HASH: 2c7dca2aeb989184dfac288578ae36eba631f564
SUMMARY: Second version. NO_GAP_FOUND. Raised a notation question concerning exponents above one.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See versions/second. Current text uses the requested range.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order-transition/audits/order_referee.md
SOURCE_HASH: 512e9f49954a7019d80f8f7763e736fce4217cab
SUMMARY: First version. NO_GAP_FOUND on the entire argument. Two minor clarifications.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See versions/first and the revision record.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order-transition/audits/order_release.md
SOURCE_HASH: 6a232e545e3113450523c75de9796e23bbb7a803
SUMMARY: Final version. NO_GAP_FOUND on the full standalone proof for each allowed compact interval.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Applies to the exact source identified in audit_packet.md. The parent checked the launch transcription separately.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order-transition/audits/order_stress.md
SOURCE_HASH: 64b39191cef8471d572bbd34b075d9537e9bd580
SUMMARY: First version. NO_GAP_FOUND in full argument, including martingales, level accounting and transfer.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See versions/first for the source and packet.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order-transition/audits/phase_review.md
SOURCE_HASH: 12b069fa8788c106503dca13213b380a1bda6822
SUMMARY: First version. NO_GAP_FOUND. Includes the lattice induction, rescaling and three minor exposition points.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See versions/first and author_review.md for the changes.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order-transition/notes/order_set.md
SOURCE_HASH: dc2f4b972f651b81cd27198709a40a8fd309a53e
SUMMARY: Two distinct order boundaries for the displayed fixed choices follow by combining Theorem 1 with the recorded near-zero and near-one results.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses PPD39 and the near-local chain for the boundary deduction only. No claim about connectedness or sharp endpoints.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order-transition/notes/periodic_resets.md
SOURCE_HASH: f7d8490f95f6dac9855a2070d7436ba6f85fa1aa
SUMMARY: Alternative working argument with capped intermediate pulses and periodic full corrections for 2s < 3/2.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses the earlier December construction. No separate whole-proof audit. Independent of the proof of Theorem 1.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
