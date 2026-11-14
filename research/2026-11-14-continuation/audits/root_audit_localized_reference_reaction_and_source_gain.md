# Root audit of localized reference reaction and the same-observation source gain

Date: 2026-11-14 UTC. Reviewer: /root.

Exact source read in full: RLS v1,
`../notes/reference_reaction_localization_and_same_observation_source_gain.md`,
Git blob `a2fec1036256328c72a06595d6f54bba2749785b`.

Result: **PASS at the displayed auxiliary scopes.** This is a written
audit, not formal verification. Neither an instantaneous source-to-future
calibration nor a fine budget for an added source population is proved.

## Inner absorption and the logarithmic convolution

The full stable estimates give K_a/p_a <= C(l+|y|)^sigma/a, with
l=a^(1/sigma). On |y|<=delta=c tau^(1/(sigma+1)), multiplying by
|y| times the bounded logarithmic gradient of k gives
C[delta+delta^(sigma+1)/(A tau)]. This is uniformly as small as
requested after choosing c and then tau_0. The order of these choices
is correct, and neither depends on a fine endpoint or native index.
The nonnegative posterior loss may therefore be left completely arbitrary
in this pointwise comparison.

The scale delta/l tends to infinity. More precisely its logarithm has
coefficient 1/[sigma(sigma+1)] in log(1/tau). Consequently the incoming
mass of K_a on |y'|<=delta/4 is bounded below by c_1 z on the stated
fine strip. This uses the full reference kernel and does not discard
the reference ages outside that ball in the experiment.

For d>=1, the density b_delta is even, smooth at zero, and has uniformly
bounded total rate. In the radial rate integral its small-radius part is
bounded by a constant times delta, and the remaining integrand is bounded
on [delta,4]. Its coefficient relative to the original stable row is
uniformly bounded by C c_b. For delta<=|y|<=2 and |y'|<=delta/4,
b_delta(y-y') >= c |y|^(1-d), while the receiving g has a uniform bounded
translation comparison with the original g(v). This proves RLS10.

The normalization is correct: A_k on the local annulus is at most
C/z times the UNNORMALIZED source receiving integral, hence at most
C S_b^IRA. Dividing by tau z gives C S_b^IRA/(tau z), as in RLS12.
Every source term uses the original experiment's u, not the Bayes
predictor fitted to the new source. No nonlinear risk monotonicity is
being substituted for this literal same-predictor comparison.

## Full tails and the separate Student experiment

For the original subexponential k, the far face really remains. At
v=0 and fixed positive a, a compact additive receiving source gives
H=O(|W|^-d). The whole product source also has this upper tail: away
from W use the K tail, and near W use the integrable receiver's
|W|^(-2d-2sigma) tail and the at-most-logarithmic local K mass. The
reaction density divided by k is of order |W|^(beta-d), so these
specific convolved source kernels do not uniformly dominate it. The
source correctly labels this as a limitation of that comparison, not
as a native counterexample or a universal obstruction.

For k=eta, its power 2d+2sigma exceeds d+1, so the required first
moment is finite, including d=1 and arbitrarily small positive sigma.
It also satisfies the displayed ground/receiver comparisons and bounded
relative derivatives used in the inherited IRA estimates. This is a
new auxiliary observation with its own posterior; no posterior is
transferred from the original subexponential experiment.

The fixed small additive source supplies H>=c g(v)K_a(y) for |y|>2
uniformly in a<=1. When |W|>=|y|/2, |y|/<W> is bounded. On the
complementary region the WHOLE even product channel has a receiving
half >=c g(v)<W>^-d, obtained by integrating its receiver over a fixed
ball. The remaining reaction factor is |y|^(1-d)/<W>, which is at
most C<W>^-d precisely because d>=1. The reflected original mark
is retained in the source; only positivity is used to retain its
product half for the lower comparison.

These checks establish the complete RLS18 with the two distinct clocks
C/(tau z) and C/tau. The latter has no proved logarithmic gain. Uniform
finite source rates and fixed-reward descendant fidelity do not by
themselves pay either instantaneous posterior trace or preserve an
augmented population's constant fine budget; BCF's counter-calibrations
remain relevant. The authoritative target is unresolved.
