# Root reconstruction of the last directional and domination lemmas

Date: 2026-10-28. Reviewer: /root.
Sources: minty_bv_path_directional_defect.md (BVD),
minty_all_order_directional_semimartingale.md (ADS,
7b5d1cdd99d7b06af79f1b7cb3ee35c0ca76d17a), and
minty_bounded_slope_defect_monge_ampere.md
(2d259e04d1359d31632e7192bb20f8367f1967a0).
Verdict: NO_GAP_FOUND in their explicitly scoped auxiliary statements.
Root supplied the initial all-order derivation and independently
reconstructed the final written interfaces. The bounded-slope argument
was separately reconstructed from its mixed-determinant formulas.

BVD follows by smooth convex approximation: the directional Hessian
integral is positive, the gradient coefficient converges uniformly
against finite |dV|, and the limiting distribution is a positive measure.
The scalar directional derivative S therefore has finite variation.
Its jumps are exactly Ux(t,X) Delta V, so the residual measure is
continuous. Expected martingale cancellation requires the stated bounded
predictable coefficient and integrable total variation. For the actual
call potential, the independent-copy symmetrization gives exactly one
half the derivative of E|X-X'|, with the factor checked directly.

ADS avoids finite TV(V). For every smooth approximation, the gradient
along (t,X) has finite variation and is continuous, hence has zero
quadratic covariation with V. The stochastic product identity is exact.
Uniform C1 convergence makes S_epsilon converge uniformly in probability
on stopped compact regions. Ito isometry and Doob control the difference
of stochastic integrals by four times the squared uniform gradient error
times expected trace quadratic variation. A subsequence of the increasing
continuous remainders converges uniformly almost surely. Its limit is
therefore continuous and increasing, proving the asserted decomposition.
The stopping convention keeps t∧tau inside U and stops the integral;
it does not differentiate the original physical time after stopping.
Bounded jumps pay the velocity-exit overshoot and the finite second
moment for EVERY sigma<2. No finite-variation claim for S at sigma>=1,
or full untruncated infinite-second-moment claim, is introduced.

For the bounded-slope lemma, the surviving opposite-sign symmetrized
pair term is bounded by rho rho' |aa'| |a-a'|. With both magnitudes at
most M, |aa'|/|a-a'|<=M/2, so it is bounded by M/2 times the mixed
rank-one determinant. A larger mollifier with positive inner ball
has autocorrelation bounded below by a fixed multiple of the original
pair kernel on its support. Integrating the mixed determinant against
the product mollifiers gives exactly twice det of the mollified Hessian.
A supremum envelope of the test function pays localization and converges
uniformly; local Monge--Ampere masses stay bounded. Standard convex
Monge--Ampere weak convergence then gives D<=CM MA_U. Rank-one ordinary
Hessian makes the latter measure singular in its ordinary-density
decomposition. The representation explicitly excludes a nonzero purely
horizontal Hessian on rho=0. Actual bounded jumps do not imply bounded
slope, and singularity of D does not imply D=0.

These lemmas expose positive continuous/pathwise or singular/geometric
defects. None bounds the separate variation of Ut or Ux along a path,
proves level preservation, eliminates the immutable LSP spatial tag,
or resolves the unrestricted exact target.
