# All ratios near order two · 13 December 2026

Read the [20-page paper and chart](proof/ranges.pdf).
The [endpoint theorem](proof/endpoint.tex) applies to every finite ratio
on a single dimension-dependent interval. For numerical bounds use
[the moving covariance](proof/gramian.md) with [the addendum](proof/clean.tex).
The [two-point test](../2026-12-13-characterization/proof/overlap.tex)
and [position projection](../2026-12-13-explicit/proof/directional.tex)
are essential inputs.

The [checkpoint](../../checkpoint.md) gives the verbatim target and
the remaining questions. The [review record](audits/author_review.md)
links the reviews, superseded versions and correction. The
[preservation map](provenance/preservation.json) identifies the original
versions of the updated navigation files and layout tool.

FILE: research/2026-12-13-endpoint/proof/clean.pdf
SOURCE_HASH: 4b039264d5233e154cc1f1962d96e784d4d8a62f
SUMMARY: Choosing l=1/2+(1-s)/s in the covariance argument and combining with pairing gives R<=max(5/6+2/(3s),3/4+1/(3d(1-s))), including equality. Gives the all-order crossing.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses corrected gramian.md (8)-(9), pairing.tex and exact polynomial inequalities. See clean_audit and clean_arithmetic.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/clean.tex
SOURCE_HASH: bbeb810afcb5e6a205396a8e1dd3957e99e4cb19
SUMMARY: Choosing l=1/2+(1-s)/s in the covariance argument and combining with pairing gives R<=max(5/6+2/(3s),3/4+1/(3d(1-s))), including equality. Gives the all-order crossing.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses corrected gramian.md (8)-(9), pairing.tex and exact polynomial inequalities. See clean_audit and clean_arithmetic.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/endpoint.pdf
SOURCE_HASH: 33eef086a9fd452234011c9c2e068196e5f36633
SUMMARY: For D=2d+1, all finite ellipticity ratios work whenever 0<2-2s<=10^-22/(D^2 log^3 D). Uses a positive matrix measure, conditional determinant energy, adaptive tilings and testing unions of grandchildren.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses the observation equivalence and directional projection. See poly_audit, poly_heat and poly_prob. Constants can depend on the tuple.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/endpoint.tex
SOURCE_HASH: 7653f4d78b71301fa61f129ef9e7995975aae11b
SUMMARY: For D=2d+1, all finite ellipticity ratios work whenever 0<2-2s<=10^-22/(D^2 log^3 D). Uses a positive matrix measure, conditional determinant energy, adaptive tilings and testing unions of grandchildren.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses the observation equivalence and directional projection. See poly_audit, poly_heat and poly_prob. Constants can depend on the tuple.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/gramian.md
SOURCE_HASH: e91fca66b978161241e1228f316e9fe748ff0010
SUMMARY: One moving covariance gives d(1-s)(57R-20)<=20 and the stricter test (14) with the corrected radial moments. The audited text is gramian.md.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses directional estimates and the common-rule criterion. See gram_whole and gram_stress. The first draft's (7) is superseded.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/gramian.pdf
SOURCE_HASH: c534ebed39cbe1cc6b25f67bae0bdb7287aeed57
SUMMARY: One moving covariance gives d(1-s)(57R-20)<=20 and the stricter test (14) with the corrected radial moments. The audited text is gramian.md.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses directional estimates and the common-rule criterion. See gram_whole and gram_stress. The first draft's (7) is superseded.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/gramian.tex
SOURCE_HASH: cde605dbe8209583ed5b82f41b6921d646aaa432
SUMMARY: One moving covariance gives d(1-s)(57R-20)<=20 and the stricter test (14) with the corrected radial moments. The audited text is gramian.md.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses directional estimates and the common-rule criterion. See gram_whole and gram_stress. The first draft's (7) is superseded.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/ranges.pdf
SOURCE_HASH: 30b27be34440c102fdc7ab9e742411ac1c623ec9
SUMMARY: Combined 20-page paper, parameter chart, quantifiers, all-order crossing and three proofs.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Compile endpoint, gramian and clean before ranges. No sharpness is asserted.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/proof/ranges.tex
SOURCE_HASH: f165187efe6bf4e650495d4fd51f6e34f75a53ed
SUMMARY: Combined 20-page paper, parameter chart, quantifiers, all-order crossing and three proofs.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Compile endpoint, gramian and clean before ranges. No sharpness is asserted.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/audit_packet.md
SOURCE_HASH: 05add5255139830c6de75e22f7c430047bd0371c
SUMMARY: Complete original problem and frozen versions for the three proofs.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Earlier packets in versions identify the exact prior candidate material.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/audits/author_review.md
SOURCE_HASH: 9d10d0b24c625cb93baab57a7ab7f282e9c41e78
SUMMARY: Author reconstruction, source checks, revision map, correction and detailed audit scope.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written AI review and exact arithmetic only. No external certification.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/clean_arithmetic.md
SOURCE_HASH: 6f4e872c8593ff11a23b703b56fd7e1246f9fd06
SUMMARY: Independent recalculation of the three transformed polynomial sign tests and the crossing. NO_GAP_FOUND.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Analytic estimates of the moving covariance and earlier pairing paper are inputs.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/clean_audit.md
SOURCE_HASH: 026f6f6bbde33afb698b073af15cb1ac981fb88b
SUMMARY: Independent review of the simpler two-branch formula, its inputs and crossing. NO_GAP_FOUND.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Includes source checks through the projection and recorded observation test.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/end_geom.md
SOURCE_HASH: 362cc7328c29eedd5959bca746b2e8eeb0df2ddc
SUMMARY: Reviews of the much narrower first endpoint proof, including the locator and artificial matrix estimate.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: For the first version only. See versions/endpoint_v1.tex and the separate new reviews.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/end_pde.md
SOURCE_HASH: 9996c81042f7e6f86d2af5700b07cbce7ba634fe
SUMMARY: Reviews of the much narrower first endpoint proof, including the locator and artificial matrix estimate.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: For the first version only. See versions/endpoint_v1.tex and the separate new reviews.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/end_whole.md
SOURCE_HASH: e9fd625b96a39cffaab888f2e82d0fb179afa315
SUMMARY: Reviews of the much narrower first endpoint proof, including the locator and artificial matrix estimate.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: For the first version only. See versions/endpoint_v1.tex and the separate new reviews.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/gram_stress.md
SOURCE_HASH: f4a3582cc636b4fa810231a0f4dc223456d6e24e
SUMMARY: Moving covariance reviews. GAP_FOUND for the old radial sum, NO_GAP_FOUND after revision including equality.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Old and new blob identifiers given. No transfer of the invalid numerical bound.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/gram_whole.md
SOURCE_HASH: f7e32b1ab6dd7a797b891c47d8d2c6aa1eb44d15
SUMMARY: Moving covariance reviews. GAP_FOUND for the old radial sum, NO_GAP_FOUND after revision including equality.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Old and new blob identifiers given. No transfer of the invalid numerical bound.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/poly_audit.md
SOURCE_HASH: 93d43da53f5136edb2793598b53f235103395656
SUMMARY: Whole-proof review of the polynomial endpoint bound and necessary prior results. NO_GAP_FOUND.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See endpoint.tex and the exact scope of this review.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/poly_heat.md
SOURCE_HASH: 3e94c2b4d96f933238f7fa4ec248768ee962f199
SUMMARY: Adversarial review of the grandchild estimate, volume comparison, short Gaussian evolution and Hessian bounds. NO_GAP_FOUND.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See endpoint.tex, in particular Sections 5–6. The separate formula in the addendum was not under review.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/audits/poly_prob.md
SOURCE_HASH: 35626b7b1b62f5f4f6b71cb37a45ae0294a3de44
SUMMARY: Adversarial review of matrix prediction, shift conditioning, typical paths and projection. NO_GAP_FOUND.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See endpoint.tex, particularly Sections 3, 4 and 7.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-endpoint/code/clean_independent.py
SOURCE_HASH: 4dccfdd8a2e128b6460918118725c67a082eb10c
SUMMARY: Direct rational polynomial expansion from the covariance calculation, all coefficients and intersection identities.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Run with --full for the recorded output. Independent of forward differences.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/code/clean_independent.txt
SOURCE_HASH: b28ae28aacf42893dcc10235306834187dfe0cf9
SUMMARY: Direct rational polynomial expansion from the covariance calculation, all coefficients and intersection identities.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Run with --full for the recorded output. Independent of forward differences.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/code/verify_clean.py
SOURCE_HASH: ae5a11707b1343b066a413da3bead0870f6b01ce
SUMMARY: Rational forward differences for all three transformed polynomials in the addendum.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Covers full closed subintervals with the specified zero at the first left endpoint.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/code/verify_clean.txt
SOURCE_HASH: ec203fba2aabf7d9f485a8bf7dc1bd00a9870015
SUMMARY: Rational forward differences for all three transformed polynomials in the addendum.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Covers full closed subintervals with the specified zero at the first left endpoint.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/code/verify_gramian.py
SOURCE_HASH: 227561450d07eeb50146c7ba55ba23a6f88f5a32
SUMMARY: Exact arithmetic checks of revised covariance constants, series bounds, a dimension refinement and root brackets.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Run Python 3 with assertions. Refined root labels compare two bounds from the covariance calculation alone.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/code/verify_gramian.txt
SOURCE_HASH: e1e5a242df0cfa7fc7f0f692d89c72661b32776e
SUMMARY: Exact arithmetic checks of revised covariance constants, series bounds, a dimension refinement and root brackets.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Run Python 3 with assertions. Refined root labels compare two bounds from the covariance calculation alone.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/notes/entropy_ideas.md
SOURCE_HASH: d09c2fe5cba661fb2aa752aca61bba69fc6ee6d5
SUMMARY: Working derivation of relative matrix energy with exponential tails and a Frobenius Hessian bound.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Intermediate analysis. Use the complete argument in endpoint.tex.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/notes/geom_improve.md
SOURCE_HASH: 9591b49056878bd23bc3ce92cb7474d8b5683524
SUMMARY: Parallel working derivation of the polynomial-size all-ratios interval via concentration on grandchildren.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses a variant of the parameter choices. The final endpoint proof is self-contained through the phase bound.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/notes/higher_codes.md
SOURCE_HASH: 584a4b6801f962acf988920700d5e005923e3ac1
SUMMARY: Working obstruction to spatial oscillatory codes along truncated controlled trajectories for 1<2s<2.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Supplementary only. Does not exclude general coding mechanisms or give a new counterexample.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-endpoint/notes/matrix_tracker.md
SOURCE_HASH: a71ae4ba8f9e0ae6b3f94eece101818def0c31af
SUMMARY: Preliminary matrix prediction lemma for supermartingales bounded below.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: The final paper includes its own proof and sharper conditional estimate.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
