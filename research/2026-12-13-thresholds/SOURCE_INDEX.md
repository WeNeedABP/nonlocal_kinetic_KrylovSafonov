# Order thresholds • 13 December 2026

See the [root checkpoint](../../checkpoint.md) for the precise target and clock.
**A single threshold is ruled out.** Read the [proof](proof/thresholds.pdf), [one-sided approximation theorem](proof/finite_tests.pdf) and [review and sources](audits/author_review.md).
All reviews are written AI assessments. Auxiliary routes are separate from this proof.
See [the preservation map](provenance/preservation.json) for prior navigation hashes.

FILE: research/2026-12-13-thresholds/proof/finite_tests.pdf
SOURCE_HASH: 20ca73c6aba80fc121d860a3c834397fe99778d1
SUMMARY: Typeset supplement on one-sided finite certificates, giving monotone rational endpoint limits.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See finite_tests.tex for enumeration and dependencies.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/proof/finite_tests.tex
SOURCE_HASH: b6e4425c43ebe364db69937837d009013ee55337
SUMMARY: Finite rejection cylinders on compact products give a decreasing outer approximation to all bad orders.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses thresholds.tex, [L] and the local Liouville part of [U]. No effective error rate.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/proof/thresholds.pdf
SOURCE_HASH: c1f2c0089f1674b924b3882a1372ce1bb14156bd
SUMMARY: Typeset paper on the extreme orders of failure, sharp contrast and large separations.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See thresholds.tex, especially (3)–(6), Lemma 3 and §5.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/proof/thresholds.tex
SOURCE_HASH: 50b7746bb5cd83f07008a261c2822928fb35a93c
SUMMARY: CHECKED. Joint local uniformity, near-total homogeneous gaps at bad tuples, countable threshold formulas and closedness. No single transition in general.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Theorem 1 uses [L] and [U] for endpoint exclusion. Corollary 2 additionally uses [C]. No quasiconvexity conclusion.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/audit_packet.md
SOURCE_HASH: 5b8c1bb7b88ac8f1ce2876213610babd44e9538d
SUMMARY: Target, manuscript and source identifiers for the main theorem.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use with review_main.md, review_threshold_2.md and the sector audits.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/audits/audit_lower.md
SOURCE_HASH: 706eea3e52c1da1ab0cade25a12198831ba1b475
SUMMARY: NO_GAP_FOUND. Earlier logarithmic dimension bound and transfer.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Does not address dimension-independent constants. See audit_uniform.md.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/audit_ratio.md
SOURCE_HASH: 1fcb3d801096128996c37cdf44e23df8d8c7fe81
SUMMARY: NO_GAP_FOUND. Critical-ratio note and its viscosity argument.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Earlier sectors used as theorem inputs. The velocity cutoff bound in §5 is on D.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/audit_uniform.md
SOURCE_HASH: e6fbc662ce42ca46692cba20e3a81db1fbe49062
SUMMARY: NO_GAP_FOUND. Explicit dimension-independent low order interval up to equality and the supporting chain.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Finite-proposal laws, original classical transfer and KOC39 projection.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/audit_upper.md
SOURCE_HASH: 2a15177d2900aabb3f19c2c9146cb173fa8b90fa
SUMMARY: NO_GAP_FOUND. Upper positive sector including the diffusion, viscosity and anchored Liouville proof.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: U and the identified October components, no extra local geometric lemma required.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/author_review.md
SOURCE_HASH: 0292b22f4c0d770a5754b72155fa06aae4b7e7af
SUMMARY: NO_GAP_FOUND. Author reconstruction, source map and scope for both papers.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written reviews, no external peer review or machine certification.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/review_main.md
SOURCE_HASH: 71043f3c0e812b803008c2d21b31d0d409e829a4
SUMMARY: NO_GAP_FOUND. Main theorem, large gap, varying parameters and order formulas.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses [L], [U], [C] as identified mathematical inputs.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/review_threshold_2.md
SOURCE_HASH: 9c868e9ef1cf0a9423cf8679f2ad0f4fd5770245
SUMMARY: NO_GAP_FOUND. Main paper including feedback and topology.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Verifies use of the three sectors at statement level and the ordinary interior classical interpretation.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/supp_analytic.md
SOURCE_HASH: 5b373574ee3ce6fffa05202797bf9d26c2739b93
SUMMARY: NO_GAP_FOUND. Analytic and computational parts of finite_tests.tex.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Checks the use of T, L and local Liouville in U.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/audits/supp_logic.md
SOURCE_HASH: 61eeddc427adb18c097dc7d3d31ef584d5d509b7
SUMMARY: NO_GAP_FOUND. Finite certificates, soundness, rational covering and exhaustion.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Assumes identified analytic inputs. No claim that a numerical search was completed.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-thresholds/notes/beyond.md
SOURCE_HASH: 1e4c9487d1bd7d9c34cbca42082c1e7d5b94bb15
SUMMARY: CONDITIONAL. Selective activation to avoid a decoder list at orders above three quarters.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Initialization after large jumps unresolved. No role in any positive or negative theorem above.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/notes/interpolation.md
SOURCE_HASH: aa550a8f5c8c3dba968fd9e7802b28526aa6c011
SUMMARY: Three annuli forbid direct pointwise interpolation of the least source at a sender.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: The other senders are uncontrolled. No inference of disconnectedness.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/notes/nearone_new.md
SOURCE_HASH: 90f7b7ecb58103aae9a898bfe5c0b9bb305315bc
SUMMARY: CHECKED. Direct anchored contraction and near-one band at each fixed d,R.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses the October local diffusion and viscosity arguments and weighted blowup. See audit_upper.md.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/notes/nearzero_new.md
SOURCE_HASH: 20edc478e18dcf0d86d8bafa6b92a6da011d0328
SUMMARY: Earlier explicit lower band, logarithmic dimension cost, for general finite variation laws in the occupation argument.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Superseded for the target by uniform_zero.md. See audit_lower.md.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/notes/threshold_property.md
SOURCE_HASH: 1999ffbdf0e587532e3ec50ceb4493aa5271cc6d
SUMMARY: CHECKED. Alternate critical ratio formula via polynomial residuals and approximation of a viscosity solution.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: §6 uses positive sectors and failure examples. In §5 the cutoff norm is on D. See audit_ratio.md.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/notes/uniform_zero.md
SOURCE_HASH: e4df0045c02b4c87aa8b1fbf388376201ff881ff
SUMMARY: CHECKED. Dimension-free positive sector up to and including s = 1/(8192R) by normalized Gaussian estimates.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses KOC39 projection and BFO39 law and transfer for finite proposals. No sharpness claim.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-thresholds/supplement_packet.md
SOURCE_HASH: 991d3b883ffe9e6771d2c778758b38d85ba75d19
SUMMARY: Versions and scope for the finite certification theorem.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Read with the principal packet.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
