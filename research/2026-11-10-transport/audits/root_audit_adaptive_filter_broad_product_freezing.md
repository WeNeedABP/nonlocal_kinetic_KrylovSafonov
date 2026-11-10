# Independent audit of adaptive-filter freezing from a broad product birth

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the stated auxiliary-law scope**.

Exact source:
../notes/adaptive_curvature_filter_and_broad_product_spatial_freezing.md,
blob 7b7409149777fa906e89c2623d6e64a97a5cd96a (AFZ).

The complete source was read. I reconstructed the curvature decay,
adaptive accepted radius, killed quadratic estimates, broad initial
localization, and the continuation from a past event. These checks
also use the independently audited FZL v2
0ae8e9856ab29e6e8f2c60aa0380b34a9184556e and its exact rational field.

## 1. The full curvature estimate and adaptive receiver

For U_a(v)=a/(a^2+v^2), with a in a fixed compact subset of [1,infinity),
the full absolute Cauchy curvature is at most C/(1+v^2).
For large |v|, marks |w|<=|v|/2 see U''=O(|v|^-4), giving
O(|v|^-3) after integration. On the complement, the receiving density
integral uses nu<=C|v|^-2 dw and int U_a=pi, giving O(|v|^-2).
The outgoing term is O(|v|^-3). On a compact v-set use the uniform
C2 and bounded-function bounds. No tail is dropped.

The curvature is strictly positive at every v: U_a(v)>0 while
U_a(v+w)+U_a(v-w) tends to zero as |w| grows. Hence the adaptive
tolerance is positive everywhere. Since U_a is comparable to
(1+v^2)^(-1), its ratio to the adaptive tolerance satisfies r/U<=C/M.

Solving the sublevel filter gives exactly AFZ7. Its denominator stays
positive for all v when M is large, and
A(t,v)^2<=v^2+C(1+v^2)/M. Truncating that interval by [-R,R] can only
decrease the receiver's second moment. The normalized rate remains
exactly M everywhere and its literal second moment satisfies AFZ8.

The field solves the original equation exactly on the fixed buffered
interval, and the controlled even base keeps its stated structural
bounds. The new finite filtered operator is a separately identified
auxiliary control; it is not asserted to be increment-even.

## 2. Both quadratic estimates retain their actual exits

The bounded scaled test psi_B is quadratic through [-2B,2B].
Its full even Cauchy base action is O(B), by stable scaling of the
absolute paired difference. If B>=R, all reset receivers lie in its
quadratic part. If B<R and the sender lies inside B, the accepted
radius bound places all receivers inside 2B for large M.

Consequently J psi_B<=-(M/2)v^2+C before the true exit. Adding
cM psi_B with c=1/2 yields AFZ11. The exponentially weighted stopped
Dynkin formula gives a nonnegative true exit term. Dropping that
term gives the killed expectation AFZ12; this does not bound the
unrestricted stable velocity's second moment.

These formulas also hold with a starting-time event multiplying the
expectations, by conditioning first on the full starting record.
This is the only conditional continuation used later.

## 3. The broad initial product is handled without a free restart

The initial velocity is genuinely RZ. On A_0={|V_0|<=KR}, with
K=sqrt(R), it lies inside the larger stopping radius B=2KR.
The initial tail is at most C_0 K^(-beta), for any fixed positive
finite beta moment of Z. No second initial moment is required.

The complete even base driver has the conditional maximal tail
C min(1,t/b). To verify it, separate the finite marks larger than
b/4 and use their count bound Ct/b. The remaining compensated
martingale has bracket at most Ctb, and its L2 maximal inequality
has the same Ct/b bound. Evenness gives zero symmetric-truncation
drift. This proof keeps every large mark and is uniform under the
allowed adapted base controls.

Since every accepted reset lies in [-R,R], the pathwise last-reset
identity implies sup|V|<=KR+2sup|D| on A_0. Thus the probability of
the actual exit from B before t_0 is at most Ct_0/(KR). This separate
estimate is necessary; the initial quadratic size alone would not
give a small exit probability.

For t_0=12 log(R)/M and M=R^2, the killed quadratic term is bounded by
C(KR)^2 exp(-Mt_0/2)+C(KR+1)/M=O(R^(-1/2)).
On the past event A=A_0 intersect {tau_B>t_0}, the initial spatial
movement is bounded pathwise by B t_0=O(log(R)/sqrt(R)).

The law, field, and generator do not change at t_0. Applying the
ordinary stopped quadratic identity at L=sqrt(R), multiplied by the
already measurable event A, gives AFZ20--21. The initial test is
bounded by C V_(t_0)^2, including states already outside L. Such
states have immediate stopping time and their initial test remains
on both sides of the inequality; they are not discarded for free.

The subsequent true exit probability is O(R^(-1/2)), and the
stopped velocity-square occupation is O(R^(-3/2)). Combining these
with the two explicitly paid exceptional events and the initial
spatial displacement proves AFZ22. It is convergence of the whole
spatial path in probability on a fixed physical horizon.

## 4. Native work and interpretation

The same-branch identity gives
JH+J|Delta W|<=2M delta=2eta_0 A_alpha.
The chosen eta_0 is small enough to absorb this into the original
folded coercivity while retaining positive curvature and actual
absolute reset-jump losses.

For this explicit field, all raw values lie between alpha^2 and
2alpha^2 globally. The direct Dynkin identity
|Delta W|=2(Delta W)_+-Delta W therefore yields O(alpha^2)
total absolute reset work, independently of the broad initial
velocity and receiving radius. The base curvature and time/collision
terms have the same pointwise order. The full bracket is O(alpha^4):
base increments give this order directly, and the reset square is
bounded by C alpha^2 times its paid absolute jump sum.

A fixed original product-source count is allowed by the same
actual postjump product identity as in FZL24. The high-rate count
is not silently substituted for it. No uniform-in-R moment
estimate from the fixed-receiver PFA theorem is used.

Thus a broad product birth, broad proposals, rate R^2, and a
curvature-absorbed tolerance still do not force spatial mixing
for this auxiliary class. The exact original PDE is retained
throughout, but the example has only the native bit I=0. It is
not a two-anchor counterexample, a failure of the authoritative
Hölder estimate, or a proof that every possible controlled
communication strategy fails.

The exact remaining issue is a receiver or communication argument
using additional genuine two-color native information. The source
states that limitation correctly.

Written through the functioning GitHub connector after the local
executor outage. No numerical computation is claimed.
