# Independent audit of RSV38

Date: 24 November 2026 UTC. Auditor: `/root`.

CANDIDATE_VERSION: `../notes/occupation_resonant_shell_variance_telescope_obstruction.md`,
Git blob `6f0ee162f5a82684046ab1c6abddfc1b1d56fb71`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent reconstruction of the complete
Gaussian/radial calculation. The root suggested testing shell centering;
the collaborating author constructed this specific coefficient row and
computed its potential. No unavailable external paper is treated as newly
inspected; the argument audited here is self-contained.

SCOPE_CHECKED_AND_NOT_CHECKED: a fixed Gaussian prior, one bounded even
coefficient row, actual kinetic Gaussian covariance, density-power
coefficient potentials, normalized radial averaging and sourcewise shell
centering. No assertion about an actual evolving law, an occupation
theorem or the PDE target is included.

VERDICT: NO_GAP_FOUND in this auxiliary obstruction.

## Reconstruction

The radial change r=tau^(1/sigma)u removes every tau power and gives
the normalized density c_sigma u^(1-sigma) below one and
c_sigma u^(-1-sigma) above one. Its total mass is one. For the stated
kinetic covariance the derivative determinant is
tau^2(h-1)(h+3)/12 after extracting its positive factor, h=2/sigma>1;
thus the covariance is positive and increasing as claimed.

For the Gaussian prior, Z|Y has covariance C(I+C)^(-1) and mean
(I+C)^(-1)Y. Integrating sin(v_1/r) under that conditional Gaussian
gives R7. Under normalized P_C^gamma the observation covariance is
(I+C)/gamma, so the sine-square characteristic-function identity
gives exactly R8, including its two different exponential factors.
The cross sine term is odd and vanishes.

For r=tau^(1/sigma)u, fixed u>0, the first exponent tends to
theta/u^2 and the second tends to infinity. The density-power mass
converges to H_gamma(0). Uniform boundedness provides domination
against the fixed radial probability. Consequently the amplitude
drop has the strictly positive limit in R11, while every fine edge
H_gamma remains bounded. The logarithmic divergence and the dyadic
consequence follow immediately with a fixed row and ellipticity tuple.

For 1<=gamma<=2 the function Q^2/P^(2-gamma) is convex for P>0:
its Hessian determinant is 2a(1-a)Q^2 P^(-2a-2)>=0,
a=2-gamma in [0,1]. Thus the Gaussian-garbling monotonicity is
valid, including signed centered coefficient numerators.

The change t=1/u in the shell mean gives the integrable density
c_sigma t^(sigma-1) below one and c_sigma t^(sigma-3) above one.
Its elementary sine-transform decay proves the mean perturbation
goes to zero pointwise and then in L2(mu). Conditional Cauchy--Schwarz
and the uniform Gaussian density supremum give the uniform bound R19.
Oddness again removes the mean cross term. The shell-centered amplitude
drop therefore has exactly the same nonzero limiting value.

## Consequence

Normalizing the mark weight, or subtracting its sourcewise shell mean,
cannot by itself turn this coefficient potential into a bounded
amplitude/age telescope. A successful occupation proof must use a
different quantity or an actual forward-law term that pays the repeated
small-scale coefficient information. The example does not disprove
that possibility or the original regularity estimate.
