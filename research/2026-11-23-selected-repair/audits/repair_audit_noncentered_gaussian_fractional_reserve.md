# Independent audit of the noncentered Gaussian fractional reserve

Date: 23 November 2026 UTC. Auditor: `/root/established_results`.
Identifier: **AGN37**.
Source: GNR37, `potential_noncentered_gaussian_feature_fractional_reserve.md`,
exact blob `e3d54e30f6c4b02076da372394ddfee7c6e0b3b2`.
Verdict: **NO_GAP_FOUND in the stated dominated-Gaussian class**.

The auditor read GNR37 and its complete GGR37 and GBF37 dependencies,
and reconstructed the mean extension and the fixed-annulus estimate.

## Main checks

The weighted output Gaussian has covariance
`M=(V^(-1)+pG)^(-1)` and mean `p M l`. Differentiating the quadratic
log-ratio gives the score `l-Gy`; its mean is the stated v. Its second
moment therefore splits exactly into covariance and mean Fisher parts.
No upper bound for the mean part was silently imported from the
centered covariance estimate.

Completing the shifted output Gaussian gives linear exponent b=pv.
The source-weighted backprojection has the same quadratic matrix E as
the centered experiment. GBF's nonnegative oriented relaxed current
vanishes at the origin, so its derivative there is zero and forces
`b_E=((1-p)/(2-p))b`. This argument uses the actual same-prior Euler
cancellation and does not assume symmetry of the noncentered feature.
The direct linear Gaussian formula in GNR is consistent with it.

On the normalized ball, A<=pI gives a_h<=1/2. The series comparison
`cosh(r x)-1<=r^2(cosh x-1)` is valid for every real x and r in [0,1].
Its coefficient is exactly
`(1-p)[exp(-a_h)-r exp(-e_h)]`, which is uniformly positive because
r<=1/2 and e_h>=0. Hence the mean quadratic lower bound in N9 retains
arbitrarily large mean scores rather than hiding them in a constant.

For the covariance part, the convex exponential decomposition in N10
has the correct sign. The matrix D_0 in N11 is a genuine lower bound
for E-rA. From pGMG<=G<=I one gets D_0<=pI/4; therefore the truncation
in N12 does not lose this matrix on the chosen normalized annulus.
The stable spherical second moment gives precisely
`p^(sigma/2) kappa^(sigma-2) V_cov`. The same calculation applied to
`x_h=sqrt(p)/kappa (L^T v).s` gives the stated mean reserve. Both are
paid on the same annulus, and the remaining marks are nonnegative.

The full stable integral is legitimate: the relaxed current vanishes
quadratically at the origin for each finite parameter tuple, and its
upper bound by `I+(1-p)I_h<=2mu(1)` controls the far tail. The broad
Gaussian comparison uses a fixed positive Gaussian density on the
same normalized annulus and has the stated kappa^(-2) Fisher scale.

## Scope

The result is a finite-parameter theorem for one Gaussian prior and a
dominated Gaussian feature measure with arbitrary admissible mean and
covariance. The domination restriction, positivity of the Gaussian
backprojection integrals, and absence of an inverse of a singular G
are explicit. The proof does not extend the two-exponential identity
through arbitrary Gaussian mixtures, does not identify overlapping
Gaussian features with disjoint native cap fields, and does not pay
the selected rough row or the material source price. Those limitations
are necessary and correctly retained in GNR37.
