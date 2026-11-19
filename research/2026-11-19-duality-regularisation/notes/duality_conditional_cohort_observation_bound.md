# Conditional cohorts: a linear observation bound and the remaining composition interface

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: proved consequence of the new actual-law gap, with explicit
limitations on ordinary color contraction and fixed-time spatial
regularity. Independent audit requested.

Primary input: `challenge_actual_law_forecast_power_gap.md`, blob
`313608cd14c93c4b315d7c86b9baedff3897aed7`, and the moment-free actual
chain rule `duality_actual_history_forecast_chain_rule.md`, blob
`bb632972dbebb263347657c1781e4b8b36f2831e`.

## 1. Conditioning is only on original past information

Fix a deterministic restart t0 and a standard Borel record A measurable
with respect to the actual history at t0. Disintegrate the finite
continued path law as

    P=int P^a beta(da),             beta(Aspace)=M.

Every P^a is a probability conditional law. For beta-almost every a,
the shifted kinetic martingale identities, predictable even row bounds,
and exact compensator convention survive this conditioning. This follows
by conditional expectation of a countable determining family of stopped
martingale tests. No event depending on future survival is used.

Consequently the q=2 maximum-gap theorem applies on every such cohort,
with the SAME constants. Let P_t^a be its phase law at time t. For
`t-t0>=theta h`, where `theta=2eta/kappa` is the theorem's structural
entry time, it gives

    int omega(u) W int [S_(hu) P_t^a]^2/[J S_(hu)P_t^a]
                                       <=(1-eta)F_delta(h). (K1)

This remains true with an arbitrary additional initial phase prior
inside each cohort. A stopping-time restart may be treated by the same
conditional stopped-martingale argument when its shifted record is
specified; no strong Markov assumption is needed merely to condition
the characteristics of the already existing law.

## 2. Signed input weights give a genuine linear operator estimate

Let chi be any real L2(beta) initial weight and set

    mu_t=int P_t^a beta(da),
    mu_t^chi=int chi(a)P_t^a beta(da),
    f_c=S_c mu_t, g_c=J f_c, f_c^chi=S_c mu_t^chi.

The signed measure mu_t^chi has finite variation by Cauchy--Schwarz.
At each output point, apply Cauchy--Schwarz in a using the positive
weights `g_c^a=J S_cP_t^a`:

    [int chi(a) f_c^a beta(da)]^2/[int g_c^a beta(da)]
       <=int chi(a)^2 (f_c^a)^2/g_c^a beta(da).

Integrate in the output and forecast parameter and use (K1). The
result is

    W int omega(u) int (f_(hu)^chi)^2/g_(hu)
         <=(1-eta)F_delta(h) int chi(a)^2 beta(da).       (K2)

This is a uniform bound for a LINEAR observation operator on initial
signed weights, for every original past cohort. It is stronger than
merely applying the scalar maximum-gap theorem to the total mixture.
No density or moment of the initial conditional laws is required.

For an immutable original bit I with prior probability pi, choose
`chi=I-pi`. If `u_c=S_c mu_t^I/f_c`, (K2) becomes

    W int omega(u) int [f_(hu)^2/g_(hu)](u_(hu)-pi)^2
         <=(1-eta)F_delta(h)M pi(1-pi).                  (K3)

The original color has not been reselected at a receiving point.

## 3. Why (K2) is not yet an iterated color-contraction inequality

The output norm in (K2) uses the POTENTIAL reference `J S_c mu_t`.
The input norm for the next physical cohort uses its ORIGINAL measure.
These are different references. At c=0, J corresponds to an artificial
velocity reset. At c nonzero, keeping the observed forecast coordinate
fixed while shifting the observed velocity corresponds, before
observation, to the original phase displacement `(-cw,w)`.

Thus one cannot compose (K2) at successive physical times by silently
substituting its output potential as the next actual phase law. Nor can
one replace its left side by the ordinary prediction norm
`int f_c(u_c-pi)^2`: its density multiplier is `W f_c/g_c`.
The uncolored theorem gives an upper bound for this multiplier in
integral, not a uniform positive lower bound on the part carrying a
particular color variance.

This distinction can be seen within the exact original class. Start a
constant-row symmetric stable kinetic process at either `(X,V)=(-1,0)`
or `(1,0)`, with equal immutable color masses. Observe at physical age
`t=theta h`, and let h tend to zero. For every |c|<=h, the forecast
increment `X_t-X_0+cV_t` tends to zero in probability at scale
`h^(1+1/sigma)`, and so does the Gaussian output error. The estimator
given by the sign of the observed forecast therefore recovers the
initial bit with error tending to zero. Its ordinary posterior
prediction variance tends to the full input variance 1/4.

Nevertheless (K3) has the same strict factor `1-eta` at every h.
The strict gain is in the displayed potential-weighted norm, not a
uniform loss of the bit's ordinary predictability. Both initial
positions lie in one fixed compact set, and this example uses one
constant original row. It does not rule out a comparison on a physical
strip long enough to communicate between those positions; it rules
out the immediate norm substitution needed for a naive scale iteration.

## 4. A fixed-time spatial-density implication would be false

There is a further important scope restriction. The repository's HPS
theorem is
`research/2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md`,
blob `8f244906d70a0c2a365decf155a6e44f2c2261c4`, independently audited
at blobs `e46d8b275a618e469bc8e4825b1a031e2ffdcf5f` and
`1fc903ca6bb5f8b6101983b27b4e517ccd49129c`.
The complete source and both audits were read for this application.

Its actual nonkinetic resonant law Y has purely singular operational
spacetime occupation. By disintegration, for almost every operational
time u its one-time marginal is carried by a Lebesgue-null set (on the
circle, and hence on its periodic lift to the real line).
Choose one such positive deterministic time u*. Set

    T=[(1+sigma)u*]^(1/(1+sigma)),
    c(t)=T-t, tau(t)=int_0^t c(s)^sigma ds.

Then `tau(T)=u*`. HPS's literal focal lift and its terminal extension
give an actual conservative kinetic law with the same fixed stable
bounds, smooth compact initial phase density, and

                              X_T=Y_(u*).               (K4)

Therefore its spatial marginal at the deterministic focal time T is
singular. The new forecast maximum-gap theorem and (K2) apply to this
law and all its original past cohorts as well.

This is not a counterexample to spatial OCCUPATION regularity: HPS
separately gives a spatial density at preterminal times, bounded by
`C/(T-t)` in its one-dimensional example. It is also not a counterexample
to the original classical Holder theorem. It shows that any successful
bridge from (K1)--(K3) must retain physical-time integration or the
native full-strip structure; a pointwise-in-time spatial-density
conclusion cannot be deduced under the stated general hypotheses.

## 5. Prior two-color work and a concrete unresolved task

The relevant existing guards were checked before proposing (K2):

- NBC32, blob `7715d914075df2823ed03ce922c273fa4f9610ba`, already
  retains the exact same-row Brier coefficient/label covariance and
  pays the live-label source without a copy-score loss.
- TCH27, blob `23c4a61bf3d7e1a924e3880cc9b2c9ed1e13631a`, already
  tensorizes original-color affinities. Its critical clock sums over
  the copies, so powers alone do not improve the scalar comparison.
- TCQ28, blob `69fb5269ecd20649d25372794ee161f3ea216877`, rules out a
  generic pure two-color zero-axis convex-birth completion without
  additional native structure.
- FQS, blob `7bcbec636dcbc3e14fd894529466f6a7068a99f7`, retains the
  failure of separate-row exponent-one perspective minima to pay the
  complete signed colored current.

The new exact resource is the conditional linear estimate (K2), for
the actual original future of arbitrary past records. A next useful
lemma would compare its potential-weighted norm with the native
ordinary color variance on the SAME physical-time population, using
the original receiving-curvature and material-derivative budgets.
That comparison must retain the inverse-forecast shift `(-cw,w)`;
replacing it with an actual terminal velocity reset would change the
reference measure and is not authorized by (K2).
