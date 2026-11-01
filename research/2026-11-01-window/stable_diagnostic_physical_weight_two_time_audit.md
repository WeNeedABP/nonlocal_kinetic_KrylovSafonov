# Independent audit of the physical-weight two-time formulation

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_physical_weight_two_time.md`,
PWT1--8, finite-clock/positive-observation formulation.
Inspected Git blob hash: `2c447ad654cbd73d72a4276df51047925e5804de`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of
source-observation inequality, covariance transport, Poisson survival,
physical source splitting, and both time derivatives.

SCOPE_CHECKED_AND_NOT_CHECKED: Exact identities under the source's
finite-clock differentiability and integrability assumptions. The
common-observation source inequality is valid for arbitrary finite
pairs with its stated domination. No infinite-clock passage, ordered
zero-blur current estimate, or strict contraction is established.

VERDICT: NO_GAP_FOUND within that scope.

## Source-observation tradeoff

For u,v>=0 and z=(1+v)/(1+u), direct calculation gives

    D_psi(u||v)=(1+u)(z-1-log z).

For z>=1 this is at least `z-1-log z`. The maximum over z>=1 of
`log z-epsilon(z-1-log z)` is attained at `1+1/epsilon` and equals
`(1+epsilon)log(1+1/epsilon)-1`. For z<1, the logarithmic difference
is nonpositive, so the same upper bound holds immediately.

Apply this pointwise with u=r(X), v=r_Y(Y), multiply by the actual
source weight a(X), and average over the common observation. The
left side is exactly the difference between observed and input
source logarithms. Since a<=C_0, the Bregman term is at most
`epsilon C_0 E_m D_psi(r(X)||r_Y(Y))`; conditional mean cancellation
identifies that expectation with the common observation entropy loss.
The constant term is `c_epsilon mass(S)`, not C_0 mass(m).
This verifies PWT2 and its exact constant without source regularity.

Using the rational-only physical pair as input preserves RDG's
carrier domination and small input source logarithm. Subsequent
spatial/future Gaussian observations are legitimate common channels.
Their dependence on the independent future-clock label does not
change the conditional argument or the averaged PWT7 inequality.
The inequality is an UPPER bound on the source logarithm; it must
not be silently used as a lower bound when solving for the current.
The source note makes no such reversal.

## Covariance and physical transport

For the free-transport matrix B and direction
`L_u=(-u theta,theta)`, differentiating at fixed future event time
r gives `partial_s L_(r-s)=B L_(r-s)`. Thus
`partial_s Sigma=B Sigma+Sigma B^T` with the positive sign stated.
The spatial-only base covariance has zero B commutator. The evolving
Gaussian observation and the physical state therefore undergo the
same free transport; their Gaussian commutators cancel.

The rational current-velocity noise remains fixed. Its missing
transport is the same rational flux correction as RDG, now tested
against grad log(1+r). No Gaussian mixed derivative is substituted
for that rational current.

## Current Poisson atom and physical sources

Physical weights at time s depend only on past history. A future
non-A atom is independent of that history and does not alter either
incoming weight. At the current endpoint its extra Gaussian
covariance is exactly vertical, so `M_q^-=G_q^v M0`. The outgoing
pair uses the actual predictable physical weights and actual
endpoint law. The MFC survival identity therefore gives

    DH(M0)[M_q^+-M0]+J_heat,v-B_heat,v
                                =J_state+L_heat,v.

This verifies PWT3. The last equality is an identity; it leaves no
unused additional Bregman coercivity to count again.

At a finite-A event the exact weighted product increment can be
split as

    weight_pre [test(state_after)-test(state_pre)]
                  +(weight_after-weight_pre)test(state_after).

The first term is the physical state/collision operator with
predictable preweights. The second is the receiving source. This
checks the intended separation in PWT4: neither the accepted birth
nor the old flag increment is lost or double-counted. Discount death
is continuous and gives its displayed negative term.

The entropy derivatives for psi are log(1+r) in the recent measure
and log(1+r)-r in the old measure. Consequently every term and sign
in PWT4 matches REG's physical balance. The old receiving-source
contribution is nonpositive; the recent death is kept exactly.

## Terminal derivative and diagonal direction

At fixed current s, extending terminal observation time changes only
the independent future covariance and its label. Existing atom
directions depend on r-s, not t. A terminal-added atom therefore
contributes exactly common heat along L_(t-s); including Poisson
survival gives minus its entropy loss. Physical current weights
remain fixed, so there is no terminal source or death term. This
verifies PWT5.

Along fixed lag, the derivative is partial_s+partial_t. Solving the
sum of PWT4 and PWT5 for P yields PWT6 with the stated signs,
including `-O_source` and `+L_tilt-L_v`. The old-source term itself
is nonpositive, so its negative is a debt in that rearrangement.
Rational receiving-source moderation pays its absolute value by
C_R mass(n). Also

    D_death-F=integral m[r-log(1+r)]

lies between zero and mass(n). These estimates retain coefficient
one on F/h and add only the stated mass debts. They do not create
strictness.

## Exponential lag average

At fixed s, partial_l F(s,s+l)=-L_tilt. Integration by parts against
exp(-l/h), with the stated endpoint hypothesis, gives

    integral_0^infinity exp(-l/h)L_tilt dl
      =F(s,s)-integral_0^infinity exp(-l/h)F(s,s+l)dl/h.

This is PWT8 with coefficient exactly one. The fixed spatial base
observation remains in F(s,s); replacing it by exact-base input
before its ordered limit would change the identity. A finite lag
horizon also retains its terminal boundary term.

## Remaining obligations

The physical-weight formulation removes the future Doob source
response from the incoming pair, and the source-observation estimate
is valid. It leaves the actual tilted/current heat-loss difference
and the coefficient-one discounted balance. Infinite activity needs
its own exact limiting/summability argument. Neither the source
tradeoff nor the static ODG theorem supplies those missing steps.

