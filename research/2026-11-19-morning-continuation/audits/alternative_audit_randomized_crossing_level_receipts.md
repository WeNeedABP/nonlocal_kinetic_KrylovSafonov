# Independent audit of randomized crossing-level receipts

Date: 2026-11-19 UTC. Auditor: `/root/alternative`.
Frozen source: RCL32 version 1,
`../notes/receiving_randomized_crossing_level_source_domination.md`,
Git blob `aedc363fa189b64c09dce2145bec46da37557fa7`.
Verdict: **NO_GAP_FOUND as a conditional one-dimensional packet lemma.**
The actual monotone sweep, its positive mass, and an improved localized
native curvature payment remain explicit hypotheses or obligations.

I read the full frozen source and independently checked its coarea,
receiver domination, first-order criterion, and literal-jump rate. The
historical crossing examples motivate the distinction but are not used
as an unproved input to the pathwise calculation audited here.

## 1. The randomized level uses the actual physical clock

On each retained path, R is continuous and strictly increasing with
derivative between gamma and Gamma before zeta. Its inverse is Lipschitz.
Since R_S<=-e, the ordinary change of variables a=R_t applies to all
crossed levels in [-e,e], with no initial atom. Independence of A from
the entire original experiment then gives RCL4 by Tonelli. The density
relative to original joint time occupation is precisely
`1_(|R_t|<e) omega(R_t) W_t`, bounded by RCL5.

The resulting sampling does annihilate every dt times P null set on
the original paths. In particular a choice between a cadlag velocity
value and its left limit at jump times does not introduce a trace
problem: those times have zero ordinary time occupation, hence zero
randomized receipt mass. This conclusion would fail for a prescribed
fixed level or a level selected using the realized future path; neither
is asserted here.

Adjoining the independent A at S preserves the marginal martingale
structure. The stopped height estimate is nevertheless an input for
the joint stopping time, as RCL3 explicitly requires. An independent
product filtration preserves a marginal supermartingale estimate;
an arbitrary coupling would need its own coadapted property. The note
does not conflate these cases.

## 2. Common velocity receivers and full curvature

For each source velocity v, nonnegativity at the opposite receiver
gives exactly
`h(v+w)<=|delta_w^2 h(v)|+2h(v)`. On the support of rho and for |v|<=M,
one has |w|<=M+L, so the receiving density is bounded relative to the
stable mark measure by
`||rho||_infinity(M+L)^(1+sigma)`. This proves RCL8 with every mark
range still present in the original curvature A_h.

Applying the actual randomized occupation identity to A_h and using
the stopped height budget proves RCL9. Failed packets have not been
silently killed in that budget; their true heights are nonnegative
and retained before discarding them from the successful submeasure.
RCL10 correctly keeps the localized curvature as the potentially
sharper quantity.

At the measure level, multiplying the coarea density by rho(u) and
dividing by the outgoing density
`k_i |u-V_i|^(-1-sigma)` gives exactly RCL11, including the factor
1/lambda. A common independently sampled U couples the two dominated
receiver measures without changing either marginal receiver profile.
It is not an assertion that the original pair made simultaneous
physical jumps. The source preserves this distinction throughout.

## 3. Native logarithmic criterion and optimized level cost

Given RCL12 as an additional native input, integration gives
`q(1-e^(alpha/(1+sigma)))` on the conservative left side. Divide by
alpha and take the declared classical limit before alpha decreases
to zero. RCL13 follows with exactly the displayed factor
`q log(1/e)/(1+sigma)`. Uniform upper bounds on B_i,C_i and a positive
uniform lower bound on retained mass are necessary for a changing
native family; the source states them explicitly.

If the full retained logarithmic moment is kept, its first-order
passage is also legitimate for fixed bounded omega: the difference
quotients are dominated by `log(1/|a|)/(1+sigma)`, which is integrable
against that density. No fixed-level evaluation is used in this limit.

The layer-cake proof of RCL14 is exact. The mass at levels |a|<exp(-s)
is at most `min(q,2 L_omega exp(-s))`; integration gives
`q[1+log(2L_omega/q)]`. A saturated centered interval attains the
bound. Thus optimizing omega cannot make this particular generic
occupation-domination certificate grow only logarithmically in its
linear curvature cost. This is a limitation of the bound, not a lower
bound on the actual localized curvature.

## 4. Literal shared-jump mass

The monotone sweep spends at most 2e/gamma in |R|<e. A predictable
common-landing channel of rate at most kappa therefore has first-record
mass at most 2kappa e/gamma by its actual compensator. Independence
from survival is not needed for that upper bound.

For two source velocities distance d apart, splitting the integral of
the minimum of the two stable landing densities at their midpoint gives
`2^(sigma+1)d^(-sigma)/sigma`. This verifies the exact constant in
RCL16 and the final bound `C_sigma Lambda e gamma^(-1-sigma)`.
A transverse gap fixed independently of e cannot provide order-one
literal receipt mass through this mechanism. Choosing a gap at the
natural e scale requires a separately constructed and paid sweep,
as the note says.

The checked result is therefore a genuinely time-retaining dominated
receiver packet with explicit costs. It does not create its assumed
coadapted sweep, replace a singular fixed-level trace, or establish
the target contradiction from the generic native budgets alone.
