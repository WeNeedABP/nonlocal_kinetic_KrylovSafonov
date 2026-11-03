# Independent audit: one-sided weak-scaling parabolic Hölder theorem

Date: 3 November 2026. Reviewer: `/root/counterexample`.

CLAIM_UNDER_REVIEW: OSP1--19, including the explicit exponent,
finite-cutoff common/residual coupling, bounded-time/ambient-exit
comparison, ordered limits, and time modulus.

CANDIDATE_VERSION: `root_one_sided_weak_scaling_parabolic_holder.md`,
frozen Git blob `f5ea4f2955ae9186970bf4deb3f6071b56526c0d`.

VERDICT: **NO_GAP_FOUND** in the stated scalar proper-class scope.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the entire frozen candidate
and independently reconstructed every integral, marginal coupling
subtraction, stopping estimate, and source convention. Written
mathematical audit, not formal verification. No external regularity
theorem or process-existence theorem is needed.

## 1. Power gain and common-channel mass

For beta<a0, the integration-by-parts boundary at infinity is paid
by delta-independent growth O(z^beta) and N(z)=O(z^(-a0)). At zero,
the increment is O(z), and zN(z)->0 follows from a1<1. On z<delta
the weak-scaling bound is N(z)<=N(delta)(delta/z)^a1; on z>delta
it is N(z)<=N(delta)(z/delta)^(-a0). Since beta<1, the factor
(delta+z)^(beta-1) is bounded above by delta^(beta-1) or z^(beta-1)
on those two respective regions. The constants in OSP6 are therefore
exactly 1/(1-a1) and 1/(a0-beta), with the stated C0 upper bound.

The selected receiver channel has rate
lambda[N(2delta)-N(3delta)]. The lower scaling from delta to 2delta
and upper scaling from 2delta to 3delta give precisely
`lambda 2^(-a1)[1-(3/2)^(-a0)]N(delta)`. This rate stays positive
independently of beta, as required by the argument.

## 2. Both true marginal rows and finite construction

For lower/upper states with gap delta, the simultaneous increments
z+delta and z land at the same actual point. The lower marginal
subtraction is lambda nu(u) on [2delta,3delta]. The upper subtraction
is lambda nu(u+delta) on [delta,2delta]. The first is bounded by
the lower ellipticity row; the second is bounded by its row because
nu is nonincreasing. Every residual density is thus nonnegative.

The three proposal clocks described in OSP3 all have finite fixed
rates for each epsilon. Their Borel accept/reject formulas reconstruct
the desired time-dependent joint kernel recursively, with the state
ordering updated after every event. The predictable marginal
generators in the joint filtration are exactly the cutoff generators
at the corresponding marginal state and common physical time.
Coalescence is permanent because after equality those arguments
are identical. No law with infinitely many unresolved small jumps
has been assumed.

The unfavorable cost for either residual marginal is bounded by
the full positive increment used in OSP6. Lower-state marks <=2delta
have nonpositive cost and may be discarded. Consequently removing
small negative increments in the finite-cutoff process causes no
missing error: the proof never used them. All common-channel marks
are present for delta>=epsilon. The explicit beta in OSP5 yields
OSP9 with k0=lambda c0/2 and the stated sign.

## 3. Stopping and actual receiving-state exits

While both states are in [0,B] and the gap exceeds eta>epsilon,
the weak-scaling bound gives delta^beta N(delta)>=B^beta N(B)>0.
Capping the cost at a value above B^beta leaves its pre-stop values
unchanged and only lowers receiving values, so its generator retains
the same upper bound. Bounded Dynkin and nonnegative terminal cost
therefore give OSP11. Arbitrary large jump overshoots are retained.

The ambient cutoff phi is zero at every allowed initial state and
one at every exited state, including an overshoot. Its increment is
bounded by C min(z,1), whose nu-integral is finite and structurally
controlled by OSP1. Applying each marginal's bounded test formula
at the joint stopping time proves the exit bound OSP13. The time
budget contribution is correctly bounded by E tau/h0. A common
coalescing exit may be included without damaging any estimate.

## 4. The PDE and the two separate limits

Before stopping, physical time lies in [t0/2,1] and the state lies
in a compact interval. For each fixed g its continuous derivative
on a small receiving buffer controls the omitted marks by
`Lambda ||g_y|| integral_0^epsilon z nu(z)dz`, which tends to zero.
The original full generator is used everywhere else. On a small-gap
termination without exit, the individual compact modulus of g
controls the terminal difference; every other terminal difference
is bounded by 2M and charged to the actual exit or time event.

Thus epsilon->0 at fixed eta removes only the derivative error;
eta->0 subsequently removes only the individual modulus. No uniform
derivative/modulus assumption or process convergence is hidden in
this order. The pointwise equation hypothesis is essential and
correctly stated: finite chains can wait at individual scalar states,
so an arbitrary essential source representative cannot be used there
without the separate extremal-continuity reduction supplied by an
application.

## 5. Time modulus and tails

The accepted positive increment is dominated by the entire proposed
positive sum. Splitting at u/2 gives OSP18 from a large-jump count
and the mean of the smaller positive sum. The weak-scaling condition
controls both terms by C h N(u). Integrating at h^(1/a1) gives
the small-u contribution O(h^(beta/a1)); the u>=1 tail contributes
O(h) because beta<a0. Since beta/a1<1, this latter term is absorbed
by the asserted bound. This validates the full, untruncated beta
moment in OSP19, not merely a capped moment.

For the backward path started at (t+h,y), exit before h is charged
using an ambient cutoff. On nonexit the terminal physical time is
exactly t, where the already proved spatial estimate applies. On
exit, the differing physical terminal time is harmless because both
values are bounded by M. This proves OSP4 on its smaller spatial
interval [0,B/4].

## Scope conclusion

The result permits arbitrary measurable time/state row dependence
and arbitrary fixed contrast, but requires one common decreasing
one-sided base density with upper weak order below one. It is not
a full kinetic coupling. The explicit exponent is of order
lambda/Lambda with a0,a1 fixed. Its radial application still needs
the exact scalar coordinate, original essential-source reduction,
and true exterior estimate; those obligations are not discharged
by this audit alone.
