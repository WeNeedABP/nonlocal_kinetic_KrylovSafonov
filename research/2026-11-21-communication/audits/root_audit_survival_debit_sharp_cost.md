# Independent audit — OSD36 survival debit and sharp first-birth cost

21 November 2026. Reviewer: /root; author: /root/direct_proof.
CANDIDATE_VERSION: notes/direct_optional_survival_debit_and_sharp_birth_cost.md,
Git blob 1689b5f3cc5669909079f596661a32554b04c1f3.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Independent written reconstruction of the
optional identity and actual constant-stable auxiliary example. No numerical
experiment or formal proof checker is invoked.
SCOPE_CHECKED_AND_NOT_CHECKED: OSD1--OSD13 as an auxiliary-law theorem and method
obstruction. The example does not realize the two native sharp-failure heights;
it is not an admissible counterexample to the target theorem.
VERDICT: NO_GAP_FOUND in that stated scope.

## Reconstruction

At R=tau on success and the actual terminal trial time on failure, split
E[H_R|F_S] into the two disjoint events. This is exactly OSD3, with the stated
nonnegative optional debit. Global first-event sampling yields OSD4, including
all elapsed gaps. It does not count the same successful descendant repeatedly.
If a class-D Doob--Meyer representation is available, optional sampling of its
uniformly integrable martingale identifies the debit with the expected
predictable decreasing part. No such identification is needed for OSD3.

In the example the physical process is unchanged isotropic stable motion.
Independent thinning of its separated finite channel has intensity
lambda_t=j0 chi(V_pre) and exact receiving density rho. For each fixed delta,
the exponential Z=(1+b)^N exp(-b J) solves dZ=bZ_pre(dN-lambda dt).
Its localized second moments are bounded by exp(b^2 j0 delta), which is finite
for that fixed delta. Hence localization is uniformly integrable and Z is a
true martingale; a bound uniform as delta tends to zero is not claimed.
The joint generator of every bounded increasing concave height transform has
exactly the nonpositive jump remainder in OSD8. There is no hidden physical
coefficient change, discarded jump, or positive singular source.

The stable short-time maximal estimate and the plateau of chi give the first
mark probability j0 delta(1+o(1)). At that first mark J_tau<=j0 delta, so
H_tau >=1+(1+b)e^(-1). This proves the stated lower height moment and the
1/delta normalized order, while optional sampling gives an upper unnormalized
moment of two. The fixed tuple, initial height two and A=0 do not vary with
delta; only the auxiliary height martingale does.

Finally J_delta/(j0 delta) tends to one in probability. On survival the
height is 1+exp(-b J_delta), bounded by two. Dominated convergence yields
surviving height 1+e^(-1). Exact optional sampling at tau wedge delta then
gives successful height 1-e^(-1). Thus an order-one survivor loss can be
martingale redistribution even with zero predictable debit.

## Consequence and limitation

The construction proves that optional height, all concave-resolvent signs,
and an actual full stable physical law alone cannot improve the short-strip
conditional first-birth cost to a uniform constant for fixed positive entrance
height. It does not refute a sharper claim using the genuine paired native
fields, their geometric separation and their full signed current. The source
states this distinction explicitly.
