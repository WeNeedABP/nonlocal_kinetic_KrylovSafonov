# Independent reconstruction of the canonical full signed obstruction

Date: 2026-10-27. Reviewer: `/root/near_local_audit`.
Candidate: `canonical_full_signed_passive_obstruction_20261027a.md`,
frozen blob `884d05f88d803e0b1f4aa11fcafd56e32dd4bf01`.
Verdict: **NO_GAP_FOUND** in CFS1--CFS6, in its FROZEN finite-prior scope.

The complete CFS proof and the following inputs were read:

- FNP `f73a9b9b7b5b3b6ed8beb73e7816122260453f3e`, independently
  reconstructed in `finite_prior_clock_profile_independent_audit_20261027a.md`;
- CTM `60db8d55d1130f89e1b971bfd696d85e0158b2f1`;
- MPF `4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75`;
- FHP `653720384456ed3692ba3bc63b8c25e5154eb595`;
- FSH `6c42c4cf3b67eec25bb20a486af03052bc43fa5e`.

The remote MPF/FHP blobs were fetched to verify their precise versions.
The local copies read differ only by one additional trailing newline.
The author and viscosity worker jointly originated FNP and the proposed
extension; this review reconstructs their written argument and does not
claim independent discovery.

## The latent constants and every current size

The MPF expansion is exact because the pre-posterior contains the visible
term delta b but not the hidden sign H. The linear coefficient is the
difference of two expectations of tanh under Gaussian variances v_-<v_+.
Its derivative in the variance is strictly negative: pair the odd,
negative-on-the-positive-axis second derivative of tanh against the two
unequal shifted Gaussian densities. Thus A is positive for every allowed
positive covariance/current/amplitude.

Apply the audited FNP finite-prior bound to colors with both signs of
epsilon, leaving the maps unchanged, and subtract. This gives absolute
integrability of A on the complete q/h quadrant. Setting epsilon to zero
gives the same conclusion for D. Coincident latent states are permitted
by FNP, and cross-location pairs have fixed positive separation. Hence
the full a_* is strictly positive and finite, and d_* is finite.
In fact averaging H at epsilon zero makes the jump law independent of b,
so D is nonpositive by the additive first-variation identity; CFS only
needs the weaker stated finite signed conclusion.

The additive budget B_* is finite by the independently reconstructed
binary clock bound, with the color scaling for labels -1 and 1 retained.

## Canonical local limits and scale-gap domination

On the nth annulus, integration of the slope leaves an error bounded by
the total radial length below ell_n. Dividing by lambda_n makes that
error tend to zero. The upper endpoint tends to infinity in normalized
units. Consequently the nonlinear map converges to the prescribed linear
map for EVERY finite normalized Gaussian argument and current k>0.
Global Lipschitz control permits dominated convergence of the Gaussian
expectation. At the final H scale, its normalized arguments instead lie
below the last annulus, where the map is exactly the identity.

For fixed N, all pair distances have the scale of their first differing
digit, with uniform two-sided comparison as r tends to zero. FNP therefore
bounds the absolute full-q integral outside the hierarchy windows by
`C_N R^(-gamma beta)`. The constant can depend on N but not r. On each
fixed normalized u interval, FHP's centered Gaussian bound is integrable
over every k>0, uniformly in r. These are separate, sufficient dominations
for the two limit passages.

Inside a window, the earlier prefix is isolated, the visible sign is
resolved, and later signs collapse. Because the nth limiting jump map
depends only on that prefix, b_n and H, the stopped martingale can be
replaced by its CONDITIONAL MEAN L_n in this expectation. No pointwise
vanishing of later increments is assumed. Inactive prefixes have constant
pre-posterior and zero current. The last H level contributes exactly
`-epsilon^2 B_*`.

Thus taking r to zero with N,R fixed, and then R to infinity with N
fixed, proves CFS5.2 as a limit of absolutely convergent integrals.
The positive sum has size `N delta_N`, and the error sum has size
`N delta_N^2`; the stated square-root divergence follows. Selecting a
separate sufficiently small r_N for each finite N is legitimate.

## Kernel and conclusion scope

The pushforward density formula and the positive-tail integral identify
the SAME odd increasing map as the canonical transport, not merely a
possible Brownian-mixture representation. Its fixed slope bounds give
the stated full stable comparability; even density versions can be
chosen at breakpoints, and the extension off the finite prior support
is measurable. All actual prior locations are distinct.

The conclusion excludes a structural upper bound on this complete
SIGNED frozen current, even for q-independent canonical maps. It
does not construct an actual kinetic trajectory or a small-source
classical solution, and does not contradict the target Holder estimate.
The absence of physical evolution is material: these exceptional spatial
coefficient values may have zero occupation for an actual law.
