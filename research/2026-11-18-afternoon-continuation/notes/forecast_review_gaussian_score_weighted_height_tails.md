# Independent review of GHT30 v2 — actual Gaussian score-weighted height tails

**18 November 2026. Reviewer: /root/forecast_energy.**
Source reviewed: **a2fe314a692fe2958f16d5e988589b23226fb020**, intended path `notes/scalar_actual_gaussian_score_weighted_height_tails.md`.

**Audit outcome: NO_GAP_FOUND in the stated moment estimates and moderate-height copy reduction.** This review includes the separate-height, same-seed, and uniform-in-p additions in Sections 6--7.

## Gaussian comparison and conditional Hölder

The enlarged-kernel ratio is exactly
\[
 G_{2\Gamma}/G_\Gamma
   =2^{-n/2}\exp(|\xi|^2/4).
\]
Maximizing \(t^ke^{-\varepsilon t^2/4}\) gives the constant recorded in GHT(2).

For the height/noise moment, the three factors
\[
 (Kg)^{1-\eta-\varepsilon},\qquad K^\eta,\qquad
 (\widetilde Kg)^\varepsilon
\]
have the correct kernel and weight powers and sum to a Hölder exponent of one. They yield GHT(3) for any finite input measure; no latent moment or density is required.

After multiplication by the actual geometric first variation, all output exponents are nonnegative precisely when
\(\eta+\varepsilon\le\omega_i\). Their sum is one, proving GHT(4). Applying the same argument separately to the two actual posteriors proves the joint formula (5), including the cross-color height/noise term.

## Actual pair tails and copy split

The proof correctly estimates a height event of one color together with the other color's score through the JOINT Hölder formula. It does not multiply unrelated unconditional estimates.

The common-height mass bound
\[
 g_*^\eta V_i^{\omega_i-\eta}V_j^{\omega_j}M_i^\eta
 \le g_*M_0^{1-p}M_1^p
\]
has the correct total exponent. These are absolute original-mass bounds, not relative overlap bounds.

Gaussian differentiation gives the stated posterior-score identity. Splitting its conditional mean into good and bad pair terms and using
\[
 |x+y|^2\le(1+\zeta)|x|^2+(1+\zeta^{-1})|y|^2
\]
gives the exact retained good term. Conditional Cauchy--Schwarz bounds the bad mean by the bad second moment. The source correctly keeps the good expectation UNNORMALIZED, so no independently truncated prior or changed optimizer is introduced.

For the compatible kinetic covariance, the leverage is
\(O(\theta^{-1}r^{-2/\sigma})\). Multiplication by the physical Gaussian-copy coefficient \(\theta r^{2/\sigma-1}\) leaves precisely \(O(1/r)\), as claimed.

## Separate weights and the actual auxiliary seed

All Hölder arguments apply separately to
\(g_i=g_{*,i}e^{-U_i}\). The product mass factor is bounded by
\[
 {\cal M}=\prod_i(g_{*,i}M_i)^{\omega_i}.
\]
The source does not suppress the scale or horizon dependence in \(g_{*,i}\).

Adjoining the SAME real auxiliary seed to the input variable is legitimate at each age. The comparison kernel doubles only the Gaussian covariance and preserves the actual seed distribution and input mass. No seed moment is used. The controlled copy is expressly the Gaussian covariance part; no seed transport or Poisson-current contribution is silently included.

## Uniform-in-p scaled cutoff

For the bad event \(\omega_iU_i>L\), the choice
\(\eta_i=\omega_i/4\) gives the factor \(e^{-L/4}\). A second score moment of color \(j\) uses
\(\varepsilon_j=\omega_j/4\), with constant \(C_n/\omega_j\). The admissibility condition remains satisfied when \(i=j\).

The cancellation
\[
 \omega_0\omega_1(1/\omega_0+1/\omega_1)=1
\]
is exact. Thus GHT(18)--(20) contain no missing inverse-p constant. This conclusion depends on the SCALED cutoff; it would be false to replace it by a uniform unscaled height bound without changing the estimate.

## Scope

GHT supplies a rigorous way to discard large scaled heights from the actual Gaussian-copy score, with every posterior and seed weight retained. It does not dominate the remaining moderate-height copy by an actual native current. In particular, the asymmetric calibration AOC30 has \(pU_1=O(a)\), so it lies inside a moderate scaled-height region and is not removed by this estimate.

The signed row contrast, actual common receiver field, and physical-time dynamics remain separate obligations. The repository's original target remains unresolved.
