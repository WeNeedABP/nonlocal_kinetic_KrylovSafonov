# Actual thinning is linear in the posterior and removes entropy at the h scale

Date: 2026-11-02. Author: /root/direct_contact.
Status: exact diagnostic for a possible refinement of ARE. It explains
why thinning to suppress the scalar logarithm does not preserve the
needed posterior entropy divergence.

## TES1. Exact posterior linearity on one actual phase law

Fix a genuine constant source subrow j_0 in a finite annulus, with
rate lambda_0. Thin its actual accepted births further by independent
uniform coins, retaining each with probability theta in (0,1]. This
leaves the entire underlying phase path unchanged. All coins are
revealed only at their actual jumps. Let T_h^theta be the unit-jump
exponential-age label of the thinned source and a_h^theta its ordinary
phase conditional mean.

Conditional on the FULL phase path, the expected thinned age label is
theta times the expected original one. Conditioning again on the
current phase therefore proves exactly

                 a_h^theta=theta a_h^1.                      (TES1)

The coherent temporal right germs and entrance kernels obey the same
identity on their common source phase support:

 g_h^theta=theta g_h^1,
 kappa_src^theta=theta kappa_src^1,
 m_0^theta=theta m_0^1.                                      (TES2)

For the kernels, use the countable coherent Laplace transforms and
uniqueness as in EAM. The source measure itself is
beta_theta=theta beta_1 and has the same null sets for fixed theta>0.
The source rate is lambda_theta=theta lambda_0.

In particular the normalized posterior a_h^theta/lambda_theta and
normalized receiving germ g_h^theta/lambda_theta are independent of
theta. This is a statement about the actual coupled laws, not merely
the algebraic cancellation of theta in ARE's scalar maximum.

## TES2. Dividing the entropy instead of normalizing the tag

One might keep the unit jump 1/h, take theta of order h so that the
all-annular scalar envelope has no logarithm, and divide the whole
entropy/current by theta. The relevant posterior entropy would then be

 H_(theta,h)/theta=E psi(theta a_h^1)/theta,
                    psi(r)=(1+r)log(1+r)-r.                   (TES3)

It is uniformly bounded when theta/h is bounded. Indeed psi''<=1 and
psi(0)=psi'(0)=0 give psi(r)<=r^2/2. Conditional Jensen and the exact
constant-rate shot-noise second moment yield

 E(a_h^1(t))^2<=E(T_h^1(t))^2
   =lambda_0(1-exp(-2t/h))/(2h)
                         +lambda_0^2(1-exp(-t/h))^2.

Consequently

 H_(theta,h)(t)/theta
                  <=theta lambda_0/(4h)+theta lambda_0^2/2.  (TES4)

The same bound integrates over any fixed strip. No independence of
source births from the physical phase was used in the Jensen step.
Only the actual source's constant-rate Poisson moment enters.

Thus theta<=C h removes the entropy divergence itself for this proposed
normalization. Qualitative whole-graph escape cannot be invoked to claim
that TES3 still diverges along that diagonal.

## TES3. The matching current estimate and the unresolved diagonal

The true all-annular probability is p_theta=theta p_0. ARE bounds the
source scalar by

 (theta j_0/h)log(1+theta p_0/h).

After division by theta it is O(1/h) when theta/h stays bounded. TES4
shows why this apparently favorable current bound has no divergent
posterior entropy to contradict.

For each FIXED theta>0, psi(theta r)/theta remains superlinear in r,
so the usual fixed-parameter entropy lower-semicontinuity argument may
still detect whole-graph escape. It is not uniform as theta decreases:
the effective concentration threshold moves to order 1/theta. Choosing
theta_h/h to increase allows the scalar logarithm to return and requires
a quantitative lower concentration estimate for the posterior to obtain
any useful entropy/current separation. No such estimate is supplied here.

Normalizing the tag by its mean rate instead gives the exact invariance
in TES1--2 and ARE's original obstruction. Neither normalization yields
a free improvement from vanishing source thinning.
