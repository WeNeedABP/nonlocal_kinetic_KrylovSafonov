# Independent audit of curvature-adapted safe receiving volume

Date: 2026-11-10 UTC. Reviewer: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the stated auxiliary native/source scope.**

## Exact object audited

Source:
`../notes/curvature_adapted_safe_resets_and_accepted_velocity_volume.md`,
version 2, Git blob `6afb434009ce944069301ece1ae8c2814f8b583d`.

Version 1 `d8cf3a20fc9aec359b34244e76e67cdf4679f805` is preserved at
`../versions/curvature_adapted_safe_resets_and_accepted_velocity_volume_v1.md`.
I checked v2's explicit normalization paragraph; it changes no estimate.

I reconstructed the rearrangement bound with its constants, the raw
branch and zero-curvature cases, the conditional density/covariance
consequences, the pointwise absorption on the new law, and the costs
of excluding bad senders. The matching PFA/RRP source and audit
interfaces were checked. No source-to-occupation trace or common
product minorization is included in this verdict.

## 1. Rearrangement and the zero-curvature case

For the sublevel set E_delta in B_r, every w outside
E_delta union(-E_delta) has BOTH receiving values larger than
the incoming value plus delta. Thus its centered second
difference is greater than 2 delta. This proves CAV2 with
the correct orientation.

If |E_delta|=e and 2e<=omega_d r^d, the excluded union has
volume at most 2e. Removing a centered ball of that volume
minimizes the remaining radial singular-weight integral.
This can be justified first with a radially decreasing
truncation of the weight and then by monotone convergence.
With s=(2e/omega_d)^(1/d), the exact lower bound is
\[
 {d\omega_d\over\sigma}(s^{-\sigma}-r^{-\sigma}).
\]
Solving the resulting inequality yields exactly CAV1.
If 2e exceeds the ball volume, its stated right side is
at most half that volume, so the conclusion is immediate.

At A=0 the continuous centered difference vanishes at every
nonzero mark. Each symmetric pair has at least one member
on the required weak sublevel side. The ball is invariant
under w -> -w, giving the half-volume bound. No assertion
that W is constant is needed or made.

For an alternative fixed normalization of nu, the curvature
in this exact rearrangement formula must be rescaled by
that normalization; the later structural constants absorb it.
The exact cosine calibration uses kappa and A_W with the
SAME chosen nu.

## 2. The branch restriction is retained exactly

For W_v<1/2, the two PFA conditions are equivalent to
\[
 W_y\le W_v+\min(\delta,1/2-W_v).
\]
For W_v>1/2 they become the corresponding superlevel condition.
Thus A/delta_eff is exactly
max(M/c,A/gap) when A>0. CAV6 follows, and CAV7 is precisely
the condition under which the second term does not worsen
the structural M-dependent bound.

For A=0, the zero-tolerance sublevel or superlevel set already
lies in the correct branch. At W_v=1/2, the closed-branch
product is zero and H_y<=1/2 for every raw receiver, so all
receivers are accepted. These exceptional cases are handled
without dividing by a zero branch gap.

No missing branch or sender-boundary condition was found in
CAV6--9.

## 3. Density caps and covariance are conditional source statements

The lower reference density on B_r(v) multiplies the accepted
Lebesgue volume. Dividing the upper reference density by that
acceptance probability gives CAV9. Its constants have the
correct dependence on the rate, interior radius, and density
ratio.

A mixture of probability densities bounded by a common K
has the same bound. Thus the claim is valid under conditional
mixtures of the displayed receiving kernels on good senders.
It must not be interpreted as arbitrary conditioning AFTER
observing the receiver; the source itself makes no such claim.

The covariance argument is valid: bounded support makes the
second moments finite, and an absolutely continuous probability
cannot have zero variance in a nonzero direction. Markov's
inequality applied to the Mahalanobis square places at least
half the mass in the ellipsoid of squared radius 2d. Its
volume is
\[
 \omega_d(2d)^{d/2}\sqrt{\det\Sigma}.
\]
The density cap then gives the precise determinant constant
in CAV11. Bounding every remaining eigenvalue by 4R^2 proves
CAV12 and the displayed large-M consequences.

These are lower bounds for the conditional RECEIVING covariance.
The note correctly does not transfer them to the phase
occupation conditioned on its current position.

## 4. The adaptive tolerance is paid on its own new law

The exact PFA raw identity gives
\[
 JH+J|\Delta W|\le2\delta\,{\rm rate}(J).
\]
For delta=c A_W/M and rate(J)<=M this is at most 2c A_W,
including the A_W=0 case. The base folded loss is
c_lambda A_W with c_lambda=lambda/8. Choosing
c<c_lambda/4 leaves strictly positive structural coercivity:
\[
 (T+L_{base}+J)H
 \le h_j+\eta-(c_\lambda-2c)A_W-J|\Delta W|.
\]

Thus subtracting the literal JH drift from the base folded
clock produces an increasing clock. It pays raw absolute
curvature AND the absolute field change of every accepted
reset. There is no additional delta M forcing and no
change-of-law density.

At a fixed classical index the absolute curvature is Borel,
as follows either directly by integration or by fixed-j
dominated continuity. The accepted-kernel normalization is
Borel. At good interior senders its mass is positive, including
A=0 by the half-ball argument; where it is zero the source
is set to zero. The clock remains bounded by finite M, so
finite interlacing supplies the stated actual common law.

Receiving velocities remain in the fixed ball. PFA's complete
base-driver/last-reset identity consequently preserves its
uniform maximal moments and true-overshoot estimate on this
new law. No original-law occupation is silently reused.

The raw drift bound then follows from the original pointwise
equation, the bounded even base row, and the paid J|Delta W|.
The two convex clipping clocks and bounded square identity
give CAV18, retaining all base jumps, filtered jumps, and
true exiting receiving values. CAV19 uses only the separate
old product source plus moment truncation, and correctly
retains its weaker exponent.

Uniform estimates over each finite M do not construct an
infinite-rate process. The source explicitly retains the
fixed-alpha, finite-M, then classical-limit order.

## 5. Bad-sender exclusions have their stated costs

On the live near-cusp set with gap<g_0<=1/4, the clipped field
lies in[1/4,3/4]. Its error against either immutable bit is
at least1/4. The integrated near-bit bound therefore gives
O(alpha) time there.

The high-curvature set is bounded by Markov's inequality
against the same paid A_W integral, giving
C c alpha/(M g_0). Multiplication by a source intensity
bounded by M gives the two separate count bounds:
O(M alpha) for the cusp set and O(alpha) for the high-curvature
set, with fixed g_0. The classical errors are removed at
fixed M before any growing-rate diagonal.

The note correctly does not discard the first count on a
diagonal with M alpha large. Turning the source off there
preserves the pointwise inequality but creates a nonconstant
active clock. The velocity-boundary restriction is separate
and is not paid merely by declaring the receiver positive.

## 6. Calibration and the exact stopping point

For the original-PDE cosine field at v=0,
\[
 A_W(0)=2\kappa\alpha^2e^{\kappa(t-T)}.
\]
Substituting the adaptive tolerance into the relative filter
therefore cancels the field amplitude and gives
\(1-\cos y\le2c\kappa/M\). On the fixed unit receiver interval,
the accepted radius is comparable to M^(-1/2) at large M,
and its normalized variance is comparable to M^(-1).

This confirms that the fixed-M density cap is independent
of alpha, while its broadness may still degenerate with M.
The calibration is compatible with the lower bound in CAV13;
that general lower bound is not claimed sharp.

The accepted-volume and covariance information do not imply
a common product component: two bounded probability densities
on disjoint positive-volume subsets already show the logical
difference. Nor do they imply a corresponding lower bound
for the current phase conditional covariance.

## Verdict

The accepted-volume lemma, the zero-curvature convention,
the conditional receiving density/covariance cap, and the
absorbed own-law adaptive reset estimates are supported by
the displayed arguments. No material gap was found in their
stated scope.

The remaining tasks are the velocity-boundary/source restrictions
and a genuine same-population source-to-occupation or communication
estimate. The audit does not supply such a bridge and does not
resolve or refute the authoritative Holder target.

Exact dependencies:
CPB9c264371414cff9e6206dfe9c9abb6c36147c00d;
RRPv2af4902ae2fb3a7182a5275638cf8fa503bb8298c and audit
2bc2ff726f8528f99720c5a74737627548100c76;
PFAv2 36da1038718b26d65ff5dad1977973196bf6fbf5 and audit
86d374c3cfbb9d0d9a2f898f46af47c1a2add81b.

No local numerical execution or source-to-occupation theorem
is claimed.
