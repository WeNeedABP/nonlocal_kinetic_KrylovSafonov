# Audit of the coarse covariance telescope's fractional smoothing criterion

Date: 2026-11-05. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/krylov_jump_coarse_fractional_smoothing_criterion.md`,
Git blob `6e00719a9c40c373e326cdeb74fe7d4c7ca93376`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: root reconstruction of the separate
worker's complete general criterion and its stated proper-class application.
The complete inherited PTC theorem and matching audit were also inspected.
HPS/SSP/AVS supply the separately audited existence of the singular example;
this review does not reconstruct that historical construction again.

VERDICT: **NO_GAP_FOUND in KCR1–KCR6 at the stated scope.** The physical-time
fractional smoothing sum remains an unproved premise for general native laws.

## One fixed Gaussian smoothing on each age band

For h=Tu, 1<=u<=2, the covariance matrices increase in the positive
semidefinite order because their defining integrand is positive
semidefinite. With c=theta_0/2, both residual fine covariances are positive
definite. Factoring the common smoothing `g_(c Sigma_T)` is therefore an
exact Gaussian convolution identity. It applies equally to a finite
positive measure and to its bounded signed or matrix-valued labels.
At positive T the smoothed finite measure is in every finite Lp space,
so the band proof makes sense even if the infinite sum diverges.

## Fourier transversality gain reconstructed

Set rho=T^(1/sigma), A=T rho xi_x and B=rho xi_v. Direct change of
variables in the covariance integral gives

    E_u = integral_0^u r^(2/sigma-1) |B-rA|^2 dr.

On 1<=u<=2 this quadratic form is uniformly comparable to
`r_*=sqrt(|A|^2+|B|^2)` squared. The amplitude difference retains its
small-frequency cancellation: its squared modulus is bounded by
`C min(r_*^4,1) exp(-c r_*^2)` after the common pre-smoothing is factored.
The coarse Gaussian contributes the independent factor
`exp(-R_0^2 |B-uA|^2/rho^2)`.

If |A|>=r_*/4, integration along u gives a bound
`C min(1,rho/|A|)`. For r_*<=rho the cancellation factor gives
`r_*^4<=rho`; for rho<r_*<=1 its product with rho/r_* is at most
`rho r_*^3`; and for r_*>=1 exponential decay bounds the product by
C rho. If |A|<r_*/4, the coarse frequency is bounded below by a positive
multiple of r_*, uniformly in u. Its Gaussian suppression and the same
cancellation factor give an even smaller bound. Thus the uniform squared
Fourier multiplier integral is O(rho), including every direction in any
fixed dimension.

Plancherel yields operator norm O(rho^(1/2)) into L2(u,z). The L1 norm
into L1(u,z) is at most two. Interpolation gives exactly
`rho^(1-1/p)`, with no lost power or input derivative.

## Changing labels and the potential

The pointwise bounded logarithmic derivative of B_h makes its commonly
smoothed numerator F_u absolutely continuous in Lp. Both F_u and its
u derivative are dominated by a fixed multiple of the same positive
smoothed density f_T. Writing F_u by its exact Volterra integral, applying
the preceding operator to each fixed input, restricting output to a<=u,
and using Minkowski preserves the full transversality gain. The argument
does not require differentiating B_h in phase or replacing a signed
amplitude difference by an absolute Hardy integral.

For the normalized covariance label, the polar-coordinate derivative
formula KCR6 is exact almost everywhere in radius. Its uniform bound is
pointwise in the source state and hence valid when the latent measure
is singular. The constant includes the factor 1/sigma from h to radius.

On the cone |Q|<=M P, the perspective function |Q|^2 P^(p-2) has gradient
bounded by C P^(p-1). This cone is convex. The mean-value bound followed
by spatial Hölder gives the stated potential difference estimate.
Integrating u over a finite interval and applying the Lp operator bound
gives a single-band debit

    C T^((1-1/p)/sigma) ||mu*g_(c Sigma_T)||_p^p.

Convexity supplies nonnegativity at each fixed h; disjoint dyadic
summation gives KCR5. The formula includes p=2, where the relevant
perspective is independent of P, and is valid componentwise for the
finite matrix labels with their Euclidean/Frobenius norm.

## Proper-class application through actual terminal concentration

PTC supplies the claimed actual conditional terminal velocity Frostman
bound with a positive exponent beta depending only on the fixed tuple.
It asserts neither a density nor beta>=1. Decreasing beta to be below
min(1,sigma) is legitimate.

Independence of the entire velocity path from a bounded-density X_0 gives
the measure domination `mu_t<=||a||_infinity dx nu_t(dv)` by conditioning
on that path. This is stronger than smoothness of either marginal.
Integrating out the spatial component of the smoothing Gaussian then
gives its velocity marginal exactly. The Frostman estimate and a dyadic
Gaussian annulus decomposition bound the smoothed density's supremum by
`C ||a||_infinity t^(-beta/sigma) rho^(beta-1)` in dimension one.
Its total mass is one, so KCR18 follows without phase absolute continuity.

The resulting power of rho in the summand is
`(p-1)(beta-1+1/p)`, positive for the stated choice of p close to one.
The physical-time exponent is `beta(p-1)/sigma<1`, so the bound remains
integrable down to zero. Thus the stated actual autonomous-velocity class,
including the inherited purely singular example with independent smooth
initial position, does satisfy the criterion.

## Countertest and exact unpaid premise

For the frozen Gaussian graph Law(Z,Z), adding the fine kinetic Gaussian
gives one covariance eigenvalue of order one and the transverse eigenvalue
of order rho^2. The determinant is therefore of order rho^2 and the Lp
power is of order rho^(-(p-1)). The proposed sum diverges with exponent
`-(p-1)^2/p`. This correctly excludes an inference from regular marginals
alone. It is a frozen-measure diagnostic, not an actual-law counterexample;
in particular its orthogonal linear projection is an atom.

No step proves the needed conditional phase geometry for general native
JSE/OEG laws. A time-erased occupation estimate has the wrong Jensen
direction for the required integral of per-time Lp powers. Source-current,
decoder-fidelity, tail, and changing coarse-shear interfaces remain
separate obligations. KCR provides a quantitative sufficient condition
that can hold for singular laws; it does not settle the original target.
