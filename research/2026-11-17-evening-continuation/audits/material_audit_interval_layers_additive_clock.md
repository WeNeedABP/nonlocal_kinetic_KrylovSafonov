# Independent audit: interval layers, additive monotonicity, and conditional clock

Date: 2026-11-18 UTC. Auditor: `/root/material_time`.
Identifier: **RLC28 audit**, version 1.
Verdict: **NO_GAP_FOUND in the identities and explicitly conditional implications.**

Audited source:
`../notes/root_interval_risk_layer_identity_and_additive_monotonicity.md`,
version 1, blob `44fb5911d5e5bb8cbd486ddece4d769bcc45f75b`.

## 1. Exact layer identity

The layer formula for each positive-part loss is valid for arbitrary
finite measures, including atoms. After changing variables in the
second loss, the objective is the lower integral of the increasing
function M1(ell-r) plus the upper integral of the decreasing function
M0(r). A single crossing therefore selects their pointwise minimum.
At an atom the one-sided values affect only a null set of levels.
The endpoint cases have the same ordering. This independently
reconstructs RLC2.

The source correctly distinguishes this static layer identity from
a physical decomposition into independent binary source laws.
The true threshold crossings remain in its time derivative.

## 2. Finite-step additive-law theorem

For an observer who additionally knows the independent increment
variable W, every decision may be written d_W(Y) after shifting back
the observed increment. Conditional on Z,U,N, joint convexity in
the live coordinates and the decision gives a lower bound by the
loss of the two conditional means. The conditional mean of U' is
the one from RLC3 because the observation noise is independent of
the transition randomness. The mean of d_W(Y) depends only on Y,
because W is independent of the hidden initial state and noise.

The common decision set is convex, so that averaged decision is
admissible. Coordinate monotonicity then compares the conditional
mean of U' with U. Revealing W can only lower the new risk, which
gives precisely the direction in RLC4. The proof works with
epsilon-minimizers and does not require a unique decision.

A state-independent kinetic increment over a time interval is
additive in the free chart, with the full noise path included in W.
Actual bounded coordinate submartingales give the required
conditional mean inequality. The same proof does not apply to
hidden-state-dependent increment distributions. The source states
that boundary accurately and does not claim a quantitative
fractional-score reserve from this monotonicity theorem.

## 3. Source-score measure and common selection

Every allowed threshold is at least ell-delta. Since the two
coordinates are disjoint, at most one loss is nonzero and that loss
is at most 2delta-ell=e. The normalized source/output measure is
therefore dominated by the actual source times the Gaussian noise.
It has mass E. The same Gaussian exponential-moment and truncation
proof as in audited FLC28 gives RLC7.

Balanced active tail masses and disjointness also give
2m_y<=mu_y(1), so normalized E<=mu(1)/2 as claimed.
The covariance derivative is exactly the source Gaussian
second-derivative identity multiplied by the current optimizing
loss. It must use the same active envelope derivative as the
native current. The note expressly retains that requirement and
the nonsmooth/corner alternative instead of differentiating two
independently optimized terms.

Thus RLC9, if proved with its full current and weighted error, really
would imply FLC28's deterministic logarithmic covariance
propagation. This audit does not supply RLC9.

## 4. Native faces and exact scope

The initial ideal labels give e times the ordinary Gaussian overlap.
Coordinate Lipschitz continuity pays the initial O(alpha) errors
after normalization by e. At the fine face an admissible endpoint
decision kills every good loss if only one coordinate is present.
The same e bound pays bad Gaussian noise. The exact anisotropic
position estimate already repaired in FLC28 supplies the required
kinetic support gap.

True zero-feature receivers have zero loss for every decision.
Their original sender loss remains in the complete generator;
there is no new removal term to erase or normalize.
The source keeps these conventions.

The general several-height state-dependent-row current remains a
separate mathematical obligation. Neither the layer representation
nor the additive-law theorem discharges it. A contrary current
diagnostic would not invalidate the conditional implications audited
here. No repair requested.

Sources checked at their use points: IKT28 v1
`0a198ac6b3e9c6d9287ebe4e779022cd0bef0828`; FLC28 v2
`293c164493fe52c2a5ad313c9d32cfc1dc6e42a0`; SBR28 v1
`9cebeda3f0951d201b2f6ed53ee7a56c8be97306`.
The two-source OIC claim is not used to infer the general current
in this audit.
