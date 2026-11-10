# Scoped reconstruction: fast ground state and its full jump bracket

Date: 2026-11-10 UTC. Reviewer: /root.

CANDIDATE_VERSION: notes/fast_student_ground_state_native_transfer_and_jump_moments.md, Git blob fae39520f1f63fe17a4e092914784ccfa9e8b9be.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

The reviewer proposed using only a lower bound for the potential and has
independently reconstructed the author's complete proof, including its new
Lyapunov and receiving-trace arguments. This is a written mathematical
review, not formal verification.

## 1. Potential, path density and conservativity

For h(v)=epsilon*c_m*<v>^(-M), the negative part of the centered generator
is bounded by C_M h(v). Splitting at rho=(1+M)^(-1) gives the announced
C_M <= C Lambda (1+M)^sigma: the short part is bounded by
(1+M)^2 rho^(2-sigma) h, and the remaining possible loss by rho^(-sigma) h.
No upper bound on L_q h/h is needed. The potential is locally bounded
because h stays positive on bounded velocity sets and its centered
generator is bounded absolutely.

The original conservative cadlag path has bounded velocity on each compact
time interval. Hence its potential integral is pathwise finite. The
localized product rule makes

    h(V_t)/h(V_0) * exp(-integral Vpotential)

a local martingale. Its deterministic upper bound on each fixed horizon,
for each fixed initial phase, makes it a true martingale. The resulting
finite-horizon laws are consistent, conservative and have the stated
multiplicative strong Markov property. There is no explosion inference
from a falsely bounded transformed rate.

At product birth, reweighting r0 by h/a0 cancels the initial h exactly.
The full tagged path density becomes h(V_end)/a0 times the exponential.
This is bounded above by B_H. The initial color masses and spatial moments
are unchanged, because the same normalized receiver is used for both
colors and all birth fibers. The path observable, actual true exit, and
native profile are unchanged; only their law is changed.

The true product channel h(v)r(y) becomes a_* r_h(y), a constant reset.
The compensated small-mark drift is finite and uniformly bounded for
fixed M, since the ratio minus one is O_M(|w|). Large incoming velocities
can have unbounded large-jump intensity. The note retains this fact.

## 2. Receiving trace with integrable cutoff counts

The complete OPRT source a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547 was read
in full for this audit. Its upper bound on the cutoff rate is used to
dominate the number of cutoff jumps, make each cutoff receiving measure
finite, and transfer the incoming dt dP equality through compensation.
Finite expected cutoff counts suffice for all three uses:

- bounded future-average errors are dominated by that integrable count;
- the weighted sum of finite receiving measures still defines a common
  Borel future trace;
- an incoming zero function remains zero after multiplication by the
  nonnegative intensity, which is finite almost everywhere and integrable.

The reverse-martingale regularization and jump-square inequality do not
use a uniform row bound. On the changed law the expected cutoff count is
at most B_H times the original expectation. This proves the necessary
integrability without identifying old and new receiving posteriors.

Testing the new ordinary posterior by the old decoder gives risk at most
B_H times the old risk. Rebuilding the trace under the new common family
then gives its own receiving energy. The strict future buffer remains
essential. FGT16 is not an assertion about the old trace under a new prior.

## 3. Arbitrary fixed endpoint moments and color flux

The endpoint factor h must be retained when estimating moments. For
P<=M, <v>^P h(v) is bounded, giving FGT17 even at bounded stopping ages.
This is stronger than merely applying the unweighted path-density bound.
Its constants depend on fixed M and H; there is no uniform claim as
M increases or a velocity scale shrinks.

The constant product receiver gives the exact conditional-variance
decomposition at fixed (birth,age,x). Its ordinary spatial posterior
beta is the correct projection of the new posterior. The receiving
refit remains nonnegative, yielding FGT18. Cauchy--Schwarz against the
integrable second moment gives FGT19, and spatial testing of the actual
generator gives FGT20. These identities do not differentiate beta or
renormalize its common rough velocity field.

## 4. Most fragile estimate: full-tail Lyapunov drift

For P>0 and M>max(d+sigma,d+P), put Phi=<v>^P.

The lower estimate on L_q h keeps the gain from marks landing in a fixed
receiving ball when |v| is large. All possible losses are at most C h.
Thus L_q h >= c <v>^(-d-sigma) - C h.

For h Phi proportional to <v>^(-N), N=M-P>d, the short region
|w|<=|v|/2 contributes C |v|^(-N-sigma); in the complementary region
the gains are bounded by C |v|^(-d-sigma) times its finite integral.
The losses have the same or smaller size. Since N>d, this proves the
absolute centered estimate in FGT22, without differentiating q.

Consequently the transformed generator satisfies

    A^h Phi <= C <v>^(M-d-sigma) + C <v>^P
                  - c <v>^(M-d-sigma+P)
             <= C' - c' <v>^(M-d-sigma+P).

Both positive powers are strictly lower than the negative one. The
condition M>d+P is necessary for this particular proof and is retained.

Dynkin localization includes the true exit overshoot, whose P-moment
is finite from bounded incoming velocity; alternatively FGT17 controls
the bounded exit stopping age. The nonnegative Lyapunov terminal term
can be discarded. Conservativity and Fatou then give FGT24. The bound
is C(pH+initial P-moment), with a generator constant independent of H.

For P=2 and M>d+2, the full quadratic jump rate is bounded by
C <v>^(M-d-sigma+2). The short-mark ratio is bounded on
|w|<=|v|/2. For the remaining marks, |w|^(2-d-sigma) is bounded by
C |v|^(2-d-sigma) when d+sigma>=2; otherwise its additional receiving
moment is finite under h. Both cases are explicitly required. This
checks all arbitrarily large receivers, including d=1, sigma<1.

FGT24 therefore pays the integrated full quadratic jump bracket. It
does not assert a uniformly bounded instantaneous rate or instantaneous
expectation of that rate. The full compensated velocity martingale is
L2 on this cohort. The large-mark compensation contributes its genuine
first-moment drift, integrable by the same quadratic-rate estimate, and
the source does not discard it.

## 5. Source records and limitations

For the killed original next-source law, the operator is A-J_h. The
stopping density gives the old source measure as a_eta times the new
surviving spatial measure weighted by exp(integral Vpotential). The
potential lower bound gives exactly the one-sided comparison FGT27.
A reverse structural comparison would require an upper bound that is
absent. Over several reset legs the normalizations cancel after the
first leg, as claimed; the final physical cap remains separate.

The theorem supplies a new auxiliary law with native errors, constant
resets, high endpoint moments, and an integrated full jump bracket.
It does not supply a lower bound on conditional spatial velocity
covariance, a uniform spatial occupation estimate, strong convergence
of arbitrary decoders under rapid resets, or the target theorem.
The natural-source GSR audit does not cover these faster-weight bytes;
the present reconstruction is the additional review.
