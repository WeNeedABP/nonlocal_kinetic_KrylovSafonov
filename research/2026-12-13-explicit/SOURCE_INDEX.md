# Explicit ranges for Hölder regularity • 13 December 2026

The [22-page paper](proof/explicit.pdf) starts with a chart and the consequences at fixed ratio. Read [Gaussian covariance](proof/covariance.tex), the [improvement by pairing](proof/pairing.tex) and [directional entropy](proof/directional.tex). The addendum replaces the scalar estimate in the covariance proof. Both arguments use the [recorded observation theorem](../2026-12-13-characterization/proof/overlap.tex).

The [checkpoint](../../checkpoint.md) preserves the marked target. The [review record](audits/author_review.md) links the corrected step, superseded versions, arithmetic checks and the specific reviews. The [preservation map](provenance/preservation.json) lists the archived navigation files and layout tool.

FILE: research/2026-12-13-explicit/proof/covariance.pdf
SOURCE_HASH: 131b9383aedecca2537db30a6948d13a90d73e2a
SUMMARY: Typeset version. Gaussian covariance optimization gives 2s(R-1) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Revised projection proof, exact scalar computation, [O] and openness [T].
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/covariance.tex
SOURCE_HASH: ad71c79f6a7d9f51d3033fca6318699820d52a4b
SUMMARY: Source. Gaussian covariance optimization gives 2s(R-1) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Revised projection proof, exact scalar computation, [O] and openness [T].
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/directional.pdf
SOURCE_HASH: a8aba1bd1055ce9c75cd629928e38299b4c45948
SUMMARY: Typeset version. Directional entropy gives 5d(2R-1)(1-s) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: [O] for the last implication. Strict absorption covers equality.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/directional.tex
SOURCE_HASH: 7cd2df06801c74e9c5bf5323f1379fde931e310d
SUMMARY: Source. Directional entropy gives 5d(2R-1)(1-s) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: [O] for the last implication. Strict absorption covers equality.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/explicit.pdf
SOURCE_HASH: 9296653e69819f4cb76b63cefe3205d254616d45
SUMMARY: Typeset version. Combined chart, examples, bounds on possible failure and all-order ratio.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Part I, addendum and Part II. These give sufficient conditions only.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/explicit.tex
SOURCE_HASH: 8920d292d35bbe0e1a52b469b1f7107b31b276f5
SUMMARY: Source. Combined chart, examples, bounds on possible failure and all-order ratio.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Part I, addendum and Part II. These give sufficient conditions only.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/large_order.md
SOURCE_HASH: 777ff384fc4d4368b3be7ab49a45531af9143571
SUMMARY: Earlier upper band 16dR(1-s) <= 1 by directional entropy.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses the recorded overlap criterion. The directional paper improves the constant.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/pairing.pdf
SOURCE_HASH: 13cadad0d9f765631a0cd42937c42f88d453d708
SUMMARY: Typeset version. Pairing opposite translations strengthens Part I to s(6R-5) <= 4.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: New exact scalar test and revised covariance proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/proof/pairing.tex
SOURCE_HASH: 68effa225ebdb986dab1d1876d67c7fbceef3fa4
SUMMARY: Source. Pairing opposite translations strengthens Part I to s(6R-5) <= 4.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: New exact scalar test and revised covariance proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/audit_packet.md
SOURCE_HASH: b54bdbde65c1482de6d2a91b772dc62433b0a0a8
SUMMARY: Original problem and initial frozen candidates, with exact source identifiers.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: The pairing addendum was frozen later and is tracked by the review record.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/audits/author_review.md
SOURCE_HASH: 604e24ee8a8493b59c2d80f8ab827b1b04f74731
SUMMARY: Review synthesis, correction history, precise scope, source identifiers and reproduction steps.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Reviews are written AI assessments. The parent proof of recorded overlap is used.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/covariance_full.md
SOURCE_HASH: 5de43566f4ced023d4a11a9c5fb20a02f10599a0
SUMMARY: Whole proof review. GAP_FOUND on first version, NO_GAP_FOUND on revision. Gaussian covariance optimization gives 2s(R-1) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Revised projection proof, exact scalar computation, [O] and openness [T].
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/covariance_scalar.md
SOURCE_HASH: 988868d4ebcf6aa1dbeeefea3c476f552406251f
SUMMARY: Arithmetic and full proof review. GAP_FOUND on first version, NO_GAP_FOUND on revision. Gaussian covariance optimization gives 2s(R-1) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Revised projection proof, exact scalar computation, [O] and openness [T].
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/covariance_stress.md
SOURCE_HASH: e1924cb76ce6bc53d38b80214adadb626d2e3a83
SUMMARY: Adversarial review. GAP_FOUND on first version, NO_GAP_FOUND on revision. Gaussian covariance optimization gives 2s(R-1) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Revised projection proof, exact scalar computation, [O] and openness [T].
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/directional_full.md
SOURCE_HASH: c2fa2f904e98c8051d23daa44c90663056892125
SUMMARY: Whole proof review. NO_GAP_FOUND. Directional entropy gives 5d(2R-1)(1-s) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: [O] for the last implication. Strict absorption covers equality.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/directional_stress.md
SOURCE_HASH: e70f2449f7335b0e0ad1298916ee2dc0a1227233
SUMMARY: Adversarial review. NO_GAP_FOUND. Directional entropy gives 5d(2R-1)(1-s) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: [O] for the last implication. Strict absorption covers equality.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/pairing_full.md
SOURCE_HASH: a4d5efec6b2b54b106f5285dddb5c596d746736e
SUMMARY: Whole proof review. NO_GAP_FOUND. Pairing opposite translations strengthens Part I to s(6R-5) <= 4.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: New exact scalar test and revised covariance proof.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/pairing_stress.md
SOURCE_HASH: 3074bb0e5bd163dc54971f31ce3c55acc6413a9b
SUMMARY: Adversarial review. NO_GAP_FOUND. Pairing opposite translations strengthens Part I to s(6R-5) <= 4.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: New exact scalar test and revised covariance proof.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/upper_review.md
SOURCE_HASH: 02101884754ddf4e14f79a7da2ee2990d0bac069
SUMMARY: Whole proof review. NO_GAP_FOUND. Earlier upper band 16dR(1-s) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Review specific to large_order.md.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/audits/upper_stress.md
SOURCE_HASH: e79f4490385e034c06a159db681ca4c319fb32af
SUMMARY: Adversarial review. NO_GAP_FOUND. Earlier upper band 16dR(1-s) <= 1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Review specific to large_order.md.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-explicit/code/independent_pairing.py
SOURCE_HASH: 72ca54d05d574ed48c9354053f631ff088f21e19
SUMMARY: Independent direct polynomial multiplication. Opposite translations, degree 84.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/independent_pairing_result.txt
SOURCE_HASH: 7082ec5f0379f38d916138fd73445602afac0903
SUMMARY: Output of direct polynomial multiplication. Opposite translations, degree 84.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/independent_result.txt
SOURCE_HASH: d199bf76b891fa4854d6976eea67de9b36227a4c
SUMMARY: Output of direct polynomial multiplication. Covariance lemma, degree 80.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/independent_scalar.py
SOURCE_HASH: e6b0a0c400d8403612db462f66a6b164f980a54b
SUMMARY: Independent direct polynomial multiplication. Covariance lemma, degree 80.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/pairing_result.txt
SOURCE_HASH: 5fc4310b6fc23c70175d1351d67d8d8f763f229a
SUMMARY: Output from Newton differences. Opposite translations, degree 84.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/scalar_result.txt
SOURCE_HASH: a88dfa73e0833cadf87e20fc18c7fc144e5ed5f6
SUMMARY: Output from Newton differences. Covariance lemma, degree 80.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/verify_pairing.py
SOURCE_HASH: fdc23f9e5a5b131543c158c281952738aa06b741
SUMMARY: Newton differences. Opposite translations, degree 84.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/code/verify_scalar.py
SOURCE_HASH: b3478e5676c26365263159f274f1f972017784e3
SUMMARY: Newton differences. Covariance lemma, degree 80.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rational arithmetic, transformed degree 100. Mathematical reduction in the corresponding proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/notes/scalar_opt.md
SOURCE_HASH: 462ea6c97d78f015f3d99de11ec5721095c9a24c
SUMMARY: Preliminary scalar bound using moments of the contact distribution.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Assumes moment and gain inequalities. Superseded, outside the main verdicts.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/notes/scalar_verify.py
SOURCE_HASH: 80c50467fe1baa455f599c16d7a218284f387f9c
SUMMARY: Exact rational interval computation supporting scalar_opt.md.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Preliminary scalar test only.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/notes/scalar_verify.txt
SOURCE_HASH: 7c14b306bbc8a1c90103aec2018d8365539357b4
SUMMARY: Output of scalar_verify.py on 2048 intervals.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Supplementary, unused by the final theorems.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-explicit/notes/strong_ratio.md
SOURCE_HASH: 1b578f0aab857ef605dbb0835de911337fdcd6b1
SUMMARY: Gaussian rotation and projection bounds for the positive part of a centered difference.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Conditional on moment bounds. Only the rotation lemma reproved in Part I is needed.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
