# Independent audit of every-age product-source posterior spread

Date: 2026-11-14 UTC. Reviewer: /root/independent_route.
Verdict: **PASS at the stated actual-velocity scope.**

Audited file:

- notes/native_product_sources_have_posterior_spread_at_every_age.md,
  PSP v1, exact blob **f998306154b493f47ae87cacf99fb67493e367ec**.

The complete saved PSP file and its exact PLP input were read:

- notes/phase_likelihood_posterior_spread_and_exact_ira_observation.md,
  PLP v1, **e1fd82f6d88049969eaee1acc275396d9693b65e**.

The reviewer also reconstructed the relevant GOP/FGP cutoff estimates,
the exact NLA source transform, and the reference-age scale identities.
No mathematical correction is requested.

## 1. Literal source receiver

For the exact product source m_(s,i)(dx)eta(v)dv, the positive density
eta has a bounded logarithmic derivative. The native
eta=r_0 g/a_* has this property because both Student factors do.
Neither the source position nor its immutable color needs a density.

The ballistic likelihood along the initial receiver,
eta(U)L(x+aU,U), has logarithmic derivative bounded by
B+C A/rho for every 0<=a<=h. The derivative of the phase likelihood
is a D_x L+D_v L, and the displayed scale bounds give the claimed
C/rho cost.

Along every line, a segment of length rho remains in the whole
positive support and its density changes by a bounded factor.
Therefore the density at any point is bounded by C/rho times its
line integral. Tonelli gives the relative slab estimate PSP7.
No excluded-ball argument or regularity of the spatial source is
required. At age zero this already proves the claimed velocity
posterior estimate at the literal birth face.

## 2. Actual young continuation

PLP's small-law weighted cutoff estimate is applied with the initial
receiver U retained. Its denominator is bounded below by a structural
multiple of L(x+aU,U). On |V_t-U|<Rrho, a terminal velocity slab is
contained in the enlarged initial receiver slab. The complement
has the exact weighted cost C(a/h)R^(-sigma).

Integration against the source eta therefore gives
C[epsilon+R+(a/h)R^(-sigma)] relative to that same source cohort's
likelihood mass. The finite-channel killing factor is bounded above
and below uniformly on ages at most h because its rate is at most
C/h. Thus the estimate holds for the genuine no-large-event cohort.
There is no conditional-future-survival normalization without a
lower bound.

For the older portion of a young cohort, PLP12 is used only on its
final u_*h interval. The preceding killed-small distribution is a
positive starting measure, and its final hazard factor remains
bounded. The last-event formula PSP12 retains all genuine later
events. Every term has a relative bound with one common constant,
so the inequalities add under that positive decomposition.

The optimization
u_*=epsilon^[beta sigma(1+sigma)/(sigma+beta(1+sigma))]
balances the old conditional PTC term and the young initial-density
term exactly. Sources older than h are covered by the original PLP
history theorem. This proves uniformity over all source ages,
including zero, and then over their positive mixture.

## 3. Native transformation and the exact IRA likelihood

For an original product source with receiver r_0, the natural initial
receiver is precisely r_0 g/a_*. NLA's endpoint-g transformation
differs from the full natural continuation by a bounded positive
Feynman--Kac factor on the fixed physical horizon. This preserves
the relative posterior statement and the existing linear native
error bounds. No likelihood Hölder inequality is applied to alpha.

PLP19--21 retain IRA's own integrated reference kernel, terminal
weight, and independent Gaussian floor. They satisfy the phase
derivative bounds at h=tau. PSP therefore removes the old-source
restriction for the actual-V posterior of that exact product-source
population, without changing its observation or continuation.

For a single reference age b>=A_0 tau, the scales

    ell_b=tau min(b^(1/sigma),1),
    h_b=ell_b^(sigma/(sigma+1)),
    rho_b=ell_b^(1/(sigma+1))

satisfy h_b rho_b=ell_b. When b<=1,
rho_b/b^(1/sigma)=(tau/b)^(1/(sigma+1)) is bounded; when b>=1,
all relevant ratios are bounded because tau<=1. Thus the exact
PLP derivative calculation applies at these scales.

The source argument covers the case where the available source age
is shorter than h_b. Hiding the original latent reference age is
then a positive mixture of relative inequalities, which proves
PSP14 with the actual posterior weights of that age. The original
weighted IRA measure is finite, so its sigma-finite prior age
measure causes no disintegration problem. The same positive
mixture argument retains the Gaussian floor.

## 4. Scope and provenance

The conclusion is posterior spread of actual V. It does not imply
spread of X or of IRA's reference W at a literal birth whose spatial
source can be a point mass. It gives no Bellman-field trace or
terminal-reaction estimate. The note states these limits explicitly.

The reviewer developed FGP/GOP, discussed the general phase-likelihood
extension, and checked the age-wise scales during their derivation.
The additional initial-source argument was proposed by the PSP
author. The complete saved PSP and PLP proofs were then independently
reconstructed for this exact-hash audit. This shared provenance is
disclosed rather than treating the underlying method as unrelated.
