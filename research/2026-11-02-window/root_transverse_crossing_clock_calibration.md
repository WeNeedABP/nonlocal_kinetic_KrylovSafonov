# Calibration: intrinsic clocks can jump while the kinetic phase is continuous

Date: 2026-11-02. Author: /root; independently checked by
/root/signed_current. Status: proved auxiliary calibration. This is
NOT a counterexample to PCA, the whole-graph failure law, or the
unrestricted classical Holder target.

## Statement and scope

Let L be a real symmetric Levy martingale with Levy density
`c |w|^(-1-sigma) 1_(0<|w|<R)`, where 0<sigma<2. Set
`V_t=v0+L_t` and `X_t=X0+int_0^t V_s ds`. Take X0 independent
of L with a smooth bounded probability density. The phase Z=(X,V)
is a constant-row kinetic Markov process. On a fixed compact time
interval let C count positive transverse crossings of X=0 having
V>=delta, where delta>0.

Then C is an intrinsic adapted increasing cadlag clock with C_T in
L2. It has no fixed-time atoms. Its jumps occur at continuous phase
points, and its probability of being nonzero can be positive. Its
characteristic is supported on X=0, hence is singular to the base
characteristic of a genuine constant-rate source. In particular it
does NOT satisfy the source-characteristic premise nu_C=beta in PCA.

## 1. Finiteness and continuity of phase at counted crossings

Condition on the whole Levy path. Its jump times are countable.
The equation X_t=0 at any one of these times specifies just one
value of X0. The independent density of X0 excludes all such
values almost surely. Thus no velocity jump occurs at X=0.
At a counted crossing V is continuous and positive. Continuity
at that time makes X strictly increasing on a sufficiently small
neighborhood, so the zero is isolated and transverse.

There are only finitely many selected crossings on a compact
interval. Otherwise, between successive positive crossings the
velocity must return to nonpositive values to permit X to return
from above zero to below it. This gives infinitely many velocity
oscillations of size at least delta, impossible for a cadlag path
on a compact interval. The count is therefore cadlag. Its increments
on a segment are determined by that phase segment, with the left
endpoint excluded in the usual additive-clock convention. The
crossings can also be announced by approaches from below through
negative rational position levels.

## 2. The L2 budget

Take smooth convex approximations phi_e of |x| with
`|phi_e'|<=1` and nonnegative phi_e'' of total mass 2 concentrated
near zero. The finite-variation chain rule for X and the product
rule give, exactly,

`V_T phi_e'(X_T)-V_0 phi_e'(X_0)
 = int_0^T phi_e'(X_t) dL_t
   + int_0^T V_t^2 phi_e''(X_t) dt`.

There is no product jump or covariation term because phi_e'(X)
is continuous of finite variation. The martingale integrand is
bounded by one and
`d<L>_t=dt int_(|w|<R) w^2 c|w|^(-1-sigma) dw`.
The endpoint terms and the martingale integral have uniformly
bounded L2 norms. Consequently the nonnegative last integral is
uniformly L2 bounded.

Around any finite collection of transverse roots use the local
change of variables x=X_t. Each selected root contributes in the
limit `2 |V_tau|`; disjoint sufficiently small neighborhoods can
be chosen. Fatou, first for these finite collections and then for
their increasing exhaustion, gives an L2 bound for the sum of
the absolute crossing velocities. Since each selected velocity
is at least delta, `C_T<=delta^(-1) sum |V_tau|` is L2. No identity
for the complete limit of the smoothed occupation term is needed.

## 3. Nontriviality and characteristic mismatch

For example let v0=2delta. For sufficiently small T, Doob's
inequality gives positive probability to
`sup_(t<=T)|L_t|<delta/2`. Choose a smooth initial density supported
in a suitable strictly negative interval contained in
`(-3delta T/2,0)`. On the displayed event X increases to positive
values by time T, with velocity at least 3delta/2, and crosses
zero once. Thus P(C_T>0)>0.

Independence gives
`rho_(X_t)=rho_(X0)*Law(v0 t+int_0^t L_s ds)` and hence
`||rho_(X_t)||_infinity<=||rho_(X0)||_infinity`.
In particular P(X_t=0)=0 for every deterministic t: C has no
fixed-time jump. But the expected clock measure is carried by
X=0 and is nonzero. A genuine constant-rate source has base
measure `lambda dt Law(X_t)`, which assigns this set zero mass.

## Consequence for the actual continuation

JGI identifies all physical jumps of the PCA source clock. The
remaining clock may only jump when physical phase is continuous.
The inference that such jumps are impossible merely because the
phase has a pure-jump velocity generator is FALSE, even with
intrinsicness, L2 moments, Markovity and no fixed-time atoms.
To prove the actual remainder continuous one must exploit its
specific source characteristic, source-layer construction, or
a uniform time-partition estimate. The calibration has a
different characteristic and proves nothing against those
stronger premises. It has bounded jumps and does not satisfy
the unrestricted target's full-range lower bound.
