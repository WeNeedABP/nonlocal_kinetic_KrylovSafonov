# Reconstruction of equivalent finite Gaussian resets

Date: 2026-10-27. Reviewer: `/root/actual_evolution`.

CANDIDATE_VERSION: `finite_gaussian_reset_equivalence_20261027a.md`,
frozen Git blob `a06c35eb2fc4d22e87eb10c4b2af38bfc30a3733` (FGR).

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction with shared
context. The reviewer authored LSP's exact-label limit and independently
observed that finite intensity changes preserve its zero-error event.
The candidate author supplied the Gaussian-reset likelihood and its ordered
product proof; the reviewer checked that complete proof and all stated
characteristics and receiver identities. This is not a blind review.

VERDICT: **NO_GAP_FOUND within the exact-label, finite-rate equivalent-law
scope.** This verifies neither a uniform transfer of nonzero alpha errors
nor an exclusion of the resulting measurable spatial partition.

## 1. The unbounded ratio does not prevent the mean-one identity

For `a_t(w)=q gamma(V_(t-)+w)/K_t(w)`, the compensator identity is
`integral a_t K_t=q` pathwise. Thus compensation gives
`E sum a_s(Delta V_s)=qT`; in particular that nonnegative sum is finite
almost surely. The product of 1+a is finite and strictly positive.

The ordered product expansion is valid first for finite jump sets and
then by monotone convergence. Its nth term uses strictly increasing times,
so the recursive integrand is U_(n-1)(s-), which is predictable. Nonnegative
compensation gives

    E U_n(t)=q integral_0^t E U_(n-1)(s)ds=(qt)^n/n!.

No independence of the ratios from the previous history is needed in this
calculation. Summing by Tonelli gives E U_t=exp(qt). The same calculation
conditionally after a fixed earlier time proves the martingale property
of L_t=exp(-qt)U_t. The conditional calculation at time zero retains the
entire initial tagged distribution.

The likelihood is everywhere positive up to a P-null set and has mean one,
so Q and P are equivalent on the terminal sigma field. Its lower bound
exp(-qT) is correct; an upper bound is neither available nor used. In
particular no exponential moment of a stable velocity tail has been
silently substituted for the product argument.

## 2. The changed generator includes the finite reset without a missing drift

The jump product calculation changes the compensator to (1+a)K=K+J.
Under a bounded truncation h, the drift changes by integral hJ. This
cancels the added truncation subtraction and leaves precisely the finite
uncompensated receiving operator

    q integral [phi(x,v')-phi(x,v)] gamma(v')dv'.

The original even stable component has the original zero symmetric drift.
The total operator is correctly allowed to be non-even; claiming it were
still in the target class would be wrong, but the candidate does not do so.
Transport and continuity of X are path properties and therefore persist.
Absolute continuity on the existing conservative path space also pays
conservativity under Q on the fixed finite horizon.

## 3. Marking really creates fresh independent receiving velocities

Marking with J/(K+J) gives reset compensator J_t(w)dw dt. The receiving
coordinate v'=V_(t-)+w transforms this to the deterministic measure
q gamma(v')dv' dt. The exponential counting martingales for disjoint
receiving sets identify its conditional Laplace transforms with those of
a Poisson random measure. Thus reset times have rate q and each receiving
velocity is an independent gamma sample relative to the pre-reset
filtration. The original residual control may depend on the reset in its
future; that dependence is retained throughout.

Since X is continuous and I is initial, a bounded Borel function of
(t,X_t,I) is predictable. The zero-error label relation survives
equivalence and, by the reset compensator formula, also holds at reset
times almost surely. Applying compensation to a product of a predictable
spatial/tag test and a receiving-velocity test gives exactly FGR4.2.

## 4. The no-reset identity is exact, with the original path law retained

Conditional on the unmarked path, the no-reset probability is
`product (1+a)^(-1)`. The product is well defined because sum a is finite.
It cancels U_T in the Q likelihood, leaving

    Q(A and no reset)=exp(-qT) P(A)

for every terminal event in the original path variables. This does not
require the original controls to ignore resets. It is a marked-path
identity and includes their full history dependence.

## 5. The surviving gap is stated correctly

Exact zero label error survives every fixed finite q and variance. A small
nonzero error need not survive an unbounded upper likelihood at the same
rate. Nor can a merely Borel chi be passed through a weak q-to-infinity
or variance-to-infinity limit without additional control of the joint
physical-time/position occupation. The candidate explicitly preserves
both distinctions. Fresh Gaussian births satisfy GFP's frozen hypothesis,
but their later evolved laws need not retain its product form. No overlap
or target resolution is supplied by this audited result.
