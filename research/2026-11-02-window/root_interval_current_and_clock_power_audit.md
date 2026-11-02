# All-gap current distributions and conditional clock power: root audit

Date: 2026-11-02. Auditor: /root.
Status: NO_GAP_FOUND in the stated bounded-jump/moment scopes.
Neither result gives the nonlinear entropy receiving test.

Complete sources reconstructed:

- RID `current_age_rank_interval_distribution.md`,
  `5a5b1552a550c781e3724bd8132adc4262c9bd80`.
- CCP `rank_conditional_pressure_clock_power.md`,
  `696ff621b8c548e45dabe3e0ce880140ca53251b`.

The complete WSC proof was reread, including conditional moment
and dyadic cone estimates; the independent RID audit
`fd45fe9c911f4a68e7353bc195164869ac0acefc` was also read in full.

## 1. A canonical all-gap distribution

For one fixed physical Gaussian observation, the rank derivative is
rho_e(V-u_e). Conditioning at the observed rank therefore identifies
the integrated tagged covariance current with E integral T phi dR_e,
with exactly the one rho_e factor in RID3. At fixed age parameter,
the actual count tag has finite variation and sufficient moments.
Integration by parts moves all rank derivatives onto its test
primitive and this true tag variation. Uniform rank convergence and
count moment bounds pass those terms, including both temporal faces
and the actual source jumps. No BV limit for the unobserved rank is
used.

Subtracting the same primitive identity at the frozen birth rank
gives the oriented interval formula. Its rank derivative is
delta_birth-delta_receiver. For exponential ages, the current equals
the time derivative of the signed interval measure plus 1/h times
that measure, with its explicitly displayed terminal face. Extending
the interval measure by zero creates a terminal distributional delta;
RID7's separate face cancels it with the correct sign.

## 2. Endpoint bounds and signed cancellation

The rank endpoint difference is bounded by the conditional partner
probability of an order reversal. For its p-th power, p independent
partners give p initial cones. On each bin of the maximum future
velocity increment, a reversal requires initial separation at most
C a(1+|v'|+2^j). The fixed USP10 weighted linear-density condition
integrates each cone at cost C L a 2^j. All partner initial states
remain independent conditional on the actual first source history.

The future increment event is handled by its uniform conditional tail
AFTER conditioning on all these initial states; it is not assumed
independent of them. Arbitrarily high bounded-jump moment tails pay
the dyadic j sum without losing the a^p power. For the whole source,
the weighted spatial Frostman bound gives a^eta instead, with the
explicit incoming moment and buffer requirements. This proves the
interval-measure norm bounds, not a total-variation bound for the
current distribution itself.

The source rank derivative at positive q gives the first-order
primitive response phi w/q. The endpoint Lp bound pays uniform
integrability. A predictable source selection preserves the true even
mark law, so that leading signed coefficient cancels. Stopping each
age primitive at T-tau makes the Abel formula retain the actual
terminal face. Exponential and logarithmic age integration then
give the all-gap cancellation against each fixed smooth test.

For the whole constant source, differentiating the interval field
gives its exact cumulative defect bar a r-integral_0^r a. Its small
L1 norm and finite spatial variation do not bound the entropy of a.
This limitation is already visible at the level of arbitrary density
sequences and is correctly retained.

## 3. Arbitrary first-path stopping times in the clock estimate

CCP improves WSC's scope by using its proof before source compensation.
At a stopping time S reading only the first path and legal first
markings, the independent partners have exactly their deterministic
entrance laws mu_S conditional on the first history. S is also a
stopping time in the joint filtration. The bounded-jump conditional
moment estimates therefore remain valid after all current partner
histories are specified.

Replicate partners, condition on all histories, and use the same
future-bin Cauchy--Schwarz bound as WSC. The initial cone integral
is now at most C h^eta B^(1+eta)2^(j eta), with B=1+|V_S|.
The third-weighted spatial shell sum pays each partner, independently
of p. The arbitrarily high future-tail exponent pays the remaining
j sum. This establishes the conditional moment estimate in CCP2.

Stopping the first velocity at a bounded band removes its high moment
factor. Deterministic-time increments of the stopped clock then have
moments of every integer order with exponent eta p. Kolmogorov and
countable exhaustion give pathwise local Holder exponents below eta
for the original continuous clock. No unweighted crossing count or
time density is inferred.

## 4. Full-pressure energy, with no source-overlap hypothesis

Inverse levels of the first conditional clock are permissible
first-filtration stopping rules. Integrating CCP2 at p=1 over those
levels proves the two-time clock-energy estimate. The remaining
factor E integral (1+|V|)^(1+eta)dA is finite by PWM's pressure-label
moment estimate in the H6 scope. This is why the conclusion does not
need GCD's separate source-phase absolute-continuity premise.

A pair of clock times at distance <=h belongs to a sliding interval
of length h for at most h units of its starting point. Symmetry and
the absence of diagonal atoms give the stated O(h^(1+eta)) integrated
square increment. Its fractional time-difference consequence has
order s<(1+eta)/2 for the primitive clock. Singular continuous clocks
are compatible with that statement.

## 5. Remaining use condition

RID supplies the actual all-gap current as a distribution, and CCP
supplies new time regularity and energy of the positive weighted
clock. Neither estimate controls a spatial derivative of the actual
conditional source ratio. Using them together with RTP's time
projection still requires a justified nonlinear pairing; it is not
obtained by substituting a varying rough test into RID's fixed-test
identity or dividing CCP's clock by the velocity gap.
