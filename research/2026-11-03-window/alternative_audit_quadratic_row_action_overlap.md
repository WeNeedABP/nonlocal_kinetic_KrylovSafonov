# Independent audit: quadratic row action and same-time overlap

Date: 2026-11-03. Auditor: `/root/alternative_mechanism`.
Verdict: **NO_GAP_FOUND** in the stated deterministic pathwise-action
scope, including its actual-source restart conclusion.

Candidate read in full:
`communication_quadratic_row_action_overlap.md`, blob
`ad1d802c1564d3093962dcb832ca5fdcb73622fd` (QGS).
The quantitative argument below is reconstructed directly; the
comparison to inherited FDG is not used as a proof premise.

## Likelihood and drift

With Y=a0/k and H=Y-1, the fixed positive range of Y gives
int H^2 k<=B/lambda. The compensated integral is square integrable.
The displayed logarithm of its stochastic exponential has the
correct compensator log Y-Y+1. Its compensated logarithm is L2 and
its finite-variation correction is absolutely integrable. Hence
the stochastic exponential is strictly positive and finite, not
merely a possibly vanishing nonnegative local martingale.

For p>1, the exact jump remainder of L^p is
Y^p-1-p(Y-1). On the fixed positive ratio range it is nonnegative
and bounded by a constant times (Y-1)^2. Multiplication by the
exponential of minus its integrated predictable rate leaves a
positive local martingale. The PATHWISE deterministic bound on
that integral gives the localized Lp bound. Uniform integrability
then yields a true likelihood martingale preserving the entire
incoming history distribution. For p=2 the remainder is exactly
(Y-1)^2, giving E_P L_T^2<=exp(B/lambda), with the claimed constant.

The change in the small-mark canonical drift is absolutely
integrable by Cauchy--Schwarz against int |w|^2 nu and the action.
Both k and a0 are even, so its vector integral vanishes. There is
no continuous velocity martingale part before or after the change.
The changed compensator is exactly a0 nu. Bounded exponential
tests with this deterministic characteristic exponent give the
conditional characteristic function of each future increment,
independent of the full past; iteration identifies the additive
stable law. This does not require a new Markov selection or a
strong solution for the original rough row.

Strict equivalence transfers the same pathwise action bound to Q.
The reverse ratio k/a0 has quadratic action A/a0, so the reverse
Lp argument and the stated reverse second moment are also valid.
An expected-action bound alone was not substituted at this step.

## Uniform additive reference component

The full-phase characteristic exponent is the integral of
|eta+r xi|^sigma on the true remaining interval. Compactness on
the normalized frequency sphere gives the displayed coercive
bound when the remaining duration is in [t_*,T_*].

The direct Gaussian-source construction proves more explicitly
the required positive compact component. A sufficiently small
finite even Gaussian jump density lies below half the stable
row at every mark. Conditioning its independent Poisson component
to make exactly two jumps in the separated windows has a uniformly
positive probability. The map from their two vector marks to
(position increment,velocity increment) has absolute determinant
(r_2-r_1)^d. Its singular values stay in a fixed positive compact
range. Its Gaussian density therefore has a uniform positive
lower bound after bounded phase shifts.

The independent residual additive row is even, has a stable upper
bound, and retains a lower floor. Its maximal tail estimate puts
at least half its endpoint mass in one fixed compact ball. The
convolution argument then yields q_i>=m0 on the same chosen phase
ball D, uniformly over incoming compact phases and all admitted
remaining durations. Mixtures over incoming histories and times
preserve this bound. No rough-row endpoint density theorem has
been assumed.

## Transfer back to the original endpoints

Original and additive path laws are equivalent, so their endpoint
laws are equivalent. The additive density is positive everywhere,
and the original endpoint densities are positive almost everywhere.
Conditional Jensen gives exactly

    int q_i^2/p_i <= E_(P_i) L_T^2 <= exp(B/lambda).

For rho_ref=m0 1_D, Cauchy--Schwarz and
1/min(p0,p1)<=1/p0+1/p1 give

    (int rho_ref)^2
       <=2 exp(B/lambda) int_D min(p0,p1).

Thus the claimed original FULL-PHASE common mass is at least
m_ref^2 exp(-B/lambda)/2. The common submeasure may depend on the
two original laws; a fixed pointwise Lebesgue lower bound for all
original laws has not been claimed. Projection and deterministic
terminal-time integration preserve the lower-overlap conclusion.

## Actual restart and limits

All likelihood estimates are conditional on the actual incoming
history, including an actual source POSThistory. The state and
source time are retained. A common terminal calendar time with
remaining durations bounded below is sufficient; the two source
clocks need not agree. The action premise must hold on EACH such
actual remaining future with one deterministic bound. Thus QGS
provides a valid additional-premise synchronization of RTC.

The premise is not structural for arbitrary stable-comparable
increment-even rows: persistent small-mark row differences can
have infinite quadratic action. QGS neither supplies that missing
premise nor proves a favorable original information-current sign.
Its quantitative exponential cost and its restriction to the
pathwise action bound are both material and correctly retained.
