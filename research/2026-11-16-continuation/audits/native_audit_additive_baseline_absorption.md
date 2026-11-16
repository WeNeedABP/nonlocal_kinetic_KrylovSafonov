# Audit of additive baseline absorption and its contrast threshold

Date: 2026-11-16 UTC. Reviewer: `/root/native_current`.

**CANDIDATE_VERSION:** ABA26 v1,
`../notes/fourier_additive_baseline_absorption_and_uniform_contrast_threshold.md`,
Git blob `bc7e0518ac781e010a4f66a3f087f9e8d03de2c5`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate-worker mathematical
reconstruction. The author sent the frozen candidate and identified
the common-convolution interface. This reviewer did not derive the
candidate. The review is not blinded, external certification or
formal verification. No numerical test is used.

**VERDICT:** CHECKED / NO_GAP_FOUND in the new convolution refinement,
the additive-baseline martingale-problem extension, and the positive-word
transfer interface. The inherited SH/TR block proof and RFC/ASC word
estimates remain separately recorded inputs, not newly certified in
all their historical dependencies by this audit.

## 1. Sources inspected and exact scope

The complete ABA candidate, current SH proof, complete TR source and
its matching `time_reference_audit.md` were read. SH2's stable-core
weighted derivative, maximal coupling and scaling calculation were
reconstructed from the source; its matching independent-audit sections
were also checked. The complete FMP theorem and its root audit were
read. The RFC26 exact theorem, positive-word definition and full-clock
interface were inspected, and the complete ASC candidate was read to
check the transferred output and its scope.

The audited frozen SH proof is `4962c5331f142199a498714e2e0ec9a2bd78e2bb`;
TR is `f84bd652d6ade644085a820c72e7f5bca33668a9`, with matching audit
`6f247f8b957a43fa22f8c14b8829443b492f9c09`. FMP v1 is
`f61c863c3375a4b1fafcf8c65dceda872340ddc6`, with root audit
`0b02deaf61f031ad5797c7af79dff6864a9435e5`. RFC26 v1 is
`5d6b0db80435203876afb7475a595f3931a4049e`; ASC v1 is
`69e6c650373a7f96b9e9c9099ba725d76e452b5a`.

Theorem A concerns arbitrary measurable base dependence close in
pointwise amplitude to ONE deterministic time/mark additive row.
Theorem B additionally requires the explicit bounded Fourier-measure
representation. Neither assumption is inferred from the target's
general ellipticity condition.

## 2. Common convolution removes the upper bound from the free coupling

For any coupling of mu_1,mu_2, adding one independent random vector
R to both endpoints preserves a translation-invariant cost exactly.
Its two marginals are mu_1*rho and mu_2*rho. Infimizing gives ABA5.
There is no convolution-density derivative or moment on R in this
argument.

After normalizing the stable lower bound to one,

    a-epsilon=(1-epsilon)+(a-1)

is a sum of two nonnegative even deterministic jump intensities.
Independent Poisson measures, with the usual compensated small-mark
limits, realize their sum as the kinetic additive baseline. The
phase endpoint noise adds linearly because X is the integral of V.
The deterministic initial transport is included once. The law of
the remainder is the same for both starting states at the same
absolute time and duration, even though its intensity is merely
Borel in physical time.

The stable-core estimate SH2.4 applies uniformly for its coefficient
1-epsilon in [1/2,1]. Its weighted maximal coupling uses a normalized
translation of Euclidean size at most C A^(-1/sigma), then restores
the cost factor tau^(gamma/sigma). It therefore gives precisely
C A^((gamma-1)/sigma) r^gamma. Adding the common independent
remainder cannot increase this cost. This proves ABA9 without any
dependence on A_*/a_*.

The coupling need not be coadapted. The stated path lifting uses
conditional full marginal paths and retains their original laws.
SH/TR's subsequent proof uses each marginal's own exit, so the
candidate does not silently introduce a joint optional-stopping
property.

## 3. Residual contraction, localization and null sets

For the classical comparison cutoff ABA10, q-b lies in [0,2epsilon]
and is even. Its finite residual proposal construction is exactly
TR's. Sharing all additive-baseline noise leaves only that accepted
residual sum in the actual/free velocity difference. The large-mark
count and small-mark martingale estimates depend on the residual
upper intensity 2epsilon, without involving the additive remainder's
upper bound. The position difference is its time integral. These
facts give ABA11 with the displayed exponent q0.

Thus the two terms in ABA12 can be made at most 1/4 by first fixing
A and then epsilon_*, with neither choice depending on A_*/a_*.
The reference-ratio dependence remains permitted in marginal exit,
Lyapunov and localization constants. These affect the final Holder
constant and the small starting-distance threshold, not the already
established uniform endpoint contraction.

The a.e.-equation interface remains TR3's last PROPOSED jump
argument. Conditional on the finite proposal configuration, the
baseline increments after the last proposal are independent of the
post-proposal state. Their full-phase law has a density because it
is the convolution of a smooth stable-core density and the common
additive-remainder law. Positive deterministic elapsed time therefore
gives qualitative endpoint and occupation absolute continuity.
This fact does not require a bound uniform in the last proposal time
or in the physical cutoff.

The small-mark test error is C epsilon ||D_v^2 G|| delta^(2-sigma),
and is removed only after fixing the classical function. All tails
and essential-norm conventions remain those in TR. Theorem A is
therefore a valid quantitative refinement of TR's already established
regime; it is not a new unrestricted-contrast theorem.

## 4. Additive-baseline existence and the exact frequency resolvent

The Fourier cutoffs ABA13 are distinct from the classical comparison
cutoffs ABA10. The candidate correctly uses additive small marks
with row a and finite outer proposals with upper rate A_*+e.
State continuity of every compact-test generator follows from the
finite Fourier measure and the integrable centered-second-difference
majorant. Time continuity is unnecessary: in the limiting generator
integral the physical time is held fixed while phase states converge.

The stopped velocity bound with upper constant A_*+e yields the
same tightness and compact-containment arguments as FMP. The uniform
compact-test cutoff error removes only the perturbation below delta.
Thus the additive extension has the same existence interface as
FMP, including full activity and no first moment of the large tail.

For a fixed terminal frequency, psi_a(r,eta_r) is Borel and integrable
in r. The factor exp[-J_a(r,t)] is absolutely continuous, with
derivative psi_a(r,eta_r) times itself. This scalar derivative cancels
the deterministic additive symbol. The usual kinetic derivative of
the phase exponential cancels transport. A deterministic absolutely
continuous scalar is allowed in the localized martingale identity
by ordinary integration by parts. The combined-operator localization
from FMP still avoids separate integration of an unbounded velocity
factor.

After cancellation, the outgoing perturbation symbol is still
1-cos(eta_r.w). It is not multiplied by a. Its mark integral is
|eta_r|^sigma, and the lower symbol bound gives

    int_0^t exp[-J_a(r,t)] |eta_r|^sigma dr
      <= a_*^(-1) int_0^t exp[-J_a(r,t)] psi_a(r,eta_r)dr
      = a_*^(-1)(1-exp[-J_a(0,t)]).

This establishes the operator norm in ABA18 and the exact remainder
M(e/a_*)^(K+1). The strict reserve e/a_*<1 supplies one-time
uniqueness; FMP's deterministic-time reweighting then supplies path-law
uniqueness and its Borel strong Markov family. No new upper-bound
dependence enters this contraction.

## 5. Positive-word transfer and the remaining scope

At each finite physical frequency word, changing the deterministic
baseline changes only the damping on its free intervals. The
interaction times, actual physical marks, outgoing cosine factor,
signed labels and subprobability routing are the same. Interval by
interval, the lower symbol inequality bounds the new damping by
the constant-a_* damping. After absolute values all factors are
nonnegative, so Tonelli gives ABA20 before any column integration.

Consequently an upper estimate already proved for those positive
constant-baseline word weights transfers unchanged to the additive
case. This includes the stated FMR nonconcentration, RFC spatial
columns and ASC affine-shear columns, at their original separate
smallness thresholds. Theorem B does not infer a full-phase density
from these projected columns, and does not infer the Fourier
representation from a pointwise perturbation bound.

The full-activity law has been identified before the word estimates
are used. This avoids interpreting a formal positive majorant as an
unproved physical process. A state-dependent reference cannot be
absorbed by this argument: it is neither one independent convolution
factor nor a scalar Fourier multiplier. The general target remains
open.

No revision was requested for the frozen ABA26 v1 at this audit's
stated interface scope.
