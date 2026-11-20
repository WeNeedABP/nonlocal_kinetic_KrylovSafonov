# Independent audit of the complete small-flux Gaussian approximation

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/duality_weighted_gaussian_small_flux_approximation.md`,
exact Git blob **d09617ec58fc9fa0ac515429574295336f209f24**.

Verdict: **NO_GAP_FOUND in the stated positive-flux and fixed-scale
density-power scope**. The complete candidate was read. The actual PMG
martingale representation and receiver gauge used here were read and
reconstructed earlier in this window; UFT's complete proof was independently
checked in the companion audit. No endpoint phase-Lq claim is inferred.

## Hard variance split and matrix measure

The quadratic martingale identity gives the total small-flux matrix
exactly as c_a integral_0^(R^2) theta^-a G_z(theta)dtheta. Dividing by
Z_R=c_a R^(2-sigma)/(1-a) gives WGA4 and the sharp lambda/Lambda
matrix bounds. The measure is a positive matrix measure, not an
entrywise probability. Evenness makes its first moment zero.

The actual PMG current is the conditional mean of its Gaussian-tilted
endpoint. Conditional Jensen, the bounded tilt and the uniform J bound
give a structural exponential-square moment for the bracket-weighted
measure when theta<=R^2. Integration against theta^-a is finite since
a<1. This verifies the premise needed for the Gaussian Taylor estimate.

## Weighted approximation

After Gaussian whitening, the first-order shift term integrates to zero.
The second-order remainder is bounded by delta times a polynomial in the
whitened observation times exp(|Y|^2/16), using the exponential moment
with sufficiently small structural delta. Its square against the original
Gaussian is dominated by a constant times delta^2 K_(2Sigma). Applying
the same expansion after one or two Gaussian derivatives gives exactly
kappa_B^j in WGA6. A pointwise bound by the original Gaussian without
the density weight would be false and is correctly not claimed.

Cauchy with the actual source posterior proves WGA8 before any Lq
contraction is used. The remaining scalar density is K_(2Sigma)*mu =
K_Sigma*n, so Holder and convolution contraction give WGA9. At q=1
this is just mass conservation. The Gaussian-mixture Hessian of n^(q-1)
is controlled by posterior first/second Hermite moments; Jensen reduces
their square to fourth moments. The same K_(2Sigma) domination proves
WGA10. Its pairing with WGA8 gives WGA11 with the stated factor q-1,
Z_R, delta and kappa_D. No moment of the original source measure is used.

## Moving mean covariance and kinetic scaling

Differentiating the actual source-side average gives
R partial_R A_R=2(1-a)(G_z(R^2)-A_R), without a source-coordinate
derivative. With R(h)=varkappa h^(1/sigma), the true scale source is O(n/h).
For L=D_h:D^2, the quotient equation is
(partial_h-L)B=2 D_h grad log n dot grad B+S/n. Product expansion
then gives all four terms of WGA15. Young leaves the log-density
coefficient (q-1)(3q-4), which is nonpositive throughout the claimed
1<q<=5/4 range. WGA16 retains both endpoint potentials and the O(n^q/h)
source; it does not pretend the coefficient tag is passive.

The covariance scaling gives delta comparable to varkappa^sigma and
Z_R kappa_D comparable to h^-1, as stated. Existence of the indicated
positive local shapes is consistent: for p=2/sigma one may take b0=-1,
a0=1/(p+2), c0>(p+1)^2/p and then take c_* sufficiently small compared
with the physical ellipticity. Both Sigma and dot Sigma are positive,
and the physical/transport/auxiliary local matrix is positive for the
usual unit age derivative. This does not pay any of the other terms.

The exact physical commutator in WGA21 has xx block minus the symmetric
xv covariance, xv block minus one half the vv covariance, and zero vv
block, consistent with convolution of v dot grad_x. The original mass,
positive physical tail, moving-scale source and all faces remain present.
The final scope limitation is therefore substantive and necessary:
WGA19's small coefficient does not eliminate the separate critical tail
or profile costs, and no uniform full-phase density estimate is proved.
