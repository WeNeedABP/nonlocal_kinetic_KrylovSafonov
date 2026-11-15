# Audit of finite focal stages and the active selector debit

Date: 2026-11-15 UTC. Reviewer: `/root/spatial_trace`.

**CANDIDATE_VERSION:**
`../notes/alternate_finite_focal_switches_and_active_gluing_rate_debit.md`,
Git blob `22814aa586e680498c4464ae544d047d995175a9`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** independent-agent written-proof
review of the FSC corollary and GRD comparison. The reviewer reopened
NFH and its matching audit, and read VRH in full with particular attention
to its ordinary parabolic Sections 2--4. The candidate author clarified
the weighted pushforward required for a restricted outgoing selector
after a reviewer query; this audit binds the clarified bytes.

**VERDICT:** CHECKED / NO_GAP_FOUND in the stated inherited-input and
auxiliary scopes. No general kinetic transition modulus or common-row
counterexample is proved by these statements.

## 1. Fixed finite focal stages

The new compactness step is valid. At most K stages produce finitely
many deterministic endpoints after every allowed time translation and
kinetic scaling. Compactifying those endpoints, padding empty stages,
and taking a subsequence leaves a positive-length closed interval away
from every limiting endpoint. For all sufficiently large indices that
interval lies in one raw stage, and its index can be fixed.

The real normal matrix on that stage then admits exactly NFH2's finite
block compactification. A smaller positive-length interval can avoid
all finite real block limits. Its projective transformation has the
required common norm, inverse and time-derivative bounds. The raw
finite-interlacing transformed velocity is a literal common Markov
family on THIS interval; no transformed Markov property is asserted
across switches or inferred for an arbitrary limiting weak solution.

LTF's conditional estimate accepts the actual incoming phase/tag law
at the left endpoint. Its tagged Fourier majorant therefore passes to
the same limiting spatially tagged law on the safe interval, exactly
as in NFH4. Both tags remain positive under the conservative law.
Continuous spatial densities, inherited full support, and segregation
give the same contradiction.

The invariances needed by the original sharp-failure reduction are
retained: a real scalar multiple and real scalar shift of a normal
matrix are normal; fixed-channel removal and additive inner-mark
replacement preserve the focal form on each deterministic piece.
The inherited coefficient extension can add only a fixed number of
constant-row pieces. This is a finite-count proper class with constants
allowed to depend on K. It makes no uniform assertion as K grows and
does not cover simultaneous dependence on two focal coordinates.

This audit verifies the extra finite-stage argument conditional on
NFH's original-classical sharp reduction and full-support/tag inputs;
it is not a new independent reconstruction of that complete historical
dependency chain.

## 2. Literal first-disagreement comparison

The shared additive row below r_0 allows identical inner drivers. Above
r_0 the total rate is finite, including the entire far tail. Shared
upper Poisson proposals with shared uniform marks therefore keep the
two states identical until the first different acceptance. The common
physical transport also agrees until that time.

At the common state, the discrepancy rate is exactly (1-chi)A for
q_0 versus q_chi and chi A for q_1 versus q_chi. These are the factors
written as |i-1+chi|. Stopping at disagreement and then enlarging to
the full positive q_i integral proves GRD2 with the original marginal
on the right. No row-dependent future event enters compensation.
The endpoint TV convention has maximum one, so the coupling bound
needs no additional factor two.

Triangle inequality yields GRD3. With the same initial distribution,
the two q_chi laws coincide, including for each smooth approximating
selector. The remaining pointwise minimization against
m=dt(mu_0+mu_1) gives A min(p_0,p_1). Since A is bounded at each fixed
r_0 and the horizon and probability masses are finite, A m is a finite
Radon measure. Smooth [0,1]-valued selectors approximate the minimizing
Borel selector in its L1 norm. Thus GRD4 holds without making a
classical assertion about a limiting Borel selector.

For selectors that only read (t,Y), the clarified candidate pushes
the WEIGHTED measures alpha_i=(t,Y)_#(A dt mu_i). The best debit is
the overlap of these two measures with respect to their sum. Only if
A factors through (t,Y) may it be factored out after projection.
This avoids an unauthorized full-phase classification step.

The divergence of the rate bound as r_0 decreases is retained. A small
unweighted classification error alone does not imply a small coupling
error; the actual discrepancy rate is the necessary weight.

## 3. Ordinary velocity readout

VRH2--4 prove the ordinary parabolic spatial-in-v estimate separately
from VRH's later coordinatewise-reflection kinetic argument. Its finite
cutoff coupling restores both full even marginals; the strict power
drift, all exit/overshoot faces and the order of cutoff then gap limits
are explicit in the source. No reflection premise is used in this
ordinary input once a bounded classical ordinary equation is given.

For a smooth finite-interlacing q_chi, smooth bounded backward payoffs
are classical by the additive-inner-driver construction and its finite
smooth perturbation. Centering and stable time/velocity scaling apply
VRH13 on arbitrary translated balls, with boundedness treating large
gaps. This gives GRD5 for smooth terminal payoffs; regular probability
measure duality gives the stated endpoint TV estimate.

Integrating this estimate against any coupling of the two initial laws
gives the bounded transport cost in GRD6. For a fixed positive readout
time, that bounded cost metrizes common weak convergence. In the rapid
write example, original increment evenness and the stable upper bound
give the conditional beta-moment of each velocity increment of order
h^(beta/sigma), uniformly in its starting velocity. Coupling the same
initial receiver and using beta<1 yields the displayed
C(h/T)^(beta/sigma) bound. No initial velocity moment is needed.

These claims concern a subsequent velocity-only common row. The source
explicitly does not assign the same TV modulus to a general kinetic row
depending separately on both X and V.

## 4. Scope and exact inputs

The final AHO/PCE discussion is an architectural scope reminder; those
claims are not ingredients of FSC or GRD and are not newly audited here.
No homogeneous tangent extraction, arbitrary-stage uniformity, full
kinetic common-row modulus, or continuum separation is supplied.

The load-bearing sources checked are:

- NFH `normal_focal_kernel_exact_holder.md`,
  `9e7210dadbf55a100d7afb4a9daf27231bc290d5`;
- its audit `normal_focal_holder_coupling_audit.md`,
  `b158ddb7da749edd66f2c6afebbb530456cafe5b`;
- VRH `counter_coordinate_reflection_holder.md`,
  `f2a66a35848715c473ec6dbdd1126d4cbf7a92a5`, ordinary Sections 2--4;
- OCT `alternate_outgoing_common_row_conditional_translation_tv.md`,
  `744bc937b6e4bc4c90ce2664e8ed9da526637ea1`, whose transverse
  comparison was already independently reviewed in the exact audit
  `spatial_audit_outgoing_conditional_translation_tv.md`,
  `2ad01dc24b9a56c353788c2a24a5e7eba44082bc`.

The fixed window remains 2026-11-15 14:37:22 UTC through
2026-11-16 00:37:22 UTC. The unrestricted target remains open.
