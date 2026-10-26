# Review of the additive crossing sampler

CANDIDATE_VERSION: `fixed_window_additive_crossing_20261026.md`, Git blob
`353c00d074207104a0c98cd6889cec545b47fb1b`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate written review by
`/root/fresh_target_attack`, requested by the parent on 26 October 2026.
The reviewer read the entire frozen candidate and the complete cited
`fixed_window_proximity_20261026.md`, blob
`93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`. The reviewer did not participate
in the sampler's derivation. The parent communicated that its own reading
had found no obvious gap; this review independently reconstructed the
coarea map, the two label estimates, and the conditional finite-clock law.
This is a mathematical LLM review, not formal verification.

SCOPE_CHECKED_AND_NOT_CHECKED: All statements ACF1--ACF5, including the
finite-total-rate extension and the actual source/probe law distinction.
FWP's role was checked at its stated interface: a common fixed observation
window with uniformly bounded source speeds and proximity on one event.
The full OCG preparation, its entropy proof, and a full target PDE
localization/oscillation theorem were not independently reaudited here.
ACF states the source gap and energy budgets as explicit hypotheses;
this review does not silently derive them from a different stopped law.

VERDICT: **NO_GAP_FOUND** in the stated additive and bounded-total-residual
scope.

ISSUES: No repair required for the frozen candidate. The qualifications
listed below are scope boundaries already retained by the candidate,
not unproved steps in ACF4.6 or ACF5.2.

## 1. Coarea reconstructed

For a positive receiving mark, the functions

\[
 A_i(t)=\int_a^t(u+Z_s)\,ds-X_i(t)
\]

are absolutely continuous with derivatives in `[c,C]`. Thus each is
strictly increasing and bi-Lipschitz. For all admitted launch times,

\[
 \tau=A_1^{-1}\circ A_0(r),\qquad
 \tau'(r)=\frac{u+Z_r-V_0(r)}{u+Z_\tau-V_1(\tau)}
 \in[c/C,C/c]
\]

almost everywhere. The derivative statement uses only the primitives,
so cadlag jumps in either velocity field do not invalidate it. The source
paths' constant continuation after their stop remains absolutely
continuous and has derivative zero there, preserving these bounds.

If `0<=X_1(r)-X_0(r)<=l`, then
`A_1(r)<=A_0(r)<=A_1(r+l/c)`, which proves the crossing delay bound.
The negative receiving interval follows by changing the sign of both
primitives exactly as stated. Although orientation is selected from the
launch state, for each fixed sign and fixed `u` it only restricts the
admitted measurable launch set. The map remains the restriction of one
bi-Lipschitz increasing map. Consequently the Jacobian bound applies to
arbitrary further success/stop restrictions.

In particular, countably many jump times of a fixed path have null
preimage in the launch clock. This is consistent with using cadlag versus
predictable source velocities in time-integrated energy identities.

The use of `u+Z_r` at launch is essential. Replacing it by `u` and using
increments `Z_t-Z_r` would change the map to a different launch-dependent
field; the asserted derivative formula would then no longer follow.

## 2. The additive realization and stops

The entire additive field is independent of both source paths. Enlarging
the probe filtration by the complete source realization therefore does
not change the independent increments of `Z` after the randomly selected
launch time. Conditional on the launch clock, mark, and additive history
through launch, the probe has exactly the original additive generator.
The orientation choice and the guard `|Z_r|<=e` are measurable at launch.

The first intersection with the continuously moving target, the fixed
delay cap, the source stop, and the probe's own exit are stopping times
in this enlarged filtration. The candidate does not condition the
martingale identity on the future event `sup_J|Z|<=e`; that event is used
only for a later geometric lower bound.

The large-jump rate above a multiple of `e` is `O(Lambda e^{-sigma})`.
The complementary compensated martingale has second moment
`O(Lambda H e^{2-sigma})`; its maximal inequality yields ACF3.1. This
proof retains every jump and uses increment evenness to cancel the
finite-annulus drift. On the specified good event all launches cross
within `l/c`, before the end of `J` and before the source stop. The
fixed inner margins admit those probes for sufficiently small `l`.
Therefore the success probability is at least `p-q_Z`.

For a target-class observable smooth only near equation bases, the
stopped jump formula has the usual legitimate local interpretation:
the stopping region is compactly contained in the equation domain, so
jumps landing outside the smooth velocity region have size bounded away
from zero and finite rate. A smooth interior extension supplies the
local Ito formula, while the bounded measurable exterior correction is
retained as that finite jump sum. No exterior velocity derivative is
needed. The stated stopping jump must remain in the terminal value,
as it does in ACF4.3.

## 3. Both sampling estimates use the stated source budgets

On the fixed source/receiving ranges, the stable lower bound gives a
positive uniform lower bound for `K(v,u)` at every receiving velocity.
For a bounded receiving density `H`, weighted Cauchy--Schwarz yields

\[
 \int H(u)|g(u)-g(v)|\,du
 \le\left(\int\frac{H(u)^2}{K(v,u)}du\right)^{1/2}
         \Gamma_K(g)(v)^{1/2}
 \le C\Gamma_K(g)(v)^{1/2}.
\]

Shifting the density by a guarded value of `Z_r` changes neither its
supremum nor the fixed receiving-range bound. Averaging over an interval
of length `H/2` gives the factor `C sqrt(E_0/H)`. The original low source
value is bounded by its path supremum `M_0`. Optional stopping then adds
at most `eta l/c`, establishing the upper estimate at the actual probe
stop.

For the high-label estimate, first fix the entire source and additive
realizations on the good field event, and keep `u` fixed when applying
the coarea inequality. Only afterwards integrate `u` against its fixed
positive or negative density. At a fixed target clock `t`, the change
`w=u+Z_t` leaves a bounded receiving density. This is precisely the
point at which ACF4.1 applies to the **original target source point**
`(t,X_1(t),V_1(t))`, and it produces the actual energy `E_1`.

The procedure does not use the energy of the probe, an energy at an
independently replaced receiving velocity, or an energy under a law
conditioned on a successful crossing. Integrating the pathwise coarea
upper bound over the independent additive field can only reduce its
right side, and the source expectation then gives
`C sqrt(E_1/H)`. The pathwise high gap at the chosen crossing time is
bounded by the source supremum whose expectation is `M_1`.

At success the two terminal values compared in the upper and lower
estimates are exactly `g(tau,X_1(tau),u+Z_tau)`. Positivity permits
discarding all other stopped probe values from the upper estimate.
Subtracting the errors proves ACF4.6 with the stated signs and factors.

## 4. Finite total residual rate

A measurable residual measure of total rate at most `R_res` can be
realized by a state-independent rate-`R_res` clock and a state-dependent
probability kernel of marks, including a null mark. In dimension one a
measurable inverse-distribution construction gives the required marks;
no common finite density in increment space is required. Finite
interlacing with the additive path then defines the actual probe law.

The event of no proposal of this auxiliary clock anywhere on `J` is
independent of all source/additive/launch data and has probability
`exp(-R_res H)`. Conditioning on it leaves the common additive field
sampler exactly, while the source paths retain their full original
kernel. For every nonnegative terminal observable,

\[
 E_Q G=\frac{E_P[1_A G]}{P(A)}
 \le e^{R_{res}H}E_PG.
\]

Under `P`, the original observable identity gives the same low terminal
upper bound. Under `Q`, the target coarea and high-label lower bound are
unchanged and continue to use `Gamma_K` of the full source kernel. This
proves ACF5.2. The factor only multiplies the low-probe upper bound;
placing it on the high-source energy would be an unnecessary change of
law and is not done in the candidate.

Only one probe is sampled under `P`; a simultaneous residual-controlled
family for all launch times and marks is not required. The no-proposal
conditional law supplies the common additive family used for coarea.

## 5. Exact scope limits and fragile step

The source path gaps are maximal gaps over the observation window, not
merely terminal gaps. The cited maintained-proximity construction's
pre-observation law can be used only once the displayed `M_i,E_i` budgets
have been established for that same law. ACF itself correctly states
these as hypotheses.

The additive bad-field probability must be smaller than the proximity
success probability; the assertion explicitly requires choosing the
fixed observation length accordingly. The estimate is not claimed to
be useful for arbitrary large `H`.

For an infinite-total-rate residual, the no-proposal event has probability
zero. The finite-rate conditional comparison does not extend by simply
letting the cutoff vanish. Likewise, small displacement of a family of
state-dependent probes does not retain the common-field coarea map.

MOST_FRAGILE_STEP_RECONSTRUCTED: fixing `u` before applying the common-field
launch-to-crossing Jacobian, then integrating the receiving mark at the
target clock, makes the target energy exactly the original `E_1`. This
was reconstructed independently above. It is the reason the result is
source-specific and succeeds without a generic spatial translation bound.

SOURCE_AND_HYPOTHESIS_CHECKS: No external theorem beyond elementary
Poisson/martingale stopping, weighted Cauchy--Schwarz, and bi-Lipschitz
one-dimensional change of variables is load-bearing. The complete
candidate states its own source and actual-law hypotheses. The cited FWP
file supplies only the maintained-proximity geometry at this review's
interface; no unrestricted Holder conclusion follows from this review.
