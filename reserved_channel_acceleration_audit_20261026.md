# Independent audit of reserved-channel first-event acceleration

Date: 2026-10-26. Reviewer: `/root/flatness_all_dimensions`.

CANDIDATE_VERSION: `reserved_channel_acceleration_20261026.md`, frozen
Git blob `bc268b6cbbb06277f555b181587954994c9e4719`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate actual LLM worker with inherited
parent context; complete source read and the likelihood, flag, drift,
noise-probability, and solution-transfer calculations independently
reconstructed. The reviewer also read the full FWP and SCI interfaces
and audited the complete SOR dependency. This is not formal verification
or a fresh-context expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: RCA1--6 for finitely many scheduled stages,
with their exact reserved-first-event convention and actual stopped
classical PDE tests. The changed geometry interface is checked against
the earlier OCG/FWP estimates. No infinite-stage limit, same-record
spatial upper comparison, or unrestricted Holder theorem is certified.

VERDICT: NO_GAP_FOUND at the frozen source.

## The canonical selected event and the density

Before its first selected event, the original channel bH is a finite
subkernel of the original marked jump measure. Independent thinning
labels it without altering the original physical process. Its total
predictable intensity is the deterministic b while active. The stage
flag ends at that FIRST selected event under both P and Q; it does not
wait specifically for an event subsequently called genuinely added.

With N<=1 and active elapsed time A_t, direct jump calculus gives

    R_t=exp(-q A_t)(1+q/b)^(N_t),
    dR_t=R_(t-)(q/b)(dN_t-b 1_active dt).

The pathwise bound 0<R_t<=1+q/b holds at all intermediate times,
including immediately after the event. Hence its local-martingale
construction is a bounded true mean-one martingale. The changed
selected intensity is b+q; all other marked channel intensities are
unchanged. Stopping at a stage end or a common comparison exit
retains the same conclusion.

An additional uniform mark under Q separates the selected event into
an original part of intensity bH and an added part of intensity qH.
Both update the intended-reset flag in the same way. Before the event,
the physical generator is K+qH; after it, the generator is K. Original
reserved events are therefore retained, and the original physical
generator under P remains K regardless of the selected labels.

For successive nonoverlapping scheduled stages the conditional
mean-one property multiplies, as do the pathwise upper bounds. An
active no-event stage contributes its survival exponential, which is
at most one but is not generally equal to one. Never-started stages
after the common stop contribute identity. This verifies the exact
canonical-path convention needed for R<=product(1+q_k/b_k).

## Linear path-functional and PDE transfer

For every nonnegative measurable path functional F, including an
unbounded one, E_Q F=E_P[RF]<=A E_P F by monotone convergence. No
additional integrability or likelihood moment beyond R<=A is needed.
The stopped time and stage flags in F are the same canonical path
functionals under the two laws; they are not independently recomputed
using different definitions of a successful event.

For 0<=g<=1 with original drift bounded by eta, the original stopped
optional estimate gives E_P g_tau<=delta. Its square identity gives

    E_P integral Gamma_original(g)
      <=E_P g_tau^2+2 eta T_star<=3 delta.

The original process remains a martingale-test law in the filtration
enlarged by its independent labeling marks, so these estimates hold
for the stated label-dependent stopping times. The same estimates
hold at intermediate deterministic truncations. Their linear transfer
proves RCA2.3. The pointwise density bound qH<=M_* K_0 then gives
Gamma_added(g)<=M_* Gamma_original(g), proving RCA2.4. This correctly
includes the original part of every selected reset in Gamma_original.

## Reserved receiving density and admissibility

All steering receivers are at distance below 3/2 from an alive
coordinate-0 velocity. A uniform radius-e_k density times
b_k=b_* e_k^d has height b_*/|B_1|<=kappa_s/4, hence lies below
K_0/4. The same holds at the fixed maintenance radius. The second
restriction on b_* gives b_k<=1/(16T_star), since e_k<=e.

With SOR, the first-only original channel is at least 3K_0/4, so
the reserved K_0/4 subchannel fits inside it and leaves a nonnegative
residual. The common observation is a different original channel
and is not accelerated or counted as a steering event.

SCI/SOR construct the original physical law and establish occupation
absolute continuity. Marking by thinning preserves that physical
law. The bounded mean-one density then constructs Q absolutely
continuously with respect to this marked P, so original occupation-null
sets remain invisible. This is sufficient for essential source bounds
and the existing exact exterior stopped corrections. It does not rely
on treating the non-even residual as a new additive stable baseline.

## Removed-channel drift and the geometric probability budget

For a small threshold a<=e, the original kernel has zero centered
annular first moment. Removing the finite b_kH_k channel while the
stage is active changes the ordinary small-noise decomposition to

    ordinary increment = compensated martingale + D,
    dD=-b_k 1_active integral_(|w|<=a) w H_k(V_0+w)dw dt.

The removed integral is absolutely convergent, regardless of sigma.
Its magnitude is at most a b_k. Active scheduled stages are disjoint
and b_k<=1/(16T_star), so every subinterval has drift variation at
most a/16. In the SOR no-common auxiliary law, the common removed
channel has no increments below 2e and makes no contribution here.
Coordinate 1 has no removed steering channel.

The compensated ordinary bracket is bounded above by the original
stable bracket. On the event that it stays within a/2 of its
interval-start value, the actual ordinary increment stays within
a/2+a/16<a. Between a reset time and a later time in that interval,
the two-endpoint bound is at most a+a/16<2a, also within the earlier
geometry's corresponding 2a allowance. Thus the original deterministic
velocity bounds, inactive clipping, and tube invariance estimates
remain available with their old constants.

Doob's inequality at half the old threshold costs a factor four.
The ordinary large-jump rate only decreases, so multiplying the old
combined noise failure bound by four is valid. The two OCG noise
unions and its clock union therefore leave probability at least
1-4/16-4/16-1/16=7/16. The three FWP noise unions and two clock
unions leave at least 1-12/16-2/16=1/8. These are conservative but
strictly positive constants independent of l and the approximation.

The intended-event hazard while active is b_k+q_k, so its missing-window
probability is no larger than that of the old q_k clock. Unused clock
continuation after a comparison exit can be supplied for the union
bound; on the good no-exit event all required windows are active.
Independence from the ordinary-noise events is not needed. A selected
original event is counted as an intended reset, not simultaneously as
a forbidden ordinary large jump. The terminal common SOR jump is
likewise outside the auxiliary ordinary-noise event and inside the
actual stopped PDE comparisons.

## Products, observation, and unchanged open obligation

The preparation quotient is C(k+5)r_k^(-1-beta d), so its product
has the same polynomial dependence on 1/l as the earlier OCG ratio
product. Maintenance has a fixed positive structural b_maint and
q_maint=O(l^(-1)log(1/l)), with O(1/l) stages. Thus
log A_total<=C[1+l^(-1)(1+log(1/l))]. The maximum added marginal ratio
M_* is polynomial in 1/l. These facts verify the stated exact
fixed-width linear bounds and their exp[-L+o(L)] consequence at
l=L^(-a), 0<a<1. There is no hidden logarithmic-in-delta stage loss.

The SOR common clock is independent of the no-common auxiliary
construction and has a fixed rate q_c. On the positive-probability
tube event its first ring succeeds, giving the stated c_acc. Both
terminal velocities are then the actual same U. The low gap is at
most A_total delta and the unchanged high-coordinate gap at most
delta, so RCA6.2 follows by nonnegativity without a receiving-value
substitution or square-root loss.

Frozen supporting scope: SOR
`654fa6062df76f8c2486359953d6faf76ab69f91`, separately audited at
`892dc16f1515c60b451d2d5bfd1365c55b03e01a`; SCI
`764547c3adad09528467d3acd4cd30ac93844a29`; FWP
`93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`; relevant OCG calculations
at `0d7cdbfeb77664d6d9e3ed111b870007e93ef84b`.

ISSUES: No material issue found at the frozen source. The first-event
flag convention and finite removed-channel drift are essential; either
cannot be discarded without changing the proof. The same-record spatial
upper bound is still absent, and exact linear path-law domination by
itself does not establish that bound.
