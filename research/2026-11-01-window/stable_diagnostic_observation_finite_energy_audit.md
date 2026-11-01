# Independent audit of the observation-energy domain lemma

Date: 2026-11-01.
Reviewer: `/root/stable_diagnostic`, separate from the source author
`/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_observation_finite_energy.md`,
OFE1--OFE6 including the final pure-velocity tail.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent reconstruction; the
reviewer derived the joint-KL/Bernoulli argument in parallel, then
read and checked the final source and constants. No formal proof.

SCOPE_CHECKED_AND_NOT_CHECKED: Arbitrary latent priors and retained
labels, fixed product observation, quadratic and logarithmic shift
bounds, full quadratic rank-one energy, finite-q logarithmic energy,
and pure-velocity logarithmic tail. No zero-blur uniformity or actual
two-time heat-pair identification is established.

VERDICT: NO_GAP_FOUND.

The comparison joint laws have identical latent marginal and shifted
noise. Their KL is exactly D_K(w); its chain rule leaves a nonnegative
marginal term and the claimed integrated posterior divergence. A
Bernoulli randomization of the bounded weight is a common Markov
kernel, so data processing is legitimate. Bernoulli Pinsker gives
the coefficient M^2/2, and the complement log term gives the linear-M
logarithmic Bregman bound. Restoring the prior mass is linear.

The rational log-Hessian has tangential eigenvalue
`-(d+3)/(R^2+|v|^2)` and radial eigenvalue
`-(d+3)(R^2-|v|^2)/(R^2+|v|^2)^2`; their absolute values are at most
`(d+3)/R^2`. Mean score vanishes by integrable differentiation.
Thus OFE3's shift KL and all covariance/variance normalizations are
correct. Integrating `min(1,a q)` gives
`a^alpha/[alpha(1-alpha)]`, verifying OFE4.

OFE5's linear-q estimate is only integrated to finite Q. OFE6 uses
the logarithmic rational shift bound and the two elementary tail
integrals `Q^-alpha/alpha` and `Q^-alpha/alpha^2`; its last factor
one half is correct. The stated exclusion of oblique directions is
necessary because their Gaussian spatial noise adds quadratic shift
cost. REG's separate augmentation argument can pay such a tail, but
that is an additional lemma, not part of OFE6.

The finite-energy application to an actual dominated old/recent pair
uses a Radon--Nikodym weight before observation. It does not condition
physical dynamics into Gaussianity, so it survives arbitrary adapted
rows. This distinction is maintained in the source.
