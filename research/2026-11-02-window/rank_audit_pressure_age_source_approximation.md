# Independent audit of pressure-age source-clock approximation

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `direct_pressure_clock_age_source_approximation.md`, frozen
80508bd2bfe57a4a20364aa4d33358990e4c7e1e.
Verdict: NO_GAP_FOUND in the possibly cadlag limiting-clock scope.
Continuity of the limit remains explicitly unproved.

## PAA1. True source layer and projected energy

USP's probability-mode positive ratio and eventual positive rank
displacement make the source measure of {A_(tau+h)=A_tau} tend to
zero. These events increase as h decreases. Each therefore already
has zero source measure, and rational ages plus monotonicity yield
immediate activity at all ages. No convergence rate is substituted.

The layer formula follows from the continuous Stieltjes change of
variable in A. Each birth contributes exactly min((A_t-A_tau)/ell,1).
Immediate activity makes its physical support shrink to the actual
postjump birth. Right continuity of Z gives the poststate limit in
PCA4. Count domination gives the expectation and fixed-time L2 limits.

The density cap c_n and simultaneous history-clock weight r_n retain
equal phase measures. SCF's future independence under the reference
clock A applies with the past factor B_ell r_n. It replaces only the
intrinsic C_n future tail, so equality of characteristic measures can
then be used legally. The continuous square identity gives
E C_n(T)^2<=2E C_n(T)N_I(T), hence the stated factor four after
Cauchy--Schwarz. The identical calculation on [s,t] proves PCA9.

## PAA2. Weak limit and intrinsic future increments

Uniform terminal L2 bounds give a simultaneous weak subsequence at
rational times, at T, and in L2(dt dP). Increasing positivity is a
weakly closed convex constraint. The inherited first-order second-
moment increment bound gives stochastic continuity at every fixed
time for the rational limit. Its monotone right-continuous extension
therefore agrees with the rational values and has no deterministic-
time atoms. Monotone rational bracketing extends weak convergence
to every fixed time and identifies the time-space weak limit.

For each fixed interval, phase-segment measurability of its increment
is a closed subspace of L2. The limiting increment retains it.
Rational right approximations, together with cadlag C, give Borel
future-tail functionals simultaneously in the lower endpoint. The
usual right-continuous filtration augmentation does not change the
actual bounded-core martingale identities. These facts pay the
intrinsic/adapted scope used later without a universal process family.

## PAA3. Exact postjump phase measure

The future average F_delta of a bounded continuous phase test is a
bounded pathwise AC time function, with derivative bounded by
2||f||/delta. At fixed delta, integration by parts therefore pairs
the weak L2 clock limits with valid bounded L2 test functions.
The true layer side converges pathwise against this continuous time
function. Only after that passage is delta sent to zero. Right
continuity of the phase makes this limit the POSTjump state even
at an atom of C. This is the necessary payment omitted by a naive
test of weak clock convergence directly against f(t,Z_t).

Thus PCA11 is exact. It does not say the new clock phase measure is
absolutely continuous with respect to the original pressure phase
measure. A continuous limit, if proved, could be a new continuous
clock singular to the original pressure; EAM's finite-density pressure
support obstruction does not rule out that possibility.

## PAA4. The remaining jump energy is real

Inverse uniform levels of a cadlag increasing clock sample each
jump at its poststate. EOS and the common characteristic measure
therefore compare its future kernel to the actual source kernel.
The intrinsic future tail of C-N uses the strictly-after-current-jump
convention. The cadlag square identity retains exactly
sum(Delta C-Delta N)^2, yielding PCA13 with no missing factor.

The intrinsic phase-weighted accepted-jump count P provides a valid
discontinuous representative of the same source measure. Conditional
on the full phase path the category coins are independent, so its
stated Bernoulli conditional-variance formula is exact. Neither this
calibration nor PCA13 identifies C with P.

For a monotone cadlag L2 clock, squared increments along partitions
converge to its jump-square sum and are dominated by C_T^2. Weak lower
semicontinuity gives the displayed sufficient continuity criterion.
PCA9 permits a nonzero limit at that scale. Interchanging the fixed-
ell continuity limit with ell->0 would be an additional theorem, not
a consequence of the current estimates.
