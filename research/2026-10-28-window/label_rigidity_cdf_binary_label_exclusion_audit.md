# Fresh audit of CDF binary-label exclusion

Date: 2026-10-28. Auditor: `/root/mixed_current`.
Frozen source: `label_rigidity_cdf_binary_label_exclusion.md`, blob
`44a364c240f9dde9970d5954ee3ab927af48729e`.
Supporting source read in full: `label_rigidity_cdf_rank_renormalization.md`.
Verdict: **NO_GAP_FOUND in the stated conditional theorem.**

## CBLA1. Tagged cumulative-mass renormalization

The actual tag identity gives rho_i=chi_i rho and j_i=chi_i j, because
I_tag=chi(t,X_t) holds for the whole occupation and V is integrable.
The tag remains initially measurable, so its continuity equation has no
source. The normalized CDF obeys F_x=rho,F_t=-j; testing the pathwise
continuity equation with the bounded primitive of a compactly supported
test removes the otherwise possible time-dependent integration constant.

For a compact time buffer, continuous paths imply uniform tightness of
the actual spatial marginals. Hence psi(F_epsilon), with psi supported
inside (0,1), is indeed supported in one fixed compact spatial interval
for all sufficiently small epsilon. The tagged continuity equation can
therefore be tested with this smooth, time-dependent function.

Its right side is exactly

    psi'(F_epsilon) chi_i[-rho j_epsilon+j rho_epsilon].

Adding and subtracting rho j cancels the two unsmoothed products. Local
L2 convergence of both convolutions proves the displayed commutator
bound in CBL2.1. F_epsilon converges almost everywhere in ordinary
coordinates and is bounded; absolute continuity of rho_i dt dx pays
the limit against the actual tagged occupation. Thus every compactly
supported smooth rank test has time-independent tagged integral.

A countable determining family makes this statement simultaneous at
almost every deterministic time. At those times the spatial law is
nonatomic and the total rank law is Lebesgue measure on (0,1). At one
such time the generalized inverse determines X from its rank almost
surely, so the tag is a binary Borel function theta of rank. Constancy of
the two tagged rank measures then makes the SAME theta valid at every
other good time. This step does not require joint measurability of a
time-indexed family of quantile maps.

## CBLA2. The pathwise absolutely continuous rank version

On the event A_(k,B), the derivative discrepancy is bounded in expected
L1 time norm by

    int rho |j_epsilon-j|+B rho |rho_epsilon-rho|.

Both terms vanish by local L2 convergence, and the candidate derivative
D=-j(t,X_t)+V_t rho(t,X_t) is integrable on this event by the same local
L2 products. The event need not be adapted: it is used only to bound
nonnegative expectations, not as a change of filtration or probability.

Bounded mollification also gives L1(dt times P) convergence of
F_epsilon(t,X_t) to F(t,X_t). To make the path version explicit, select a
subsequence converging in L1(P restricted to A_(k,B)) at one deterministic
time t0. The derivative convergence gives convergence in the same space
of the supremum over t of the differences of the time-integral formulas.
The limit is Y(t0)+int_(t0)^t D(s)ds, an AC path almost surely, and agrees
with F(t,X_t) for almost every time. This is precisely the assertion
needed; no Sobolev representative is evaluated along an arbitrary curve
without the occupation commutator.

Continuous X and cadlag V are bounded on each compact time buffer, so
the countable events A_(k,B) exhaust probability one. The versions agree
on overlaps because continuous functions agreeing almost everywhere in
time agree everywhere. Countably many overlapping buffers produce the
claimed locally AC rank path M on the whole open interval.

## CBLA3. The null-time image argument is valid

At a good time with tagged full support, the total CDF is continuous and
strictly increasing from 0 to 1. Its inverse sends every nonempty open
rank interval to a nonempty open spatial interval. Each tag charges that
interval, so theta and 1-theta both have positive Lebesgue integral on
every open rank interval.

Fix a path for which M is locally AC and theta(M_t) is its fixed tag at
almost every time. If M were nonconstant, its range on some compact time
interval would contain a nonempty open interval of ranks inside (0,1).
Let N be the exceptional time-null set. Absolute continuity has the
Lusin N property: M(N) is Lebesgue-null. Every rank in that interval
outside M(N) has a preimage at a good time, by continuity and exclusion
from M(N). Therefore theta equals the path's tag for almost every rank
in an open interval, contradicting the positive opposite-color mass.
This argument needs AC rather than merely continuity and uses exactly
the regularity proved in CBLA2.

## CBLA4. Constancy of rank forces constancy of the martingale

Choose a good deterministic t0. The now constant random rank M equals
F(t0,X_t0) and is measurable in the original filtration at t0. At every
later good deterministic time, X_t=Q_t(M) almost surely. Choosing only a
countable dense set of such times and using path continuity makes the
entire future X path measurable at t0. Because V is cadlag and X'=V,
right difference quotients recover V_s for each s before the right
endpoint. Thus V_s is also measurable at t0. Martingality gives
V_s=E[V_s|F_t0]=V_t0; a countable dense set and cadlag paths make the
equality simultaneous. Taking good t0 down to the left endpoint proves
the source's conclusion on the open interval.

The bounded-jump stable law has strictly positive predictable quadratic
variation rate, so its isometry contradicts this constancy. No assumption
of monokineticity was imported in this reconstruction.

The unresolved premise is exactly ordinary-coordinate local L2
integrability of the WHOLE mass and signed momentum densities. Smoothed
moment coercivity, full support, or a graph only on a singular component
does not supply that premise. The audit validates this conditional
exclusion and does not claim it closes the original target.
