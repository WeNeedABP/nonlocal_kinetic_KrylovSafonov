# Independent audit of the single-hinge first-exit forecast reduction

Date: 19 November 2026 UTC. Auditor: `/root/receiving`.

Source: `../notes/native_single_hinge_first_exit_forecast_source.md`,
SHF32 version 1, exact Git blob
`e2c12a59e6c07b3407c1b06bbd38066a7c866f74`.

Verdict: **NO_GAP_FOUND** in the actual-law construction and the
conditional closure stated there. The complete SHF32 source was read.
The complete FCF32, ZDH32 and GND32 sources were also read at the
exact versions cited by SHF. The auditor previously independently
checked the FCF source/decoder and ZDH source/capacity interfaces.
This audit does not assert the still-open scalar gate SHF13.

## 1. The source and stopping record are the same actual objects

The original bounded hinges are smooth at a fixed classical stage,
globally between zero and one, mutually disjoint, and use the exact
original source schedule. Their initial own-label deficits vanish
in the stated first limit. A fixed positive height-loss threshold
therefore permits the actual first hitting stop. A bad birth can
instead be charged directly to its initial deficit divided by the
threshold, as the source states.

The source-box stop and height stop are both recorded on the actual
path. The predictable process `1_(t<=tau)` is left continuous and
includes the stopping jump. All source formulas use that record and
the original full receiving values. The physical row continues as
the same deterministic forecast function after either stop. The
flags and labels affect the conditional statistics used to select
the common row, but are not arguments read by an individual path's
physical coefficient.

## 2. One scalar source test has a genuinely causal optimum

For a frozen history the scalar source debt is exactly one half of
`B-int q A`. Maximizing the one curvature integral gives
`m int A+r int |A|`, with the same pointwise sign choice regardless
of B or the sign of the final net debt. Taking its positive part
after all time and forecast integration proves SHF5. The original
reserve and the complete complementary-mark action in SHF6 have
the correct signs and are not replaced by an old-law estimate.

The smoothed sign in SHF7 depends only on the current marginal's
conditional curvature. Thus the whole-history noncausality that
required GND's vector fixed point is absent here. On a fixed annulus
the minimum of r0 is positive and the smoothed-sign map is Lipschitz.
The weighted conditional-Radon--Nikodym estimate consequently gives
TV-Lipschitz accepted proposal measures, including the change of the
full conservative forecast marginal.

The constant-ell baseline can be augmented by the label and honest
stop flag. Its future hitting record is a Borel function of the
same baseline path; the live flag, time and physical state suffice
for the augmented Markov transition. Under a coupling, agreeing
paths have agreeing flags. No weak-continuity assertion for a
hitting-time functional is required. Finite-proposal renewal/Picard
therefore supplies the actual causal law with the same conservative
forecast row after exits.

The scalar smoothing error is exactly bounded by
`(r eps/2) int dt rho_t int_C r0 nu`. Since the conservative mass
is one, SHF8 follows with H and the finite full integral of r0.
There is no hidden factor equal to the controlled jump count.

## 3. Net source pays the total height-exit probability

Stopped Dynkin gives

    E(1-H_I at the stopped endpoint)
      =beta_j+s_j E(H wedge tau)+x(q_M,M).

This is an equality before bounding the net positive part and
regularization error. Every stopped value is in [0,1]. On a
height exit before or coincident with the source-box exit, its
deficit is at least eta_h. Source-box exits occurring first have
nonnegative deficit and can be dropped in this lower bound. This
proves SHF10 with the sum of both tags' loss probabilities; no
separate label source constraint is necessary.

If one jump triggers both stops, its actual receiver is used and
it belongs to the height-exit event. If the source box is left
first, the subsequent height behavior is irrelevant and the box
probability is paid separately. An unstopped terminal fidelity
bound would not justify this history conclusion; the actual first
height stop is precisely the additional ingredient that does so.

## 4. Full bad-receiver compensation includes the actual exit jump

Before the stop the own hinge is strictly above `1-eta_h`. Every
physical jump to a receiver at or below that level is therefore
the first height-exit jump. There can be at most one such jump
while the predictable alive indicator is one. Continuous height
exits are included in the exit event but add no jump count.

For each symmetric finite annulus the marked jump compensation
formula gives the displayed bad-receiver intensity in SHF11.
Its integrand is evaluated at the original pre-jump source and the
true receiving velocity at the same time and position. The left
continuous alive indicator includes the stopping jump, including
a simultaneous source-box exit. Increasing the annuli and using
monotone convergence retains every small and outer mark. The full
pathwise count stays at most one, so its expected compensator is
bounded by the actual height-exit probability. No finite-variation
assumption on the stable path is used.

## 5. The ordinary-time spatial decoder and the conservative-law comparison

For bounded source velocities and a separated bounded receiving
velocity ball, the full stable lower bound gives one uniform positive
receiving density. Integrating SHF11 over that ball gives the claimed
bound on the sum of the two original spatial occupations weighted
by their bad-receiver volumes.

At every true receiver at least one hinge is zero, hence is below
the strictly positive threshold. Thus the two bad-receiver volumes
sum to at least the receiving-ball volume. Integrating against the
common part of the two time-retaining original-position measures
proves SHF12 exactly. It introduces no proxy center, changed
profile, asynchronous time, or missing receiving velocity.

The conservative physical row is still common and forecast-only,
so NDF/FCF provides a positive common spatial occupation on the
chosen positive-time interval. Choose the source velocity cutoff
after that lower bound. Removing velocity tails costs the uniform
upper-row tail bound; removing dead records costs at most H times
the total actual height- and box-exit probabilities. The latter
height loss is already paid by SHF10, and the true growing-box loss
vanishes first in j. Small L_j would therefore force the same
occupation to have both positive and vanishing common mass.

The stated limiting order makes the initial deficit, regularizer
and source-box terms vanish first in j and the original source
term vanish with alpha. The only additional requirement is precisely
SHF13 for this own constructed history. The source correctly leaves
that requirement unproved and does not infer it from the frozen
countercalibrations or from a different law's capacity.
