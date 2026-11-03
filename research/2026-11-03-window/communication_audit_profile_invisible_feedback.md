# Independent audit of the finite-annular feedback calibration

Date: 2026-11-03. Auditor: /root/communication.
Verdict: **NO_GAP_FOUND in the stated finite-N, one-color scope.**

Audited in full:
pairing_profile_invisible_feedback_rows.md,
ccbd22e28d23eea62ddd973476c4c33d41fa117f.
The two-frequency annular construction is the frozen PIR note
8141f5ce89603d1734f8eec1b6cdd90e7a02cca1.

## APF1. The actual feedback law is constructed, not assumed

For each fixed N, the depleted additive baseline is strictly positive.
The candidate annular measure has finite total rate. The recursive
acceptance rule uses the continuous incoming position and PREvelocity,
so arbitrary Borel state feedback gives a predictable accepted rate.
Adding that rate to the depleted baseline reproduces the exact row.

Because the accepted rate is even in the jump increment, its finite
annular first moment is zero. Inserting accepted uncompensated finite
jumps therefore leaves the canonical velocity drift zero. This is an
actual full stable-comparable increment-even law in the target's
coefficient class. No infinite-feedback existence or limit is used.

## APF2. The moment identities do not rely on additive independence

The scalar feedback coefficient is constant with respect to the
annular mark integration. It therefore preserves both Fourier
cancellations separately at every state. This proves the generator
identities for U and U squared and the pointwise carré-du-champ identity.

For the focal phase Z=X+(T-t)V, the m=1,2 exponential test has exact
drift minus b_m(t) times itself, with deterministic b_m. Multiplication
by its deterministic integrating factor gives a true bounded-on-the-
finite-horizon complex martingale. Optional sampling gives the stated
conditional moment formulas. In particular, the first two ordinary
moments and the expected bracket are exactly the baseline values,
although the full martingale law and random bracket law need not be.

This is strictly stronger than simply observing that Gamma U is
unchanged pointwise: the closed focal Fourier equations separately
justify equality after integrating over different actual occupations.

## APF3. Every single initial additive forecast pays large expected action

With feedback off until s, the actual velocity at s has the fixed
baseline stable law. The conditional maximal estimate after the
actual history at s uses only the fixed upper row and evenness; its
constant is independent of N. Choosing delta as in PFR15--16 keeps
both signs of the PREvelocity with a positive probability throughout
the following deterministic-time interval.

The jump compensator has no deterministic-time atoms, so replacing
V_t by V_{t-} in that sign-probability estimate is legitimate. The
variance lower bound then gives, for EVERY deterministic reference,
\[
 E|a_t^{(N)}(w)-\bar a(t,w)|^2
 \ge \eta^2H_t(w)^2\operatorname{Var}(\operatorname{sgn}_+V_{t-}).
\]
Tonelli and the annular L2 lower bound give PFR19 with the displayed
constant. This argument optimizes over the whole time/mark reference
profile; no regularity of that profile is silently imposed.

The incoming information in this example is deterministic. Independent
initial randomization cannot reduce the variance bound. A reference
allowed to know the realized future feedback is outside the stated
incoming-known class. Later restarts are expressly left open.

## APF4. Scope of the conclusion

The result rules out a universal upper bound on even the best single
incoming-known additive forecast action from these fixed-profile
fidelity and receiving-energy data alone. It does so using actual
finite-annular STATE feedback, not merely an unrelated adapted
control or an infinite-activity existence assertion.

It is not a normalized two-anchor example, an endpoint-overlap
counterexample, or a counterexample to the target. Profile-sensitive
generator cancellation and comparisons restarted at later genuine
histories remain possible. These qualifications are necessary and
are retained in the audited statement.

