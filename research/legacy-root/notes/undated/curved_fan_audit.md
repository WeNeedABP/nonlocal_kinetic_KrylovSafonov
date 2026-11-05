# Audit of the curved Cantor fan and independent-reset calculation

CANDIDATE_VERSION: `curved_fan_probe.md`, Git blob `918c09019350603c1a58e626fc5d6ce1e9e4a924`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Written review by the root worker, who did not author CF1 or CF2. The reviewer had project context, read the entire frozen note, reconstructed the calculations, and directly opened Tao's primary-source PDF. This is additional LLM mathematical scrutiny, not a formal certificate or a blinded expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: CF1's exact geometric path law, slab bound, null receiving set and dimension extension; CF2's independent-reset modulus. No elliptic jump-process construction, projected occupation theorem for the target class, or Holder estimate is asserted or checked here.

VERDICT: **NO_GAP_FOUND** in that scope.

ISSUES: No material issue found. The full initial velocity density does not make the acceleration independent of that velocity; the example deliberately uses their correlated Cantor-digit representation. CF2 assumes the reset time is independent of both complete segment laws, which is substantially stronger than an actual adapted jump insertion followed by a state-dependent evolution.

## Most fragile step reconstructed

The independent base-four digits of U and W give digits a_j+2b_j uniformly distributed on {0,1,2,3}, with no carrying. Thus U+2W is exactly uniform on [0,1]. Nevertheless the compact product C squared is purely unrectifiable with finite one-dimensional measure, so C+aC has zero Lebesgue measure for almost every slope a. The affine map t to 2+epsilon t carries null slope sets to null time sets when epsilon>0. The time-zero section is also null. Fubini therefore shows that the compact image E has spacetime measure zero while every constructed path lies in it. This does not contradict the uniform velocity distribution at the initial time.

At Cantor level k, an interval of length at most 4^(-k) meets at most two cylinders, each of mass 2^(-k); choosing k as in the proof gives the stated one-half-power interval bound. Conditioning on W preserves it for every velocity V_t. The acceleration is bounded by 2 epsilon/3 and is nonzero continuous finite variation, so the example is outside the zero-drift positive-jump class. Products with independent constant transverse velocities preserve the null spacetime support in every higher spatial dimension.

For CF2, conditional on the Cantor pairs, the terminal position is a quadratic in the independent uniform reset time, with positive leading coefficient q=epsilon(W_1+W_2) almost surely. The full-line pushforward density is (sqrt(q) sqrt(y-c))^(-1) above its minimum; its integral on a measurable set of length m is at most 2 sqrt(m/q). Dividing by t and splitting on W_1+W_2<delta gives 16 delta+2 sqrt(m/(epsilon delta))/t. The choice delta=(m/(epsilon t squared))^(1/3), with the trivial probability bound for larger m, proves the claimed exponent. Independence of the two W variables is used in the small-sum probability estimate.

## Source and hypothesis checks

The reviewer directly inspected [Tao, arXiv:0706.2646v2](https://arxiv.org/pdf/0706.2646), Theorem 1.6 and Example 1.8, in the primary PDF. The theorem gives zero Favard length for finite-length purely unrectifiable sets; the example verifies those hypotheses for the product with base-four digits {0,3}. Scaling by one third gives the product in CF1. On every bounded slope interval, conversion between slope and direction preserves null sets. No quantitative Kakeya theorem is used in this audit.

The exact remaining mathematical obligation is unchanged: obtain quantitative spreading after a fresh elliptic jump while retaining the subsequent arbitrary measurable state-dependent dynamics. Neither CF1 nor CF2 settles that obligation.

## Addendum: the symmetric one-jump martingale CF3

The root reviewer separately read CF3 at whole-file blob `22f87ae1c43aeadc139ae6f9207bad9711befc03` and found **NO_GAP_FOUND** in this additional toy statement. CF1–CF2 were unchanged. In the stated filtration the single future sign has conditional mean zero, so the bounded velocity is indeed a martingale. Its jump law is symmetric conditional on the initial Cantor variables. After t0 the two slopes have derivatives plus or minus epsilon*t0/t squared, which never vanish; the same projection/Fubini argument gives a null spacetime set carrying all occupation on [t0,T]. The t0 section can have positive length without contributing spacetime volume. Conditioning on the sign and W retains the Cantor interval bound for velocity. The compensator has a deterministic time atom and a two-point mark distribution, so neither the absolute-continuity-in-time nor the stable lower-ellipticity requirements hold. Independently randomizing that one time restores the stated affine conditional spreading on the event of a jump before observation. This remains a diagnostic against using martingale symmetry alone, not an admissible-kernel counterexample.
