# Independent audit of the density-concentration overlap obstruction

Date: 2026-11-09 UTC. Auditor: `/root/native_regularization`.
Source: `../notes/density_concentration_excludes_unconditional_overlap_closure.md`,
blob `608d3d3f357e9812cceba2e27099e07b5387e72e` (DCO).
Verdict: **NO_GAP_FOUND in the precise unconditional-current scope**.

The finite-shell invariant-density sequence is used as the inherited
input specified in DCO1. I read the current-window reconstruction
`root_audit_finite_shell_invariant_input.md`; this review does not claim
a second fresh reconstruction of that entire older construction. The
new lift, fine/coarse comparison, and corrected-functional contradiction
are independently checked below.

## 1. Singularity implies the required sublinear integral limit

For a singular limiting probability choose an open U of Lebesgue measure
at most epsilon whose limiting mass exceeds `1-epsilon`. Portmanteau
gives `limsup mu_N(U^c)<=epsilon`. Concave Holder separately on U and
its complement yields

    limsup int f_N^p
      <=epsilon^(1-p)+(2pi)^(1-p)epsilon^p,  0<p<1.

Thus DCO1 follows. Weak convergence alone is not being confused with
L1 convergence or with pointwise concentration: singularity of the
limit is the essential extra premise.

## 2. Real velocity lift and actual kinetic law

A nonnegative smooth compact partition function chi with
`sum_k chi(theta+2pi k)=1` exists by the construction in DCO. The
lift `chi(v)f_N(v mod 2pi)` is a smooth compact probability density,
with circle projection exactly f_N. Its compact support is independent
of N, although its density bound need not be.

The real velocity generator has the same periodic row and full stable
tail. For each fixed N, take the additive part equal to `a-e` on
the finitely many shells and a elsewhere. It dominates the constant
stable lower bound. The residual `e(1+cos(n_j v))` on each shell is
nonnegative and has finite total rate. Interlacing therefore gives
the asserted conservative Feller law. Projecting that generator onto
periodic tests gives exactly the circle law. Its uniqueness and the
invariant initial projection prove DCO2 at each physical time.

The independence of X_0 from the velocity path is legitimate because
the row is x-independent. Conditional on that path, X_t is a translate
of the fixed smooth initial position density. Velocity absolute
continuity can be seen directly after the last finite proposal: the
remaining additive increment has a density, and the independent
proposal process has no event exactly at a fixed terminal time. At
time zero it is part of the initial construction. Disintegrating with
respect to the absolutely continuous terminal velocity then gives a
full phase density. No uniform phase-density bound is claimed.

The common compact initial support and the even stable upper bound
give a uniform tail for the velocity path supremum on each fixed
finite horizon. Integrating that tail gives every exponent
`0<beta<min(1,sigma)`. The inequality
`sup|X_t|<=|X_0|+T sup|V_t|` gives the phase moment used for coarse
tightness. This avoids an illicit first-moment assumption when
`sigma<=1`.

The independent fair tag remains independent under the common law
and every tag-blind observation. Its Bayes risk is exactly one
quarter throughout; there is no shrinking native risk premise.

## 3. Fine absolute overlap and all real velocity cells

First Holder in x gives the bound with the velocity marginal of the
reference weight. Its periodization is bounded because its tail has
power k>1. For almost every circle coordinate, stationarity gives

    p_N(t,theta+2pi j)=f_N(theta)c_j(theta),
    c_j>=0, sum_j c_j=1.

Holder for this countable sequence gives

    sum_j omega_v(theta+2pi j)^(1-p)c_j(theta)^p
      <=[sum_j omega_v(theta+2pi j)]^(1-p).

Multiplying by f_N^p and integrating proves DCO4 uniformly in
physical time. It does not require a stationary probability on the
real line or a moment bound uniform as T tends to infinity.

For fixed N,t, the true full-phase law has an L1 density and the
genuine kinetic kernels form an approximate identity. The elementary
power inequality and Holder against the probability reference weight
therefore prove the identity-copy fine trace. The bound
`0<=E_N<=2^(-p)` supplies dominated convergence in each fixed physical
time strip. There is no exchange of the N and copy-age limits in
this step: copy age is removed first for each fixed N.

## 4. Structural coarse floor

On one fixed initial physical strip, the uniform phase moment supplies
a compact K containing at least half the law's mass. At one fixed
positive copy age, the genuine full-phase copy is continuous and
strictly positive. Its minimum on the compact set `O-K` is positive
for any fixed compact observed O. The copied total density and the
reference weight therefore give a uniform positive lower bound on
the weighted absolute overlap over O. Integrating the fixed initial
strip proves DCO5. This e_* does not depend on a later larger physical
horizon, which is the necessary quantifier in the final argument.

## 5. Corrected-functional contradiction and its exact scope

Integrating DCO6 against `exp(-ct)` gives the physical faces

    exp(-cT)E_N(T,tau)-E_N(0,tau)+c Ebar_N(tau).

Only the initial face is discarded. Using `Ebar<=Sbar/kappa`, the
uniform bound on E_N, and the positive part of the error gives the
Gronwall factor and terminal remainder displayed in DCO8. The fine
upper bound uses a liminf; selecting an approaching sequence of legal
positive copy ages is sufficient because the clock is integrable and
the other error bounds hold on the full interval.

Choose T once, after fixing the structural constants, so that the
weighted terminal remainder is small compared with `kappa e_*`.
Then send N to infinity. DCO4 and the stated positive-error hypothesis
force the fine and error contributions to zero, contradicting the
coarse floor and `S>=kappa E`.

The uniformity in the subsequently chosen physical horizon is a
load-bearing hypothesis of this method obstruction. DCO does not
silently rule out an estimate whose constants or unretained terminal
face deteriorate with that horizon. It does rule out the explicitly
stated FPRC-type, integrable-clock closure with identity-copy fine
upper trace controlled by E.

In particular, the new concave-label constructions cannot be promoted
to a full-row unconditional closure merely because they are comparable
to this absolute monomial. A native-only potential or one with fine
trace controlled by the TRUE binary risk, but not bounded by E, is
outside the contradiction. Fixed pure-vertical Student smoothing also
escapes the identity-copy fine premise. No target counterexample,
native communication failure, or mixed-transport impossibility follows.

