# Independent audit of residual-stable obstacle contacts

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_residual_stable_obstacle_contact_and_clock.md`.
Exact reviewed blob: `c24f9d92cdc55c8d19b2bd5baf468d1240afd47f`.
Predecessor `9d37fae671ee9ec3f8d017fb8e6a3b7e54aec931` is preserved at
`versions/challenge_residual_stable_obstacle_9d37fae6.md`.
Identifier: **SOC35 independent audit**.
Verdict: **NO_GAP_FOUND in the finite auxiliary theorem and its explicitly
conditional full-operator/physical-mesh transfer**.

The revision adds the necessary approximation-error rate to the clock
corollary. The actual finite construction, source identity, stopping
rules, and energy calculation are otherwise unchanged.

## 1. Finite dynamic programming and attained excursions

The holding probability of `P_a=I+hL_a` is nonnegative under the stated
restriction `h M sum omega_j<=1`; all other probabilities are the
declared paired nonnegative weights. The finite-horizon recursion
preserves Borel measurability, lies between `G` and one, and increases
with horizon. The coefficient supremum is attained at the stated
endpoints independently for each paired second difference. Since there
are finitely many marks, the monotone limit commutes with the transition
and finite endpoint maximum, giving O3.

At a contact `S=G`, every actual receiver satisfies `G<=S`. Hence
`P_a G<=P_a S<=G+qh`, proving O4 for every residual row, including true
outside-domain receivers. On the continuation set the maximizing
feedback for `S` has conditional expected increase `qh`. Stopping at
the first contact or forced boundary gives

    qh E(n wedge tau)=E S(V_(n wedge tau))-S(v)<=1-S(v).

This supplies finite expected duration before any terminal identity
is used. Bounded convergence for `S` and monotone convergence for the
clock yield O7. The feedback is Borel and the first-contact event is
Borel, so the countable transition construction defines the claimed
stopped kernel. For an arbitrary competing policy the same fixed-point
inequality makes `S-qh n` a supermartingale. Policies with infinite
mean cost have payoff minus infinity; finite-mean policies are bounded
above by `S`. Thus the displayed finite policy actually attains the
optimal value without an imported optimal-stopping theorem.

## 2. The squared-value identity uses the correct field

At a continuation step,

    E Delta(S^2)=2S qh+E(Delta S)^2.

The nonnegative right side and bounded terminal `S^2` justify the limit
from finite stopping times. At terminal contact or forced exit `S=G`.
This proves O8, and subtracting the original starting `G(v)^2` gives
O9 because `S(v)^2-G(v)^2=2G(v)W+W^2>=W^2`.

The field held fixed during this computation is the excursion's frozen
Snell value `S`. The candidate correctly does not replace it with the
original `G` at intermediate continuation states. In particular O8
does not claim an auxiliary original-field energy bound or a native
kinetic source inequality on frozen-position motion.

## 3. Full original source at finite contacts

The residual coefficient interval is exactly `[lambda-c,Lambda-c]`.
Therefore `L_(k-c)G<=M_res^+G`; combining this with O10 gives O11 at a
true full-operator contact. For the finite construction the explicit
error assumption O12 gives the same conclusion with `q+epsilon_J`.

The asserted finite-stage approximation has the correct scope. On a
compact legal source region, the small-mark error uses its actual
second-velocity-derivative bound. The bounded outer tail contributes
`C R^(-sigma)`. The remaining finite receiving annulus must lie in a
classical receiver box; then the paired positive and negative parts
are uniformly continuous and can be quadratured. This approximates the
extremal operator itself and does not approximate, differentiate, or
regularize the original measurable row. Rough exterior values remain
in the charged tail remainder.

The physical mesh argument uses continuity of the finite extremal
function `M_J^+G`, not continuity of the obstacle. A completed live
auxiliary excursion ends at an exact finite contact. On the next
constant-stable physical interval, small phase displacement preserves
the contact inequality up to a fixed-stage modulus. The complementary
event has vanishing probability and a finite-stage bound. These errors
are integrated in expectation, with all finite parameters fixed before
the physical mesh tends to zero.

Positive-age physical segments have the constant stable reference's
densities, so an original source holding almost everywhere can be used
there. Singular reset endpoints are not source sampling times. The
native source is used neither on auxiliary steps nor after true exits.

## 4. Complete ledger and parameter order

On physical pieces the conditional mean increase in original `G` is
bounded below by its full birth minus the charged physical price. At
each reset the exact mean increase is `W+q E tau_aux`. Telescoping these
identities gives O14 with the displayed signs. Every terminal receiver
is the actual receiver. An auxiliary clock ending in a forced exit is
included, while a guard/stop before starting an excursion contributes
no invented clock.

There are finitely many physical mesh times, and each finite frozen
excursion has expected duration at most `1/q`. Thus all sums needed
for this telescope are integrable before O14 is invoked. The argument
does not use its desired total-clock bound to prove its own optional
stopping legitimacy.

O15 follows directly by dropping the other nonnegative left-side terms.
For its `T+o(1)` consequence, the revised statement correctly requires

    D_0,e=O(alpha),  alpha/q->0,  q->0,
    epsilon_J T+epsilon_mesh=o(q).

The latter condition can be imposed after choosing `q`, at the fixed
classical stage and before the final physical mesh limit. The additive
`T` is retained; there is no claim of vanishing auxiliary duration.

For O16, the original physical chain is
`A_c G^2=2G A_cG+Gamma_c(G)`. Since `0<=G<=1`, its negative price is
bounded by twice the one in O13. Combining this with the nonnegative
auxiliary O9 gains and using `1-G_initial^2<=2(1-G_initial)` proves
the stated full physical energy, gap-square, and auxiliary Snell-energy
bound. It includes the final stable or auxiliary exit mark.

## 5. Whole-excursion tag retention and its precise limitation

Forcing the auxiliary process to stop at the first actual state with
`G<=1-zeta` repairs the possible low-feature excursion through a
continuation region. A loss is then a terminal receiver whose original
deficit is at least `zeta`; O14 pays its probability exactly. All
earlier auxiliary states lie in the declared high-feature live set.
The same first-loss rule is used on physical pieces. This proves O17
for the entire stopped path, including true exits with low feature.

This does not pay the original field's auxiliary jump energy, which
the note explicitly distinguishes from maximal feature retention.
Nor can an arbitrary intermediate auxiliary interruption be inserted
in O14 with original `G`: the valid stopped identity would then retain
the current `S` value. The candidate states this restriction correctly.

For two disjoint high-feature regions, the live index is a function of
the current state. A jump directly to another class is killed with its
actual receiver, so the common stopped rule need not retain a hidden
initial label in its generator. This is a common-law construction only;
spatial communication is not inferred from it.

## 6. Clock countertest and remaining obligations

In O18, starting with `X_0>0` gives `X_u=X_0+int (V_s)^+ ds`, and the
opposite sign gives the analogous nonincreasing path. Thus the two
spatial half-spaces remain invariant under the same state-based pause
rule. The operational cap bounds the clock. The specified finite-mark
event followed by small increments has positive probability, supplies
positive physical-time occupation, and can be placed inside fixed
source boxes. This correctly refutes a communication assertion based
only on a bounded operational clock and common Markovianity. It is not
shown to be an optimal obstacle rule or to satisfy the global native
source hypothesis.

The theorem is deliberately finite in its auxiliary jump approximation.
An infinite-activity auxiliary construction with correct contact,
killing, and clock limits is a separate task. Likewise no quadratic
receiver-moment conclusion is available after restoring full stable
tails: SRT35 proves that every nontrivial finite-mean full excursion has
an infinite critical sigma receiver moment. A target-facing proof must
use the particular optimal stopping structure and the full global
native PDE/height information, rather than silently importing compact
barycentric reset identities or a generic bounded-clock mixing claim.
