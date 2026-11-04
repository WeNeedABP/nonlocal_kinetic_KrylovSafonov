# Independent audit of common-profile Jensen transfer

Date: 2026-11-04. Auditor: `/root/communication2`.

Audited JMT: `defect_common_profile_jensen_markov_transfer.md`,
exact Git blob **`553d843f0da9aafcdd8c0a2389284d19cfec899f`**.
The complete note was read. The complete CFB input at
`1117cb9c7606cb67a7e2d1c282634a66c776588b` and the complete SOC
input `defect_small_only_common_feedback_criterion.md`, frozen
`c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`, were also read for the
finite-rate realization and communication interfaces.

Verdict: **NO_GAP_FOUND within the stated classical-profile and
finite-rate assumptions.** This is a conditional alternative to a
path-likelihood comparison, not a proof of the new-law drift premise.

## 1. Exactly which marginal law is preserved

The nonconstant remainder has finite total proposal rate. Its
possibly unbounded mark support causes no additional problem: its
operator norm on bounded tests is at most 2B nu(S), and the number
of proposals is finite on every finite horizon. Large proposal
marks are actual finite jumps; no first absolute moment is used.
Evenness pays the finite-annulus drift correction.

Conditional expectation of this remainder on the uncolored current
phase produces a bounded even Borel row with the same deterministic
baseline. The original uncolored forward equation and the explicit
baseline-plus-proposal construction obey the same bounded-operator
variation-of-constants relation. The total-variation Gronwall argument
therefore gives equality of all uncolored one-time marginal measures.
This reasoning uses finite proposal rate essentially and does not
extend an unrestricted rough-row Markov mimicking theorem.

Starting the common construction from the original JOINT (I,Z_0)
law preserves the initial loss and tag probabilities. Its subsequent
row reads only current phase and time. The later tagged one-time
marginals and the full path law are not asserted equal to the old
ones. JMT maintains this distinction throughout.

## 2. Drift Jensen identity and legitimate stopping

For the SAME deterministic classical g, its transport contribution
is already a function of current phase, while its jump contribution
is linear in the row. Thus

\[
 \bar d_g(t,Z_t)=E_Q[d_g(t,\omega)\mid t,Z_t]
\]

under the actual time/phase disintegration. The conditional identity
can be justified first on compact source sets and with symmetric
mark truncations. A bounded locally C2 velocity profile has an
absolutely integrable centered difference at every source: the
near part is controlled by local second derivatives and the full
far part by its global bound. On each source compact this is
uniform. Exhaustion then gives the identity almost everywhere.
The explicitly assumed integrability of the actual total drift
makes its global conditional expectation and Jensen inequality
legitimate. Bounded derivatives alone are not being used to assume
a first velocity moment; in particular the transport term is
handled by the actual drift/localization premise.

Uncolored marginal equality now gives

\[
 E_{P^c}\int_0^T|\bar d_g(t,Z_t)|dt
                         \le E_Q\int_0^T|d_g|dt=D_g.
\]

This is a deterministic-horizon nonnegative budget. At a stopping
time rho on the NEW common law, its stopped integral is bounded by
the new full-horizon integral. No stopped old occupation is equated
to a stopped new one.

After subtracting its accumulated drift, g(t,Z_t) is a true uniformly
integrable martingale on [0,T]: the localized martingale at any
bounded stopping time is dominated in absolute value by
2+int_0^T |bar d_g|dt. Multiplication by the bounded initial tag
sign 1-2I preserves its martingale expectation. Binary linearity
therefore gives the stated opposite-tag loss bound e_0+D_g at
every bounded stopping time. The first-excursion tail estimate
follows from this same stopped bound.

## 3. Energies and receiving integrands

The jump-energy integrand is nonnegative and linear in the row.
Conditional expectation, Tonelli and uncolored marginal preservation
therefore give equality of its entire expected time integral, as
in JMT7. The same reasoning applies to every deterministic
nonnegative row-linear receiving integrand. A deterministic
unweighted absolute-curvature function transfers directly by the
one-time marginal equality.

An integrand explicitly depending on the retained I does not follow
from these statements; JMT correctly rebuilds its fidelity using the
common profile and the common initial tag law instead. Nor is a
second moment of an accumulated source transferred: it would depend
on two-time marginals, which are not preserved here.

## 4. The smooth-clipping option

Convolving the scalar clipping function with a nonnegative smooth
approximate identity produces a [0,1]-valued smooth function with
Lipschitz constant at most one, uniform clipping error C epsilon,
and second derivative bounded by C/epsilon. For a common classical
raw U having the explicitly assumed actual jump formula, its chain
rule gives

\[
 d_{\psi_\varepsilon(U)}
 =\psi_\varepsilon'(U)d_U+
   \int[\psi_\varepsilon(U_+)-\psi_\varepsilon(U)
           -\psi_\varepsilon'(U)(U_+-U)]k\nu(dw).
\]

There is no continuous quadratic-martingale term for such a smooth
profile of the specified pure-jump kinetic phase process. A merely
continuous limiting MRP profile would not justify inserting this
formula automatically; JMT's classical/jump-formula premise is
substantive.

Taylor's bound yields D_g<=D_U+C E_U/epsilon, and the initial loss
increases by at most C epsilon. Optimizing at epsilon of order
sqrt(E_U) proves exactly

\[
                 e_{0,\mathrm{clip}}+D_U+C\sqrt{E_U}.
\]

If E_U=0, the limit epsilon down to zero gives the corresponding
bound without asserting a singular clipping-source transfer. The
energy bound Gamma(psi_epsilon(U))<=Gamma U follows from the same
one-Lipschitz property. Every U budget here belongs to the actual
law being Markovized.

## 5. The communication criterion

SOC's additive common component uses two explicitly selected far
stable marks before a small time s, with total mass c s^(2+2sigma).
Its endpoint map has Jacobian comparable to s^d; the target phase
rectangle has volume comparable to s^(-d), giving the stated
dimension-independent mass exponent. Conditional on the first
potential proposal occurring at a time of order 1/M, this component
is passed through the SAME accept/reject and future Markov kernels.
For bounded M, a fixed short no-proposal interval suffices. These
steps give the common-feedback endpoint overlap
c(1+M)^(-2(1+sigma)) used in JMT6.

For balanced tags that overlap forces any common [0,1] terminal
test to have wrong-label error at least half the common mass.
Combining with the reconstructed e_0+D_g upper bound proves
JMT15. The substitution M<=C r^(-sigma) gives the displayed
r^(2sigma(1+sigma)) lower scale. The close-anchor version follows
from CFB's separately proved first-proposal smoothing estimate.

## Exact remaining premise

The result bypasses a whole-path KL comparison IF the completed
actual law already pays the drift of the common profile. SOC changes
the phase while retaining the old hidden row above its cutoff, so
the old sharp-field drift at the old phase cannot be inserted into
JMT5 or JMT11 at the new phase. Neither uncolored Markov mimicking
nor Jensen repairs that missing source estimate. The theorem and
its closing criterion preserve this obligation explicitly.
