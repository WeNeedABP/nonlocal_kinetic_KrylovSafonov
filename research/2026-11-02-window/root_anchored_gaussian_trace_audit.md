# Root audit: actual anchored tube densities and full posterior traces

Date: 2026-11-02. Auditor: /root.
Status: NO_GAP_FOUND in the regular-pressure component of the actual
EOS replacement law, with the explicit moment and label premises.
This removes two previously open regular CTI defects. The unrestricted
Holder target, the small-gap signed current and singular pressure
remain unresolved.

Audited source: `current_anchored_gaussian_density_trace.md` (AGT),
`8b6c55d7a2fd5ed2096308d709fbd0d1ab5f6cd1`, read in full.
I also reread the complete WCP tube proof, PPA's pressure/chart proof
through PPA11, and the complete CTI algebra. The independent rank
audit `213deb251b776b0c0d0056b1845210293febaf8c` was read in full;
the direct audit independently reports the same conclusion.

## AGA1. The new density step is substantive

One cannot infer strong density convergence from absolute continuity
of a weak clock limit. AGT instead selects actual transverse roots,
with a fixed positive gap and bounded root velocities. The regular
carrier/anchor test is imposed at the root. It is never imposed at
a nearby observation time, where both ordinary paths satisfy the graph
and that test would be wrong.

A cadlag velocity difference has only finitely many roots on a
compact strip with speed bounded below. An accumulating sequence
from either side would either have speeds tending to zero or encounter
a nonzero one-sided limit making the position difference monotone.
WCP has already excluded velocity jumps at all spatial meetings.
Each retained root therefore has a disjoint monotone neighborhood
with uniform local speed and velocity bounds.

On such a neighborhood, setting t=tau+epsilon s gives a pointwise
Gaussian linearization with an integrable Gaussian bound in s.
Its linearized full-line mass is exactly |W_tau|. The Gaussian mass
outside the fixed root neighborhood tends to zero. Finite summation
gives pathwise L1 error tending to zero, including arbitrary bounded
Borel root weights.

Expectation convergence is separately paid. WCP's product identity

 integral g_e(D)W^2 dt
   =W_T G_e(D_T)-W_s G_e(D_s)-integral G_e(D)dW

and bounded-transform BDG give a uniform moment above one. The
weighted root clock has the corresponding moment by its positive
limit. Their sum bounds the L1 error, so uniform integrability and
conditional Jensen give AGT4 in dt times first-path probability.

## AGA2. The variable-width convolution is a genuine approximate identity

After partner averaging, the slope-marked root measure has AC time
marginal by ECI. Every slope-bin restriction consequently has an L1
time density. On delta<=|w|<=2M the probability kernels

       K_(epsilon,w)(r)=|w| g_(sqrt(2)epsilon)(wr)

have L1 derivative with respect to |w| bounded by C/delta, uniformly
in epsilon. Finite slope partitions reduce the assertion to ordinary
Gaussian convolution of finitely many L1 densities, at error bounded
by C eta times the total anchored clock. Taking epsilon to zero before
the partition mesh eta proves strong L1 convergence. The bound by
twice the clock mass pays expectation. This establishes uniform
integrability of the selected anchored tube densities on dt dP.

The selected tubes themselves may depend on the future through their
root neighborhoods. Their role is a nonnegative latent decomposition
of the actual observation measure; no adaptedness is asserted or
needed for this step. ECI is applied only to the intrinsic root clock.

## AGA3. Full posterior recovery and the shared observation noise

For a bounded actual tag T, its ordinary conditional mean a(t,x)
is recovered in L1 from X+epsilon N. Approximation of a by bounded
continuous time-space functions and contraction of conditional
expectation prove this even for a Borel a. This is the full posterior,
with no restriction to the root-selected population.

Under the two Gaussian observation factors, the standardized
observation displacement n=(y-X)/epsilon has mean -z/2 and variance
1/2, where z=(X-X')/epsilon. Its density relative to the standard
Gaussian is

        sqrt(2) exp[-(n+z/2)^2+n^2/2]
          <=sqrt(2) exp(z^2/4).

On |z|<=R this is a fixed bound. The selected joint observation
density is therefore bounded by C_R times the strongly convergent
anchored tube density. Uniform integrability transfers ordinary
posterior recovery to this weighted measure. Root rescaling separately
pays the |z|>R tail by the variance-two Gaussian tail times the root
mass. The bounded tag allows R to increase after epsilon decreases.

For almost every first path, t->a(t,X_t) has Lebesgue points almost
everywhere. ECI's AC root clock charges only those times. A common
Gaussian envelope for the bounded slope marks freezes the recovered
ordinary mean at the actual root. The earlier pairwise L1 error then
transfers this root freezing to the actual latent tube. These steps
prove AGT12 without a continuity assumption on a.

## AGA4. Regular-component assembly

The two root-selected anchored orientations exhaust the regular
transverse pair measure. Every such selected submeasure has its own
exact weak base limit by root localization. Thus a Borel singular
carrier need not be closed: it is not being selected by a nearby-time
indicator and then passed through a portmanteau inequality.

Equivalently, subtract each fixed selected nonnegative submeasure
from the full positive tube. Its known base limit is the full crossing
measure minus that selected root measure. After the gap and velocity
exhaustions, the remaining base projection is precisely the singular
pressure. No part of that residual can be reassigned to the regular
part by a change of representatives.

PPA11 supplies the singleton completed chart fiber over almost every
ordinary base point. The regular pressure ignores the exceptional
null set. Thus physical root traces also identify the regular part
of every common-chart joint marked limit. WCP removes low-gap
PRESSURE mass, and PWM removes velocity tails; neither operation
divides that mass by the gap.

For the posterior velocity mean, truncation reduces to the bounded
tag result. The positive tagged-pressure bound and PWM pay the
truncation tails. For actual source-count labels at a fixed age scale,
HLS provides the analogous count-pressure tail payment. These are
limits at fixed age, before any age-zero limit.

## AGA5. Exact conclusions and retained debts

On regular pressure, the observation-center mark is c=u and the
posterior tag-mean mark is the ordinary conditional mean a. For tags
with the stated actual continuity-at-meeting premise, CTI's affine
interpolant becomes the anchored tag. Its weak base integral is
sigma a by EAF's ordinary anchored bridge. Hence both finite terms
in CTI13 vanish separately, rather than being left as a possible
cancellation:

       b-sigma a=0,       (u-c)s_T=0

on the actual nonzero-gap regular pair law. There is no undefined
zero-times-infinity operation: WCP gives zero diagonal pair mass,
and s_T is pointwise finite away from the diagonal.

This does not prove integrability of s_T, remove the gap cutoff in
ESG, control the receiving derivative of log(1+a_h), or identify a
posterior trace on singular pressure. The other endpoint's tag mean
can differ from the ordinary anchored mean. Those remaining terms
must continue to be retained in the base entropy-current criterion.
