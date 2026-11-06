# Independent reconstruction of the direct same-time contact reduction

Date: 2026-10-27. Reviewer: `/root/viscosity_approximation`.
Candidate: `direct_same_time_contact_overlap_reduction_20261027a.md`,
frozen Git blob `05030514477db8193b9b0181d14d1831ad114ec6`.
Verdict: **NO_GAP_FOUND in DSC1--DSC5**, with the exact scope below.
This is written independent mathematical scrutiny, not formal verification.

The reviewer authored STF, STE, TVA/TRC, and CSO, which are explicit
inputs of this reduction. The new assembly and direct raw-contact
observation are due to `/root/direct_hitting`. The source was read in
full, together with the relevant complete STF and NPC statements and
their viscosity-passage sections. No new positive overlap theorem is
claimed by the source or by this review.

## DSA1. The raw contact really supplies the fixed-radius test

The sharp same-time inequality holds on the entire ancient strip. Hence
the pair expression `2[A-P_alpha]` is at most zero globally and equals
zero at the specified normalized pair at time zero. Its supremum over
spatial pairs is finite from above and has that actual attaining pair.
Only this designated pair is required. No compactness or attainment of
the spatial supremum at nearby parameters is being imported.

At the unit pair the quantity

    S=|v-w|^8+|x-y|^(8/(1+sigma))

is exactly one. On a fixed small pair-velocity ball, with the spatial
pair held fixed, it stays bounded away from zero. The first two velocity
derivatives of `S^(alpha/8)` are therefore bounded by `C alpha`, uniformly
for the stated small-alpha range. The spatial exponent `8/(1+sigma)`
is greater than two. In particular its spatial gradient has a continuous
zero value when the spatial difference vanishes; no differentiability
at a nonexistent fractional corner is being used.

Direct differentiation gives the pair-transport derivative at the
normalized point as

    (alpha/(1+sigma)) (v_* dot x_*) |x_*|^(8/(1+sigma)-2).

It is bounded in absolute value by `C alpha`. With NPC's `c=2`, pair
cost `2P_alpha`, zero buffer, and zero scalar upper test, the supporting
function is exactly `Q=P_alpha`. Thus both the local jet bounds and the
required lower transport bound hold with structural constants.

The compensated slopes have the claimed signs:

    p_1=D_v P_alpha,    p_0=-D_w P_alpha=p_1.

The original high and low functions are not required to have classical
derivatives for this conclusion.

## DSA2. The viscosity and terminal-cap interfaces are adequate

For the viscosity passage, the pertinent input is NPC3's local strict
pinning at the designated spatial pair. One need not preserve other
global maximizers after clipping or approximation. In particular a
possible diagonal winner elsewhere does not affect the fixed
nondegenerate unit pair or its velocity test neighborhood.

At the ancient cap, replacing the scalar upper test by
`phi+epsilon/(-t)` moves maximizing contacts to negative times. The
added derivative is `+epsilon/t^2`. NPC needs a LOWER bound on the
common-time transport difference, so this added derivative has the
favorable sign. Its possible size does not enter the unfavorable
receiving bound. The fixed velocity jets are unchanged. Strict pinning
and continuity select contacts approaching the designated cap point.

For each fixed clipping radius, one joint TVA/TRC approximation gives
classical equations on the two contact neighborhoods and convergence on
all prescribed receiving compacts. On increments outside the fixed local
test radius, bounded clipped tails and compact convergence pass the
favorable-sign integrals. On smaller increments the supporting test
provides the `C alpha |j|^2` bounds. Fatou passes the compensated absolute
integrals. The clipping source tends to zero as the radius tends to
infinity because alpha is smaller than sigma.

All receiver comparisons in this use of NPC involve equal physical
times. STF's exact same-time seminorm is sufficient. Alternatively STE
supplies NPC1's full `1+C alpha` bound as well; the proof does not need
an unproved sharp full spacetime constant equal to one.

## DSA3. Purity implies separation at the original spatial pair

The resulting two compensated absolute stable integrals are `O(alpha)`.
Choose one common absolute receiving annulus away from both base
velocities and outside the translated compensating cutoff. Both stable
weights have a fixed positive lower bound there. The two unweighted
receiving mean deficits are consequently `O(alpha)`.

At the SAME receiving velocity, the sharp same-time modulus reduces
exactly to `|x_*|^(alpha/(1+sigma))`. Thus

    1-C alpha <= |x_*|^(alpha/(1+sigma)).

For `C alpha<=1/2`, taking logarithms gives

    log |x_*| >= -2C(1+sigma).

The upper bound `|x_*|<=1` follows from the original normalization.
This produces a structural positive spatial separation at the original
raw pair. No weighted remaximization or velocity-to-position relabeling
is hidden in this step.

## DSA4. The bounded classical realization uses one kernel throughout

STE's two-anchor estimate supplies, on any fixed time/spatial strip,
an `O(alpha)` range enlargement on each fixed velocity ball. Clipping
to an interval large enough to contain the ENTIRE equation neighborhood
leaves the equation values unchanged there. Only remote receiving values
change, with source debit

    C alpha (1+log R) R^(alpha-sigma).

Here R is fixed structurally before alpha decreases to zero. Clipping
inside the equation region directly to `[0,1]` would not have this
two-sided justification, and DSC does not do so.

The small negative common initial time is obtained by ordinary
continuity of the two compact receiving fibres. Its distance from the
ancient cap may depend on the profile. This is sufficient for TVA's
open future neighborhood; it is not the uniform future margin supplied
separately by TIP6.

The TVA/TRC receiving compact is understood exactly as in CSO: it
contains both initial fibres and the full compact

    [t_alpha-1,t_alpha] x closure(B_L*) x closure(A_1).

The approximation is joint, so both starts and all subsequent receiving
tests use the same classical function and the same realizing kernel.
Centering the clipped interval at its midpoint before applying TVA,
then undoing the centering, retains the whole global interval up to the
chosen approximation error. The final common affine normalization costs
only `O(alpha)` in the initial deficits and source. This is the precise
range-preservation implementation of DSC4's normalization.

Finally, subtracting CSO's same fixed finite testing channel leaves one
residual kernel within its stated ellipticity range. The two actual
processes use its common physical elapsed clock, common initial velocity
law, and common fixed stopping geometry. SAC then gives the two opposite
receiving-colour inequalities. For `0<=m<=1`, their sum bounds the mass
of the common part of the two projected occupation measures. Hence the
claimed `O(alpha)` overlap upper bound follows.

## DSA5. Exact accepted scope

The direct chain

    STF -> raw fixed-radius contact -> NPC purity -> STE range
        -> one joint TVA/TRC realization -> SAC

is valid. It simplifies the basic necessary projected-overlap obstruction
at a hypothetical bad tuple. It supplies neither a structural proposal
rate nor a positive overlap lower bound. WCE/TIP's integrated physical
winner purity and uniform future-margin extraction remain additional
information, not consequences silently removed by this simplification.
