# Current clock-observability research front

Date: 2026-10-26. Author: /root/solution_overlap.
This is a concise navigation/reduction note for the current window. The
authoritative target remains in launch_message.txt; it is not replaced by
the auxiliary statement below. The unrestricted target is unresolved.

## A single actual law now carries the needed partial inputs

Use the bounded-source convex-flux reset

    j_A=(q/C_A)a H(u)A_beta,v(v-u)

from convex_flux_reset_realization_20261025c.md, with its compatible
likelihood cap. The original full stable noise remains present. The
absolute physical reset clock is S and the Galilean phase is
z=(Y,U)=(X-U S,U).

The established inputs, with the source/audit scope retained, are:

* capped_reset_linear_energy_20261025c.md: linear near-extremal endpoint
  and actual Gamma budgets;
* galilean_pressure_reset_20261025c.md and
  fractional_galilean_pressure_reset_20261025c.md: common positive phase
  mass and uniform BV ray bounds, including BV clock tests;
* galilean_phase_sharp_weak_bounds_20261025c.md: pressure phase density
  in L-infinity and ordinary-record weak L^((p+1)/p), p<2 admissible;
* signed_endpoint_galilean_current_20261025c.md and
  solution_weighted_galilean_current_20261025c.md: positive signed current
  and original-energy-paid receiving-label weak identity;
* galilean_clock_variance_tensor_20261025c.md: a positive clock tensor
  with bounded divergence and integral Q^2 Var(S|phase)<=C;
* finite_reset_galilean_current_extension_20261025c.md and
  bounded_reset_fractional_current_20261025c.md: the explicit same-law
  finite-reset interfaces, with the latter requiring bounded receiving marks.

The separate audit files identify which frozen versions have passed review.
The weak identity includes a gradient-test error; the phase bounds forget
S; the clock tensor is an UPPER variance budget. None is an affinity theorem.

## Exact remaining inequality

Normalize 0<=f<=1 and let delta denote the near-extremal initial gap plus
the bounded-source cost. Let mu_- and mu_+ be the two actual capped flux-
reset record laws from a low and a high starting value. Write their phase
marginals zeta_-,zeta_+, and choose the proved common phase submeasure

    m<=zeta_-,zeta_+,     mass(m)=kappa>0.

Disintegrate their physical clocks as alpha_-(dS|z), alpha_+(dS|z), and
restrict each record to m(dz)alpha_i(dS|z). These remain actual sublaws.
Put alpha_bar=(alpha_-+alpha_+)/2 and

    g(S,y,u)=f(S,y+uS,u).

The capped endpoint bounds give prediction error at most C delta/kappa
for the equally weighted binary label under the normalized common-phase
mixture. Since both labels now have exactly the same phase distribution,
the elementary conditional-variance argument in RCI gives

    integral Var_(alpha_bar)(g | z) m(dz)
          >=kappa [1/2-sqrt(C delta/kappa)]_+^2.     (COR1)

One sufficient missing lemma is a source-specific upper bound on the SAME
actual law,

    integral Var_(alpha_bar)(g | z) m(dz)
                            <=omega(delta),
    omega(delta)->0 as delta->0,                    (COR2)

uniformly in the coefficient and microscopic approximants. COR1--2 would
contradict a vanishing near-extremal gap. A bounded conditional clock KL
or another positive joint clock submeasure would instead close the route
through renewal_clock_entropy_20261025c.md.

## Next executable test and parked shortcuts

Test COR2 using the actual receiving-label current, the positive clock
tensor, and the ordered receiving-velocity potential relations. Preserve
their common microscopic origin and all added-reset source terms. A
generic theorem for arbitrary cone-bounded currents is not enough:
coarse_cone_clock_routing_20261025c.md supplies an exact obstruction after
that common-origin information is discarded.

The literal common-field grid repair does mix, and a two-reset theorem
with an exactly held coordinate is proved in
common_cone_clock_synchronization_20261025c.md. Actual residual velocity
jumps prevent replacing the post-reset process by that held/free flight.
Phase UI does not remove clock correlation; clock variance does not bound
the solution's clock variance without COR2; and an auxiliary velocity
sharing another path's position does not inherit the missing solution
energy. These are scoped limits, not counterexamples to the target.

## Additional endpoint: logarithmic-cost near-crossing reset

single_reset_entropy_transfer_20261025c.md gives a second concrete
interface. A single added reset with j/K<=M has augmented-path entropy
at most log(1+M), because its expected tagged compensator is at most one.
Original near-extremal gap delta therefore transfers with cost
O((1+log(1+M))/log(1/delta)); the maximum-gap and one-tag square identities
also give vanishing actual solution energy at the same scale.

For an actual pair-strip reset of width l, M<=C/l. The reset leaves the
second coordinate's generator unchanged, so its original energy remains
O(delta). Its Gamma budget pays replacing its velocity by the actual
fresh receiving U, at squared cost C delta/l. Conditional on a positive
success probability supplied by the stated crossing-moment interface,
SRE6 obtains opposite near-extremal labels at the same physical clock
and the same U, with two positions separated by at most l. All errors
vanish when log(1/l)=o(log(1/delta)).

The exact new missing upper estimate is spatial translation continuity
of f under that SAME actual successful reset measure. SRE6 gives a
positive lower bound for its mean spatial increment; a uniform upper
bound tending to zero would contradict it. Neither ordinary continuity
of each classical f nor phase UI alone proves this measure-dependent
translation estimate. The latest SRE audit file records the frozen
source and review status.

bounded_count_reset_entropy_20261025c.md extends that calculation to a
fixed number of preliminary actual steering resets: entropy adds over
nonoverlapping sequential stages and the total energy cost is (1+2N) times the transferred maximum
gap. Taking l=(log(1/delta))^(-a), 0<a<1, also pays the shared-U comparison
when the second path has an O(log log(1/delta)/log(1/delta)) controlled
energy budget. The crossing geometry and final spatial translation bound
remain explicit obligations.

bounded_count_uniform_current_20261025c.md records a further uniformity
point: integrated added-generator costs depend on the expected reset
count N, not on its peak intensity. Thus the same-law ordinary occupation
phase and clock-current estimates can remain uniform even for the thin-
strip reset. This does not supply a density bound for its intensely
weighted reset-event trace. The source's review status is stated in its
own heading and any subsequent audit.
