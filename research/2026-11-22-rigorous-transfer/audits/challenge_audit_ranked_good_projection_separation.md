# Audit of the ranked physical-good projection separation

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Reviewed source: `../notes/communication_ranked_good_projection_separation.md`,
exact Git blob **bfcc3d0d1f76c76670e55642e035dff428a88101** (GPS35).

Verdict: **NO_GAP_FOUND in the stated geometric corollary.** This is an
independent reconstruction of the projection separation and the consequent
kinetic-auxiliary-duration debit. It is not a proof of communication or the
unrestricted target.

## Inputs inspected

The complete GPS35 source was read. The two load-bearing inputs were also
read in full:

* RNA35, `../notes/challenge_ranked_negative_actions_full_native_operational_resources.md`,
  exact **dcd23163a52aac8d39c89447eb11e44046027a61**: the physical-mode
  pointwise bound on positive paired receiving curvature and the actual
  kinetic-auxiliary clock ledger.
* TAR35, `../notes/communication_full_exit_height_operational_receivers.md`,
  exact **2f43706812ae8805c856dad27914eac436af7321**: the literal native
  asynchronous sharp-modulus consequence TA13. GPS uses its pointwise
  inequality, not an occupation trace.

I authored RNA35 and therefore do not count this review as a second
independent audit of that antecedent. RNA35 has its separate independent
contact-agent audit. The geometric implication being reviewed here was
derived by the communication agent.

## Reconstruction

For an arbitrary receiver u, nonnegativity of its reflection about v gives

    F(u) <= 2F(v) + [F(u)+F(2v-u)-2F(v)]_+.

For |v|<=R and a bounded probability density psi supported in |u|<=L,
`psi(u)<=||psi||_infinity (L+R)^(d+sigma)|u-v|^(-d-sigma)`.
The factor 2 in `mean_psi F<=2H+2 C_U P_*` is correct for RNA's
half-integral convention defining P. This step uses complete receiving
nonnegativity, not symmetry of source and receiver.

TAR's asynchronous inequality can be integrated against this SAME fixed
receiving density at the two sources. It gives the stated B_* without
requiring that either source or receiver lie on an occupation density.
For `alpha B_*<=1/2` and D_L<1,

    D_L^alpha >= 1-alpha B_*,
    log D_L >= log(1-alpha B_*)/alpha >= -2B_*.

The D_L>=1 case is automatic. On a compact base and for Euclidean
distance r<=1, both `|dt|^(1/sigma)` and
`(|dx|+L|dt|)^(1/(1+sigma))` are bounded by a fixed multiple of
`r^(1/(1+sigma))`. Thus the conversion to a strictly positive Euclidean
spacetime distance is valid at every sigma in (0,2). At equal calendar
times D_L=|dx|^(1/(1+sigma)), yielding GP7 exactly. The approximation
order is retained: delta_j/alpha is first made bounded or removed at
fixed alpha. Closure of the two projected good sets preserves their
strict distance by continuity of D_L.

In an actual RNA physical mode, its R8 and finite-library error R4 give
the displayed P_*. The mode need not begin at a Snell contact. Its
pointwise generator inequalities are the relevant premises and hold
throughout the mode, including limits of its live times.

For two live scalar paths meeting at (t_*,X_*), take the supremum of
each path's preceding physical-good calendar times. A limiting base is
legitimate because calendar and X are continuous and the projection
separation holds on closures. The two last good bases can be connected
to the meeting base by paths of Euclidean speed at most
`sqrt(1+R^2)`. The triangle inequality therefore gives GP8. No later
physical-mode calendar advance occurs after a last such time; all
calendar advance there is kinetic auxiliary motion, while pure velocity
auxiliary motion has zero calendar advance. Hence GP8 is a pathwise
lower bound on the sum of the two accumulated kinetic auxiliary
durations. Markov's inequality and the two unconditioned RNA ledgers
give GP9 with exactly the stated sum of K_0 budgets.

## Scope retained

The preceding physical-good visit on each path is an explicit premise.
The result does not condition the source ledger on the meeting event,
does not assign a density or receiving trace at the selected meeting,
and does not assert that the right side of GP9 is small. The exponential
deterioration of delta_good as q_t grows is real and is kept in the
source's final section. No substantive or editorial repair was requested.
