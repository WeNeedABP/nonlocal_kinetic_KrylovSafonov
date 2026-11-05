# Parent reconstruction of the same-clock reduction and logarithmic budget

Date: 2026-10-27. Reviewer: /root.
Frozen sources:

- canonical_same_clock_overlap_reduction_20261027a.md (CSO),
  04968ccba7b34aa3f147df2648ad9d970a3085e4.
- logarithmic_near_meeting_budget_20261027a.md (LNM),
  984b9a4fe173fcb33546a62e9c9fc709963c1ac1.
- weighted_extrema_backward_range_20261027a.md (WCR),
  4cb0c136e52155c7e7df5b4b543be49716fe7781.

Verdict: NO_GAP_FOUND in the stated auxiliary reductions, conditional on
the named and separately reviewed STF/WCE/NPC/TVA inputs. This is written
mathematical scrutiny, not formal verification. The reviewer proposed WCR's
separated-extrema argument and authored SAC, so shared derivation is
disclosed. The reviewer read each complete source and reconstructed the
interfaces below; no positive geometric overlap estimate is certified.

## 1. Same-time fibres, and one actual kernel

At WCE's global maximum the constant pair-envelope test has zero time and
velocity jets. Transferring it to the actual pair gives the smooth
support M(1+alpha Psi), with fixed-neighborhood velocity jets O(alpha)
and pair transport 2 alpha M t_hat. The coordinates lie in a structural
compact. NPC therefore applies. At lag zero its receiving comparisons
use only the sharp SAME-TIME modulus from STF; no constant-one temporal
modulus is required.

Choosing one absolute velocity annulus away from both contact velocities
turns the stable-weighted absolute fibre estimates into unweighted
averaged estimates. Their gap is at least 1-C alpha. Evaluating the
same-time modulus at equal receiving velocities gives

    1-C alpha <= |x_hat-y_hat|^(alpha/(1+sigma)).

For C alpha<=1/2 this implies structural positive spatial separation.
There is no remaining initial time lag.

WCR's scalar inequalities are correctly oriented: h'<=C alpha and
ell'>=-C alpha give one-sided backward bounds. The upper gap
h-ell<=1+alpha t^2, with equality at t_hat, supplies the other sides.
For later times, only the favorable upper bound for h and lower bound
for ell are needed to extend the range to an open neighborhood.

For a fixed large domain and clipping radius, the range enlargement and
tail source are both O(alpha), with constants allowed to depend on that
fixed geometry. The proof does not take the clipping radius to infinity
while declaring both coefficients small. Moving BOTH initial fibres to
one common negative time costs o(alpha), by continuity for that profile.
One TVA construction then approximates both fibres, the killed equation
region, and the entire receiving annulus over that region. Its global
range normalization is common to both starts and preserves the physical
ellipticity. Normalized extremal parameters are divided by 2-sigma before
TVA, as required to obtain the physical kernel convention.

The final receiving-set clarification was requested in this review:
the compact time-space region times A1 must be included for the later
modulus transfer in LNM. It is freely available from TRC. The first-jump
overlap inequality itself does not require a sharp classical seminorm.

## 2. Survival, stopping, and the overlap upper bound

The residual kernel K-J retains the physical lower bound lambda/2 and
upper bound Lambda. Its constant positive Levy baseline and finite
adaptive remainder construct an actual process for each approximation,
even when the finite proposal rates have no uniform bound.

The standard velocity maximal-displacement bound follows by removing
jumps larger than a fixed fraction of V_* and applying the L2 martingale
maximal inequality to the remainder. Evenness removes the annular drift.
Taking V_* large gives survival probability at least 3/4 for horizon one;
the chosen spatial radius then contains every path whose velocity stays
inside. Both discounted projected occupation masses have a fixed
positive lower bound.

The first independent J-jump formula uses the original nonnegative
classical function and retains actual jump overshoots. It produces one
common receiver function m in [0,1] with

    integral m dnu_minus + integral (1-m) dnu_plus <= C alpha.

The common part of the two measures is dominated by both. Splitting its
mass into the two displayed integrals gives common mass <=C alpha.
The processes use the same kernel, initial clock, velocity density,
domain and horizon. No comparison with different laws or a universal
Lebesgue reference is inserted.

The varying initial positions cannot be replaced by their limits without
a separate uniform continuity theorem for the laws. CSO expressly keeps
them varying. Coarse-bin or weak convergence agreement does not give a
uniform common mass: the checkerboard diagnostic is correctly scoped.
Conversely, a uniformly positive common submeasure does survive a tight
weak limit by subsequence selection, as CSO states.

## 3. Logarithmic and bounded-transport consequences

For any one same-clock subcoupling, marginal domination transfers the
two receiver deficits. The same-time modulus gives, with r=|x-y|,

    integral (1-r^(alpha/(1+sigma)))_+ dmu <= C0 alpha.

This uses the nonnegativity of the deficit when restricting to r<1.
A modulus constant 1+O(alpha) and an additive O(alpha) approximation
error are sufficient; a fixed larger constant would not be.

The inequality 1-exp(-s)>=(1-exp(-1)) min(s,1) gives a uniform truncated
log inverse-distance moment. For weak limits, first use the bounded
continuous function min(log_+(1/r),N), including its value N at r=0,
then let N increase. Tonelli gives the scale-integrated small-ball
constraint. The added common-record qualification is necessary:
integrating lower bounds from separately chosen couplings at different
scales is not justified without a common record or paid mixture.

For a record of mass m, put a=alpha/(1+sigma) and d0=min(1,r).
The previous estimate gives E d0^a>=1-C0 alpha/m. Concavity gives
E d0^a<=(E d0)^a, hence

    integral d0 dmu >= m(1-C0 alpha/m)^((1+sigma)/alpha).

This is a structural positive lower bound when m stays positive and
the deficit constant stays bounded. It holds for EVERY admitted
same-clock subcoupling. Polynomial near-meeting probabilities have
finite logarithmic moments and do not contradict it by themselves.

## 4. Remaining obligation

The reduction now has actual laws and linear small-exponent errors.
To obtain the target, one must still prove either a uniform positive
common projected occupation mass, a nonintegrable common-record
near-meeting lower bound, or a fixed positive record mass with bounded
spatial transport cost tending to zero. None is supplied by these notes.
The audited statements are necessary consequences of a failure sequence
and sufficient criteria when combined with an additional geometric theorem.
