# Review of the constant-row cap countertest

**SC-CCO30-A1, 18 November 2026. Reviewer: /root/repository_identity.**

**Source:** CCO30 v1, `cddd4b77c48e5cdb92a8a57a8a91905744551fdf`,
`notes/forecast_constant_row_zero_baseline_cap_obstruction.md`.

**Outcome: NO_GAP_FOUND in its stated uniform-in-p scope.**
This is an auxiliary countertest for a proposed capped DFG extension, not for the original Hölder target. I independently derived the same periodic mechanism before reading the frozen source, and checked the source's finite Euclidean realization.

## 1. Sign and normalization of the periodic calculation

Fix epsilon in (0,1/4) and b in (0,epsilon/4). As p decreases to zero, the cap tends to

\[
 \min\{1,u/\epsilon,(1-u)/\epsilon\}.
\]

For u=epsilon+b cos(nv), only the lower cap junction is crossed. The average of cos on its negative half-period, divided by the full period, is -1/pi. Thus

\[
 E_p\to1-b/(\pi\epsilon),\qquad
 \partial_b E_p\to-1/(\pi\epsilon).
\]

At the stated DFG time s=0 and age r=1,
dot-Gamma=-2theta L_0L_0^T, so the actual Gaussian copy term is
-theta Delta_v. It makes an observed Fourier amplitude grow at rate
theta n^2. The original constant stable row damps it at rate
lambda c_{d,sigma} n^sigma. Therefore

\[
 b'=(\theta n^2-\lambda c_{d,\sigma}n^\sigma)b.
\]

Choosing n sufficiently large makes b'>0 because sigma<2. The full entropy current then has a strictly negative p->0 limit. The Gaussian attenuation in b is positive and fixed once theta,n and the initial amplitude have been fixed.

This rules out a bound E_p'>=-Cp E_p/r with theta and C independent of p. A retained nonnegative Fisher term would only strengthen the false lower bound.

## 2. Finite Gaussian-envelope priors

The two priors in CCO (5) are finite positive measures and sum exactly to the broad Gaussian rho_R. Their individual masses need not equal their limiting periodic averages at finite R; no theorem hypothesis requires that equality.

Conditional Gaussian integration gives the source's exact posterior formula and frequency k_R. As R increases, its damping factor tends to the fixed observed amplitude and k_R tends to the original frequency. Broad Gaussian averaging of bounded periodic functions tends to the normalized period average.

The original constant stable generator commutes with the fixed Gaussian observation. For a modulated broad envelope, the paired product identity separates its Fourier eigenvalue from two errors. Their L1 stable majorants are

\[
 \min(C|w|^2/R^2,4)
\]

and

\[
 \min(C_k|w|,1)\min(C|w|/R,2).
\]

The first integrates to O(R^{-sigma}). Splitting the second at |w|=1 and |w|=R gives O(R^{-sigma}) for sigma<1, O(log R/R) at sigma=1, and O(R^{-1}+R^{-sigma}) for sigma>1. These are integrable genuine full-mark bounds; no tail is omitted.

The broad-envelope derivatives in the Gaussian copy term vanish in L1, while the modulated term tends to the stated theta n^2 eigenvalue. The first variations of the cap are uniformly bounded for p in (0,1/2] at fixed epsilon. Hence the full first-variation pairings have the claimed limits.

One can first choose p sufficiently small in the periodic countertest, then choose one finite R large enough to preserve its strict sign. Since the proposed estimate is uniform over all finite priors, this already disproves it. No infinite-volume prior is used as an actual counterexample.

## 3. Scope

The statement explicitly keeps theta and C independent of p. It does not rule out every possible p-dependent covariance schedule; the small Gaussian attenuation cannot be ignored in such a different problem.

The common row is constant, so this obstruction does not require ellipticity contrast or source-state rate correlations. The separate CPC30 construction uses strict contrast and finite atomic priors, and gives an explicit adverse normalized coefficient with the same inverse-age leverage factor as DFG. These are complementary auxiliary tests.

Neither construction supplies an ancient sharp field or a counterexample to the repository's mathematical target.
