# A ratio above two at every order · 13 December 2026

[Read the paper and chart](proof/paper.pdf) or start with the
[linear test](proof/linear.tex). Its short route uses the split
in [Part I](proof/newlower.md) through (2) and the harmonic
and projection estimates of [Part II](proof/angular.tex) plus
their cited scalar preliminaries. The [entropy theorem](proof/entropy.tex)
is independent. For dependencies, checks, and preliminary versions
see the [review record](audits/author_review.md).

The [checkpoint](../../checkpoint.md) retains the target and open
obligations. The [preservation map](provenance/preservation.json)
identifies the previous versions of the current navigation and
layout tool. Git blob IDs below identify versions, not proof status.

FILE: research/2026-12-13-entropy/proof/angular.pdf
SOURCE_HASH: eabbe4aed72443d78e2b9251208b76048942a66b
SUMMARY: Part II. Absolute Gaussian quadratic variance, projection and a dimension-free range through 2+1/999.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Part I, rotation.py, split.py, covariance reduction and observation overlap.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/angular.tex
SOURCE_HASH: 6d688b91de4473423c3cf0d5f9c464cb9b2c4a36
SUMMARY: Part II. Absolute Gaussian quadratic variance, projection and a dimension-free range through 2+1/999.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Part I, rotation.py, split.py, covariance reduction and observation overlap.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/entropy.pdf
SOURCE_HASH: e74a0cd56c4701d11f551d8339375869faddbaf1
SUMMARY: Part IV. Every finite ratio works for (1-s)D log D at most 10^(-8), D=2d+1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Adaptive determinant and Gaussian entropy estimates, directional projection and common mass criterion.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/entropy.tex
SOURCE_HASH: fa03b0f9115f0c6a63604576085725bd1b5ca2c6
SUMMARY: Part IV. Every finite ratio works for (1-s)D log D at most 10^(-8), D=2d+1.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Adaptive determinant and Gaussian entropy estimates, directional projection and common mass criterion.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/linear.pdf
SOURCE_HASH: 83b22cd5f1765b985a51fc1f0e9bcb7915c9fee3
SUMMARY: Part III. The linear test s(2R-3) at most one and a universal floor 2+1/600.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Unequal factors, quadratic variance, pairing and two tilted moment bounds. See linear_full.md.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/linear.tex
SOURCE_HASH: 819313c3ddff8651f9e56a24ea11b173268f84e4
SUMMARY: Part III. The linear test s(2R-3) at most one and a universal floor 2+1/600.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Unequal factors, quadratic variance, pairing and two tilted moment bounds. See linear_full.md.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/newlower.md
SOURCE_HASH: 3d63269fce39d039c90091dcdf7895098827e1b3
SUMMARY: Part I. Audited unequal Gaussian split. Sufficient condition (s+1/5)(R-1) at most one in every dimension.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: [C] covariance contact, [P] low orders, newlower.py. Ratio replaces the older restriction.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/newlower.pdf
SOURCE_HASH: 7bebff31e941b3d6fe21a23bbd8da8dd7967b432
SUMMARY: Part I. Typeset unequal Gaussian split with explicit replacement of the restriction in [C].
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Reviewed original newlower.md, newlower.py and [P].
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/newlower.tex
SOURCE_HASH: 1f8bfb479fc342d2b1a33fc66c475ed7e094925c
SUMMARY: Part I. Typeset unequal Gaussian split with explicit replacement of the restriction in [C].
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Reviewed original newlower.md, newlower.py and [P].
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/paper.pdf
SOURCE_HASH: 7228c915d2747993c8c1fc6fc6d2a036ddeeb7ee
SUMMARY: 23-page collection with chart and all-order bound 2+max(1/600,x_d), where x_d exceeds 2/(15d).
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Parts I through IV and prior pairing, clean upper band and thresholds.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/proof/paper.tex
SOURCE_HASH: 7314abb8ecd917c2e0dbeb36b666084e4a799a6d
SUMMARY: 23-page collection with chart and all-order bound 2+max(1/600,x_d), where x_d exceeds 2/(15d).
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Parts I through IV and prior pairing, clean upper band and thresholds.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/audit_packet.md
SOURCE_HASH: b47231a90cc27e653d3a265100c17a6ccc27d939
SUMMARY: Final target packet with source pins and dependency map.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Audit input. See author_review.md for the ten reviews.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/audits/angle_cost.md
SOURCE_HASH: 18b864be88fd35d8d322e2cc9eab2d7f4c70b675
SUMMARY: Review found no gap within its scope. Gaussian projections and closed-cell arithmetic.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/angle_full.md
SOURCE_HASH: 1d648ceba214c3bdd59b036583e811a802326ee8
SUMMARY: Review found no gap within its scope. Part II through the PDE implication.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/angle_harmonic.md
SOURCE_HASH: 5184145938198530ae352490fe85a1f82fda66ae
SUMMARY: Review found no gap within its scope. Harmonic correction and Gaussian projection.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/author_review.md
SOURCE_HASH: ac9e31cb29ab5e7c6db83fe833daa0fd772bd933
SUMMARY: Scope, independent reviews, proof checks, combination with previous results and reproduction.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written mathematical checking with exact arithmetic, without formal verification.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/entropy_full.md
SOURCE_HASH: 277622ed5e4c39b0ebef2e96b8b5381f35732e79
SUMMARY: Review found no gap within its scope. Whole Part IV and its key cited implications.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/entropy_pde.md
SOURCE_HASH: ce659c298f7a34e12440d816a41bbb653efc41ce
SUMMARY: Review found no gap within its scope. Part IV and interface with the observation test.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/entropy_prob.md
SOURCE_HASH: d662a55a4ba822903051ab7d12ce7c862dfcbd8f
SUMMARY: Review found no gap within its scope. Part IV occupation, tracking, partition, scalar estimates and conclusion.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/linear_check.md
SOURCE_HASH: cb77bc9f8f3c3c4600133e0e819f5da93b2dc1ef
SUMMARY: Review found no gap within its scope. Part III moments and independent exact scalar check.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/linear_full.md
SOURCE_HASH: d579b1633003bc40a20d1f434c2aaad30e1b3a75
SUMMARY: Review found no gap within its scope. Part III and all-orders corollary, including PDE implication.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/unequal_full.md
SOURCE_HASH: 29123d53c5976fce275f46ecaf97421668656df9
SUMMARY: Review found no gap within its scope. Unequal Gaussian split, scalar argument and PDE chain.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/audits/unequal_scalar.md
SOURCE_HASH: 870c3375d53772ec56e27c04394e417fcabcdbfa
SUMMARY: Review found no gap within its scope. Part I scalar check, including a strengthened 2/11 version.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See the source pins and scope in this report. No optimality claim.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-entropy/code/linear.py
SOURCE_HASH: 47fcebc07a5314531a4aa187a04df14b919a9c03
SUMMARY: Exact check. Part III tilted moment Bernstein positivity and 7500 closed cells.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/linear.txt
SOURCE_HASH: e96c5fdcbfd7aa78f785afd680e30f9c2d8d2e3b
SUMMARY: Check output. Part III tilted moment Bernstein positivity and 7500 closed cells.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/linear_independent.py
SOURCE_HASH: 936ef8b8c8da59b8e2143c929a647c2b69c7032b
SUMMARY: Exact check. Independent rational checks of both power bounds and all four final scalar inequalities.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/linear_independent.txt
SOURCE_HASH: 64985215d59621aaf100dfe453378dff063bb340
SUMMARY: Check output. Independent rational checks of both power bounds and all four final scalar inequalities.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/newlower.py
SOURCE_HASH: 13a8ed430e44bd122447b6c9d726d2bec70b776c
SUMMARY: Exact check. Unequal split, polynomial sign and 1400 cells.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/newlower.txt
SOURCE_HASH: 3fec47da1317b1b11b40141d7885a4f1e3efcf5f
SUMMARY: Check output. Unequal split, polynomial sign and 1400 cells.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/rotation.py
SOURCE_HASH: bc16eece4eaa09d71dd1338fc08ea952a580a1e5
SUMMARY: Exact check. Eight harmonic weights and interpolation over the entire angle interval.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/rotation.txt
SOURCE_HASH: 6b75107561010c229e7e5eadef245490a511d6ed
SUMMARY: Check output. Eight harmonic weights and interpolation over the entire angle interval.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/rotation_independent.py
SOURCE_HASH: 690fe89e9be9579176f99179a5e5f3a14d0ab170
SUMMARY: Exact check. Rational Bernstein and finite-difference verification for the angular lemma.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/rotation_independent.txt
SOURCE_HASH: d18e09bbe610c373b610df2255bb04e5c311d6ad
SUMMARY: Check output. Rational Bernstein and finite-difference verification for the angular lemma.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/split.py
SOURCE_HASH: 6a6a6936e9d438197335653d3f0470396ccbe750
SUMMARY: Exact check. Projection gain for two mark ranges, Part II on 3000 cells.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/split.txt
SOURCE_HASH: 32b7b8a1c2b8469b8ae62186eae246b0439fe966
SUMMARY: Check output. Projection gain for two mark ranges, Part II on 3000 cells.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/split_independent.py
SOURCE_HASH: 0dd3ce474074ec35112cad2debff12e4d771917c
SUMMARY: Exact check. Independent rational verification of the two-mark split.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/split_independent.txt
SOURCE_HASH: e530897767a5042d8e45b6db98bac59d0acbd66d
SUMMARY: Check output. Independent rational verification of the two-mark split.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/unequal_independent.py
SOURCE_HASH: 27595687ccab888269cce0ff06c434d6f31a38ae
SUMMARY: Exact check. Independent rational verification of a stronger unequal factor bound.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/code/unequal_independent.txt
SOURCE_HASH: 5c8b84598c1444780d21d1019dbc0294dd33bee0
SUMMARY: Check output. Independent rational verification of a stronger unequal factor bound.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: See author_review.md, associated proof and script.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/afree.py
SOURCE_HASH: 64b9f801424dafdad621ab38f60b008fd8b95997
SUMMARY: Exploratory. Variable covariance split and cancellation scan.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/afree.txt
SOURCE_HASH: be7e7682ff1ddd3b764ae3b05c9d7e63316f50ef
SUMMARY: Exploratory output. Variable covariance split and cancellation scan.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/angular_lp.py
SOURCE_HASH: 654ccd5447e6e83395b7d3ba00d4f565fab52f37
SUMMARY: Exploratory. Floating-point linear programs for finding angular weights.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/angular_lp.txt
SOURCE_HASH: 706a512779eac2e223f688de635a30af450f5ea2
SUMMARY: Exploratory output. Floating-point linear programs for finding angular weights.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/entropy_tracking.md
SOURCE_HASH: f8b1b11df22465c388d7b4ec899d88e22e27f9b2
SUMMARY: Preliminary spectral tracking, regularization and geometry estimates.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: The local comparison is separate. Read entropy.tex for the final proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/local_entropy.md
SOURCE_HASH: 110c8b79d0a1be80551ce1778232013287cb07e1
SUMMARY: Preliminary comparison and tracking calculations before the assembled entropy theorem.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Different choices of parameters. Read entropy.tex for the actual proof.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/momeval.py
SOURCE_HASH: cb8cc57804d3186fa52dd350de79533a4783a813
SUMMARY: Exploratory. Search for two tilted moment parameters.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/momeval.txt
SOURCE_HASH: 9a1205f0addb48fca38e2446c2ede024ee613bd3
SUMMARY: Exploratory output. Search for two tilted moment parameters.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/power.py
SOURCE_HASH: 186534def7ec4082efb495f6d8f2f44b0e2e616b
SUMMARY: Exploratory. Search for scalar contact majorants.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/notes/power.txt
SOURCE_HASH: c9e5a3181088efafbf54c176116634ea59faede2
SUMMARY: Exploratory output. Search for scalar contact majorants.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/versions/angle_packet.md
SOURCE_HASH: 3898d5dbd0394ff14852074fbca565a139385c20
SUMMARY: Frozen target packet for the angular proof.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Paths relative to original packet location.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/versions/entropy_packet.md
SOURCE_HASH: 1c5108724154784b60b53c803791240261e1b0ce
SUMMARY: Frozen target packet for the entropy theorem.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Paths relative to original packet location.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/versions/newlower_stronger.py
SOURCE_HASH: b4d9fc3c1316643297e0a84f2850705ed9a8b2b6
SUMMARY: Exploratory. Intermediate projection estimate using a weaker quadratic constant.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/versions/newlower_stronger.txt
SOURCE_HASH: 68f51146868313302c01d378f921dd76467458ba
SUMMARY: Exploratory output. Intermediate projection estimate using a weaker quadratic constant.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Outside the proof. Use the checked scripts under code instead.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-entropy/versions/unequal_packet.md
SOURCE_HASH: 3af6ddc1c92c16749987fab417b0c39aa2cfd2ca
SUMMARY: Frozen target packet for the unequal split.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Paths relative to original packet location.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
