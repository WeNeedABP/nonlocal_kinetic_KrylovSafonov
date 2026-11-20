# Audit of the remaining-variance and global receiving bridges

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Verdict: **NO_GAP_FOUND in the declared auxiliary scopes**.

Complete exact candidates read and reconstructed:

- `notes/duality_remaining_variance_stein_minorization.md`,
  **0f958a0e0a09b582eb85596110c8fe1c10ed3aec** (RVM34).
- `notes/duality_posterior_mean_bridge_global_receiving_kernel.md`,
  **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587** (PMG34).

This review does not identify the two auxiliary bridges with each other.
They preserve the same original endpoints but have different interior
laws and different posterior functional inequalities.

## 1. RVM34: all fractions with a normalized current-state core

The compact PHI input was already checked directly from the primary
Lierl--Saloff-Coste paper in audit
**ba9cf1c1b3ff61d056318b6e0088eb79481215ff**. RVM's short-time refinement
uses that same theorem on cylinders whose radii are proportional to
the square root of the remaining logarithmic time. The initial
small-time mass bound, killed-kernel maximum bound, and scaled finite
Harnack chain yield a Lebesgue density floor of order h^(-d/2).
The normalized start stays in the prescribed compact core, so all
speed/conductivity constants are uniform.

For large logarithmic time, the exact OU second-moment bound places at
least half the smooth transition mass in a fixed compact ball. Applying
the fixed-time compact lower bound only on the final time segment avoids
an artificial exponential loss as s decreases to zero. This verifies
the claimed uniformity in the entire positive logarithmic-time range.

The dilation transforms the endpoint ball to
`|y-sqrt(s)z|<=R sqrt(1-s)`. For s>=1/2 its center shift is O(B h),
which is O(B sqrt(h)); for s<=1/2 it remains in a fixed compact set.
These are exactly the two ranges of the preceding bounds.

The conditional inequality passes through the original joint SDR weak
limit against full-past tests after using continuous receiver/core
cutoffs. The hard-ball inequality follows by the permitted enlargement
and shrinkage of fixed radii and measure domination. This passage does
not need the later recovered Markov upgrade UMR. Filtration completion,
the one parameter null set, and actual endpoint attachment use the same
verified arguments as SCM34.

The common receiving ball has radius proportional to sqrt(q), where
q is the ORIGINAL remaining clock amount. Structural theta/Q comparison
pays the two different transported variances. Its volume cancels the
conditional density factor q^(-d/2). The current-state core and the
current-velocity matching condition remain real hypotheses, as stated.

## 2. PMG34: global conditional endpoint comparison on a different bridge

The complete inherited GTC, OBC and BIE sources were read at exact blobs
**86fa7af3b306a4043b5df81885b1d35ffba045de**,
**c8eef48671aee1e599c0e1840f5c5c3b80b1c0b4**, and
**cdf8977e749d6fc6e3d6098fb72d64650c9360f6**. The BIE audit
**5dd5d54903ac7cf8978d643e77e2395899837947** was also read. They really
provide the endpoint-tilted Brownian law, the posterior-mean martingale,
and its uniformly positive symmetric Jacobian.

Conditioned on B_s=x, the endpoint law is literally a bounded tilt of
`N(x,(1-s)I)`. Its mean differs from x by at most a structural multiple
of sqrt(1-s). Comparing these two centers by the elementary quadratic
inequalities in PMG2 gives the stated lower Gaussian of variance nu/2
and upper Gaussian of variance 2nu, with structural multiplicative
constants. This proves the global current-centered lower ball at every
state and every positive remaining fraction. No parabolic estimate or
unproved generic adjoint kernel theorem is used in this alternative.

The mean map is a smooth global diffeomorphism before the endpoint, so
its full past and the Brownian full past generate the same information
after the row is retained. Thus the explicit conditional endpoint law
is genuinely the law given the actual progressive bridge past.
Original endpoint attachment preserves it exactly. Conditioning on the
endpoint itself would destroy that assertion; the candidate correctly
does not do so.

The marginal density change of variables is also correct. The Jacobian
determinant is between a^d and A^d and the inverse coordinate has the
displayed radial bounds. It gives comparison with TWO different
Gaussian variances. It does not give a bounded tilt of a single
Gaussian, a distinction required by the source-relative posterior
inequalities PSR34.

## 3. Receiver-core Schur transfer for the posterior-mean bridge

The endpoint tilt cancels after conditioning on the endpoint, leaving
the ordinary Brownian bridge
`B_s=s z1+sqrt(s(1-s))G`. Therefore the actual current can be compared
to the deterministic reference `sqrt(theta)F_s(s z1)` by the uniformly
Lipschitz mean map. The reference is bounded by A s times the endpoint
increment and the fluctuation has a Gaussian length tail with scale
theta s(1-s). An exact linear reverse regression is unnecessary.

The scalar identity

    beta^2 Qs(1-s)=s S0/(S0+q)(D_q-K)

has the correct original Q normalization. It assigns all of this actual
bridge fluctuation to the MIXED-current/future variance, with a structural
constant, while the strict-future-only observer noise keeps its small
factor b. The resulting two noise scales are consequently bK and
`(b+C)(D_q-K)`. For bounded true sender/receiver velocities the
deterministic spatial references remain within C rV of the original
spatial points. The conditional Gaussian classifier and the unchanged
endpoint dilution factor from RCG34 therefore apply with the same
clock powers and changed structural constants. No intermediate-velocity
tail or exterior receiving endpoint has been removed.

## 4. Retained limitations

The local inverse-power source/matrix action needs only the actual
uniform covariance, arithmetic martingale, and independent observer,
all available on PMG's chosen bridge. Rebuilding the full graph must
still use its own literal histories and source. PSR34's raw per-row
Gaussian-posterior inequality belongs to the stationary dilation and
cannot be imported merely from PMG's two-Gaussian marginal bounds.
Fixed ORIGINAL mark-band selection between the bridges preserves the
physical law; switching the bridge according to an observer age would
require additional accounting. Neither candidate resolves the final
same-source spatial communication comparison.
