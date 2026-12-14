# Failure in every dimension · 13 December 2026

[Paper](proof/paper.pdf) · [Checkpoint](../../checkpoint.md) ·
[Review map](audits/author_review.md) · [Preservation](provenance/preservation.json)

The first two pages give the parameter ranges and their implications.
The main proof [A](proof/recovery.tex) is self-contained.
[F](proof/forecast.md) sharpens A and [U](proof/uniform.md) gives
quantitative bounds. In higher dimensions read [S](proof/startup2.md),
[W](proof/explicit2.md), [R](proof/restarts.md), [G](proof/growth.md)
in that order. [H](proof/entropy2.md) gives the positive interval
independently. Each part uses its own symbols and numbering.
The sharp boundary and connectedness remain open.

FILE: research/2026-12-13-order2/proof/entropy2.md
SOURCE_HASH: e22520e341eeae4d2e98e94aa870fe95f457b4d8
SUMMARY: CHECKED H. Positive result for all finite ratios when d(1-s) log(max(32,2d+1)) <= 1/4000.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: E, directional projection and O. Sharp high-order width open.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/explicit2.md
SOURCE_HASH: 7f9c3cd2ea79e80418011b92aad463e37a73badc
SUMMARY: CHECKED W. Weighted decoding and joint moments give a preliminary explicit sufficient dimension for failure.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: S, Q. Superseded by R.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/forecast.md
SOURCE_HASH: eefc2b438acb2238cf1b7faf155fd83cbdc564d7
SUMMARY: CHECKED F. Two aligned times, recovery-length control and a two-restart charge extend failure to all orders below 8/(5+sqrt(89)).
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Uses A. U for quantitative corollary. Endpoint open.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/growth.md
SOURCE_HASH: 6438a29175ff2f7b02674e24ee1ea77e1c9100e3
SUMMARY: CHECKED G. Log critical ratio bounded by C/s^2 in d at least two through 3/5.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: R and the scaling of Q. No absolute constant evaluated.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/one.tex
SOURCE_HASH: 84d233454ab7867a29c2374a1e93131495df89e8
SUMMARY: CHECKED. Earlier weak-lattice construction for d=1 through 1/200.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Superseded by A. Neither A nor F needs this source.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/paper.pdf
SOURCE_HASH: 9ff666b31cbdcf346423a8644f8f2c387f74cd40
SUMMARY: CHECKED. 41-page guide and proofs including low-dimensional failure, quantitative contrasts and positivity for every ratio near one.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Compiled from paper.tex. The individual reviewed sources are primary.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/paper.tex
SOURCE_HASH: d7fdaac3714770f6901ed828719b8ef4122d4102
SUMMARY: CHECKED. Combined exposition and guide, including the finite attained minimum in every dimension and bounds for the component containing 1/2.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: A, F, U, S, W, R, G, H, L and T. Sharp cuts open.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/recovery.pdf
SOURCE_HASH: 6abe04e2a4c6c18bb60aa9ad675f8f99c1c0dc8a
SUMMARY: CHECKED A. Standalone proof before the two-time extension.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Compiled from recovery.tex.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/recovery.tex
SOURCE_HASH: de3a5081e571c9b439b5cd4f9b3faa730e2f5f7c
SUMMARY: CHECKED A. Standalone failure proof through order 10/19 in every dimension, uniformly for large contrasts on compact subintervals.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Stopped occupation projection and whole-space transfer included.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/restarts.md
SOURCE_HASH: 2b765e1f45662e89b73cc4a68959327d923aedb9
SUMMARY: CHECKED R. Aligned restarts give failure below (5d-1)/(6d+2) in d at least two at large contrast. Includes unused clock fix.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: S, W, Q. Endpoint and optimal contrast open.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/startup2.md
SOURCE_HASH: d02700501ad960e2e60c42d6264a67a5de4bf81b
SUMMARY: CHECKED S. Long periods yield failure on compact subsets of (0,5/6) in sufficiently high dimension and contrast.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Q. See R for explicit dimensions.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/proof/uniform.md
SOURCE_HASH: 17a2a6ceb6d63d056551e7693a658cdaa1aa929c
SUMMARY: CHECKED U. Equally spaced attempts give log critical ratio at most C s^-4 log(2/s) through 10/19, any dimension.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: A. F extends the upper endpoint on compact ranges.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/audit_packet.md
SOURCE_HASH: b1fe7f29cfd89a50767daf877583eed785c498bc
SUMMARY: CHECKED. Exact problem and reviewed source pins for this window.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the final audit packet and author review for claim status.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/audits/author_review.md
SOURCE_HASH: 99bea4ebb6d25178311a23ece6fc405f34a30309
SUMMARY: CHECKED. Audit map, discovered gaps and fixes, self-checks and unresolved premises.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written AI reviews only. See individual reports.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/forecast_check.md
SOURCE_HASH: 797c7ea955f6b723bbf1fb328950db291c441ae9
SUMMARY: CHECKED review of two-time extension F and its A and U dependencies.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/growth_check.md
SOURCE_HASH: cee977092a0aef29b7fcfa495f787fa5cd292a41
SUMMARY: CHECKED review of the common base for G and all multiplier bounds.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/one_bands.md
SOURCE_HASH: 7c7c23e9cc10e8cf00d05d2f1e808dca778e9889
SUMMARY: CHECKED review of two-lattice precursor timing and overlapping deletions.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/one_risk.md
SOURCE_HASH: 32b278b226bbf26a73d06855e6894ffcb1b07cd6
SUMMARY: CHECKED review of preliminary one-dimensional joint risk and transfer.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/one_tracking.md
SOURCE_HASH: 17080b6d29058fa2a104c3eebe0050d6917f605a
SUMMARY: CHECKED review of front tracking fragment after mode specification.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/one_whole.md
SOURCE_HASH: cb9aa8b744dc452a746ca6a064e47a7f0853db07
SUMMARY: CHECKED review of whole preliminary one-dimensional proof.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/recovery_energy.md
SOURCE_HASH: da29ddfc98d1a7256040376687a3e1c9be8e7baa
SUMMARY: CHECKED review of schedules, clock conditioning and martingale estimates in A.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/recovery_stress.md
SOURCE_HASH: b08e69c759c5b67eab15f2086cc2956d1f75a21d
SUMMARY: CHECKED review of aligned anchors, long ages, corrections and prices in A.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/recovery_whole.md
SOURCE_HASH: c9de224e48240cc1a766503a92904b2b2cb37993
SUMMARY: CHECKED review of standalone dimension-one argument A and whole-space lift.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/restart_stress.md
SOURCE_HASH: a2aae1d8234776c42f73ad2eb059c9a99f5f639c
SUMMARY: CHECKED review of adversarial tests for R and its unused-trigger fix.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/restart_whole.md
SOURCE_HASH: 522209e6948e978c18019ea47355ad7a394b0ddd
SUMMARY: CHECKED review of whole proof of R after the long-point erasure repair.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/review_entropy.md
SOURCE_HASH: a02e9da4fe6b4dae2911a36df0408c977caf6de9
SUMMARY: CHECKED review of full high-order comparison H and transfer.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/review_explicit.md
SOURCE_HASH: a93c6481409a1c5dff803e249e97a27fd0e90c93
SUMMARY: CHECKED review of weighted score W and dependencies.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/review_startup.md
SOURCE_HASH: 39906316988ca6e0a7c350b93b66fe12b4bfb772
SUMMARY: CHECKED review of longer periods S including PDE transfer.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/audits/uniform_audit.md
SOURCE_HASH: 12e8ffaf706ec9d809d5ed7016c46d6f285f2249
SUMMARY: CHECKED review of the equally spaced windows, absolute constants and dependence of U.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Written review only. See the version and scope in the report.
READ_NEXT: See the proof and review named in the file.

FILE: research/2026-12-13-order2/code/parameters.py
SOURCE_HASH: d69a9f708ed527395bb8cd24d19dee5eac4288d4
SUMMARY: CHECKED. Exact rational parameter and finite overlap tests.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Supplement to A, U and G.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/code/parameters.txt
SOURCE_HASH: 69d62f37aa37942f69e9315fcb41d4b03b4802a9
SUMMARY: CHECKED. Output from 1147 exact parameter samples and 126125 profiles.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Reproduce with parameters.py.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/notes/lattices2.md
SOURCE_HASH: 978e4716e326317f25c9fcad073d526e902d7a36
SUMMARY: CONDITIONAL. Obstruction for a particular affine tracking geometry and cost model.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Self-reviewed only. No general regularity theorem follows.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/initial_packet.md
SOURCE_HASH: 1d7e3f2125be24a1679afc3693b8a008ac48a04e
SUMMARY: HISTORICAL. Earlier frozen problem and source pins at the initial stage.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the final audit packet and author review for claim status.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/one_packet.md
SOURCE_HASH: 1824aca3668cc26b2c5043bc5d0de540dea971a3
SUMMARY: HISTORICAL. Earlier frozen problem and source pins at the one stage.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the final audit packet and author review for claim status.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/one_start.tex
SOURCE_HASH: c49a82527829aaaaeaccf31480622ce871ff4434
SUMMARY: INCOMPLETE. First tracking fragment with mode rule absent.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the second fragment or the complete one.tex.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/one_start_v2.tex
SOURCE_HASH: f413ff1f7a1d8bd3ab85b7f9e70f04adc5cae904
SUMMARY: CHECKED IN SCOPE. Front fragment including predictable switch rule.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Rest of preliminary proof in one.tex.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/recovery_packet.md
SOURCE_HASH: c0739febec93f7a64e7e39f53278dc0860ed5d7b
SUMMARY: HISTORICAL. Earlier frozen problem and source pins at the recovery stage.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the final audit packet and author review for claim status.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/restart_packet.md
SOURCE_HASH: 1d03ded3275e9b48121eaa383f371a980085b067
SUMMARY: HISTORICAL. Earlier frozen problem and source pins at the restart stage.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the final audit packet and author review for claim status.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/restarts_v1.md
SOURCE_HASH: 6893481e67b82f64da089d8b5e6f60a5be580240
SUMMARY: SUPERSEDED. Unused long points may still cause a restart.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Repaired in R by charging endpoint deletions for all such points.
READ_NEXT: See the precise result, hypotheses and remaining obligations.

FILE: research/2026-12-13-order2/versions/weighted_packet.md
SOURCE_HASH: e13d40183536bc9f9255584506da5d1f4c62e11e
SUMMARY: HISTORICAL. Earlier frozen problem and source pins at the weighted stage.
DEPENDENCIES_AND_OPEN_OBLIGATIONS: Use the final audit packet and author review for claim status.
READ_NEXT: See the precise result, hypotheses and remaining obligations.
