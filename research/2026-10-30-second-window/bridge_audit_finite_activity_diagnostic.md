# Independent audit: the finite-activity contraction diagnostic

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Frozen source: `clock_finite_activity_contraction_diagnostic.md`, git
blob `fd2db7c3d348d532e9f8024ff275f9184d8312c1` (FAD).
Status: **NO GAP FOUND in the actual finite-activity construction and
its stated exclusion from the target.**

## 1. The carrier and source belong to an actual process

The compound Poisson process with independent centered Gaussian velocity
marks is an actual kinetic law with X'=V. Before its first jump it
stays at (0,0). The first-jump density is lambda exp(-lambda t), and
the first accepted birth has weight 1/2. Consequently the asserted
positive receiving source on the interior time band times {x=0} is
exactly

    (lambda/2) P(1<|w|<2) integral_a^b exp(-lambda t)dt.

The acceptance condition is a legitimate predictable incoming-state
condition followed by endpoint acceptance. The outgoing velocity is
bounded and separated from zero. Later zero velocity partial sums
have probability zero; conditional on a previously accepted bounded
first mark, adding any later independent Gaussian still has a continuous
law. Countably many partial sums suffice. Thus every postbirth affine
position segment has nonzero slope almost surely and its zero set has
zero time measure. Finitely many jump times also have zero time measure.
Every path counted by the recent population has had a birth, proving
N_h(E)=0 for all h>0.

## 2. Quantitative recent concentration and old-mass estimate

For t in a smaller interior time band, the event with first jump at
r=t-lag, lag in [h,2h], mark in (1,2), and no later jump has probability
lambda exp(-lambda t) dr times the Gaussian mark probability. It lies
in h<=X_t<=4h. The normalized discounted cohort weight is
(2h)^-1 exp(-lag/h). Integration gives a positive constant lower bound
for N_h(A_h), independent of small h.

For the old law, conditional on every jump time, the marks remain
independent standard Gaussians: the whole weight G_t=2-2^-N_t depends
only on the count. Its position variance is sum_j(t-t_j)^2, at least
(t-t_1)^2 when a jump exists. The centered Gaussian interval bound gives
C min(1,h/(t-t_1)); the no-jump atom at zero is outside A_h. Integrating
the first-jump density and using G_t<=2 gives

    mu_t([h,4h])<=C integral_0^t min(1,h/(t-r))dr
                <=C h[1+log(T/h)].

Integrating the fixed interior band preserves this estimate. No terminal
regularity theorem or lower stable estimate is used.

Any fixed normalized velocity observation leaves these base masses
unchanged. The entropy log-sum inequality on A_h gives the lower bound
N_h(A_h) log[N_h(A_h)/mu(A_h)]. On its complement the raw logarithmic
perspective is bounded below by -mu/e. The total old mass is bounded.
For small h this yields precisely

    D_h>=c_0 log(1/[h(1+log(T/h))])-C.

The bound is valid whether the exact-base entropy is finite or +infinity;
the usual positive spatial observations may be removed in the stated
order. Canonical normalization changes it by bounded mass terms.

## 3. What the example tests

Every event can be assigned q=1 and the ordinary Gaussian bridge. The
expected total clock length is finite. The fixed rational velocity
kernel has bounded log score, bounded relative Hessian and polynomial
moderation; all corresponding endpoint moments are finite. With every
event as the finite A channel, the source/death identities and actual
Doob future-remainder bounds retain their usual form. Physical time
between the finitely many events is explicitly kept, so no invalid
infinite-clock inverse is invoked.

Thus the upper-activity, rational-score and finite-channel ingredients
can hold simultaneously with an actual positive singular source and
recent escape. The logarithmic balance has its corresponding divergent
current gate. The example legitimately excludes a proof of strict
contraction based solely on those ingredients. It is consistent with
ZTD's exact critical coefficient.

The jump measure has finite total mass and no stable lower small-mark
intensity. It fails the original problem's hypotheses. The result is
only a diagnostic for the next proof step: a proposed strict gain must
use an additional property which excludes this law, such as an essential
quantitative consequence of the target's nonlocal lower ellipticity.
It supplies neither a counterexample nor a proof for the target.

## 4. Final strengthening: fixed-age physical current blowup

The final source adds FAD2b to the quantitatively audited predecessor
`5e7ee35f3a0b303d41a81c46001b3cb5530dc201`. Its stronger fixed-h
conclusion is valid. At exact position observation the recent-to-old
ratio r_h is bounded by 1/h and is zero on E. The rationally observed
receiving source satisfies S_R<=C_R m_R and has positive mass L on E.

Under the old measure, adding independent position Gaussian noise makes
r_(h,e) the conditional expectation of r_h at the noisy observation.
The vanishing-noise approximation for bounded functions follows by
approximating r_h in L1(m_R) by bounded continuous functions. Source
domination transfers this convergence in probability to the lift of
S_R through the same observation. Thus r_(h,e) tends to zero there.
For fixed truncation level M, max(log r_(h,e),-M) tends in source L1
to -M and is bounded above by max(log(1/h),-M). Consequently

    limsup integral S_(R,e) log r_(h,e)<=-M L,

for every M, and the untruncated receiving logarithm tends to minus
infinity at each fixed h>0. The corrected maximum in the upper bound
also covers h>1 literally. No age/noise limit interchange is used.

Every other term in the exact physical logarithmic balance is uniformly
bounded in e at fixed h. For the entropies, r<=1/h and
n log r>=-m/euler bound both signs. For the finite Gaussian collision,
relative rational-kernel moderation gives |c_f|<=C_R f_R. Hence the
recent collision term is bounded by C_R integral n(1+|log r|), and
the old collision term by C_R integral n. The same moderation gives
S_all,R<=C_R m_R, so its r-weighted contribution is bounded. All unit
source/death masses and time-endpoint masses are finite.

ZTD10 contains the receiving logarithm with coefficient -1/h. Thus its
divergence to minus infinity forces the physical current integral to
plus infinity as e decreases, already for each fixed h. RAC's actual
fixed-terminal strip remains bounded uniformly in e at fixed h and
epsilon. Therefore this finite-activity law specifically violates the
proposed uniform RAC25 diagonal comparison while satisfying the paid
upper-activity strip estimates. Its lack of stable lower small-jump
intensity remains essential: this is not a counterexample to the
original target.
