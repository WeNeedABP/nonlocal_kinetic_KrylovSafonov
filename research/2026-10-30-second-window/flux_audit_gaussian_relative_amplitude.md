# Independent reconstruction of the Gaussian relative-amplitude edge

Date: 2026-10-30. Auditor: `/root/fractional_flux`.
Audited note: `age_gaussian_relative_amplitude_edge_obstruction.md`,
Git blob `42ab57cd09a925123d5afdc2ef280b82f710e8f2`.
Verdict: **NO_GAP_FOUND in the stated observation-level scope**.

The two-point populations have equal unit mass, compact support, and
the exact cap `nu<=mu/delta`. Substituting the rare-component sample
`Y=1+sqrt(theta/(2b)) Z` into the two Gaussian densities gives the log
odds

    (1/theta-1)b-log(1-delta)+sqrt(2b/theta) Z.

The relative power is exactly `delta^(-(p-1)) E pi^(p-1)`. At theta one
the normalized log odds converge to a centered standard normal sign;
at every fixed larger theta their mean has strictly negative order b.
Bounded convergence, followed by dominated convergence in theta,
proves the failure of the amplitude-averaged comparison.

The sharper boundary-layer rate is also valid. With
`theta=1+z/sqrt(b)`, the integrand tends to `P(sqrt(2) Z>z)`.
For `theta-1>4/b`, its mean is at most a negative fixed multiple of
`b(theta-1)` for large b. Splitting at log odds
`-b(theta-1)/8` bounds the integrand by

    exp(-c b(theta-1)^2)+exp(-a b(theta-1)/8),

where `a=p-1>0`, up to harmless fixed constants. After changing
variables this has an integrable majorant independent of b; the
remaining interval is contained in a fixed bounded z interval. Thus
the asymptotic constant is

    integral_0^infinity P(sqrt(2) Z>z) dz=1/sqrt(pi),

and the displayed ratio is asymptotic to `sqrt(pi b)/2`.
The separate kappa diagnostic follows by the elementary Gaussian
exponential moment, yielding exactly the exponent `a p kappa/2`.

For a full positive phase covariance, the coordinate
`w=v-Sigma_vx Sigma_xx^(-1)x` makes the Gaussian noises independent.
Placing the two latent points on the corresponding graph makes their
w laws common, even after an arbitrary additional velocity-only
noise. That common factor cancels exactly from the relative power.
The kinetic specialization `Delta x=r`, `Delta v=-3/2` is consistent
with `Sigma_vx/Sigma_xx=-3/(2r)` and keeps both phase points bounded.

Finally the sufficient two-sided kernel comparison follows by
`n1<=A n2`, `m1>=m2/B`, with the denominator exponent negative.
Its constant is exactly `A^p B^(p-1)`. The note correctly requires a
full phase comparison for a full phase rectangle: velocity-only
polynomial tails leave the Gaussian position marginal unchanged.

These statements concern arbitrary observed populations. They do not
construct a recent cohort, contradict an actual-dynamics amplitude
estimate, or rule out a smaller-lag recursive edge argument that uses
the finite cap to terminate an iteration.
