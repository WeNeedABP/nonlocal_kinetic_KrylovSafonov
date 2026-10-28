# Increasing row windows retain a global square budget in actual-law limits

Date: 2026-10-28. Author: `/root/row_budget`.
Status: written auxiliary candidate; separate reconstruction requested.
This note isolates the class-closure step. It does not assert that the
unrestricted MRP approximation preserves the row class.

## RWC1. Precise hypotheses

Let L_n tend to infinity, let B<infinity, and fix d,sigma,lambda,Lambda
and a finite horizon T. For each n let a_n(w) be deterministic, even,
and in [lambda,Lambda]. Let an actual conservative kinetic law have
X_n'=V_n, no continuous velocity martingale, zero symmetric drift, and
predictable even control k_n(t,omega,w) in [lambda,Lambda]. Suppose

    sup_(r>0) integral_(r<|w|<exp(L_n)r)
             |k_n(t,omega,w)-a_n(w)|^2 |w|^(-d)dw <= B
                                                       (RWC1.1)

for dt times P_n-almost every (t,omega). A countable set of rational
log-window endpoints suffices, by monotone approximation, to choose
one simultaneous full-measure set. Suppose initial phase laws have one
uniform beta moment, 0<beta<min(1,sigma). An initial finite tag may be
retained in each filtration.

Arbitrary preassigned kinetic blowup radii r_n can be included by replacing
a_n(w),k_n(w) by a_n(r_n w),k_n(r_n w): RWC1.1 is unchanged because
the measure |w|^(-d)dw is dilation invariant. From now on these
replacements, if any, have already been made.

There is a joint actual-law subsequential limit with deterministic
baseline a in [lambda,Lambda], an even predictable control k_t(w) in
the same interval, and

    integral |k_t(w)-a(w)|^2 |w|^(-d)dw <= B
                                    for dt times P-a.e. (RWC1.2)

The limiting X'=V and velocity characteristics remain the same stable
class. In particular, RGL applies to exclude an immutable nontrivial
position-time label in this limit.

## RWC2. One fixed compact space for every increment control

Put

    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw,
    U={u in L_infinity(m): lambda<=u<=Lambda, u even}.

The measure m is finite, L1(m) is separable, and U is weak-star compact
metrizable. Every a_n belongs to U. Pass to a subsequence a_n->a in U.
For each R>1 the annulus A_R={R^(-1)<|w|<R} has finite logarithmic
measure, and weak-star convergence in U implies weak L2(A_R,dmu_log)
convergence: an L2 test times dmu_log/dm belongs to L1(m) on A_R by
Cauchy--Schwarz and bounded annular density ratios.

Consequently the function

    F_R(a,u)=integral_(A_R)|u(w)-a(w)|^2 dmu_log(w)

is lower semicontinuous on U x U. Equivalently it is the supremum of
continuous affine forms obtained from

    ||u-a||_2^2 = sup_g [2 integral (u-a)g - integral g^2]

using a countable L2-dense set of tests g. This representation proves
the lower semicontinuity without assuming pointwise convergence.

## RWC3. Closed support of the relaxed measures

Retain the relaxed control measure

    eta_n(dt,du)=dt delta_(k_n(t))(du)

jointly with the tagged phase path, as in MRP4. Tightness of the phase
path follows from the uniform beta moment and stable stopping-time
increment bound; eta_n lies in the compact set of measures on
[0,T] x U with time marginal dt. On a joint representation take a
subsequential weak limit eta. The baseline a_n is deterministic.

Fix R>1. Once L_n>2 log R, every control used by eta_n has F_R(a_n,u)<=B.
Define a finite measure on U x U by

    Pi_n=E integral_0^T delta_(a_n)(da) eta_n(dt,du).

Weak convergence of the retained random measures gives Pi_n->Pi, where

    Pi=E integral_0^T delta_a(da) eta(dt,du).

The set C_R={(a,u):F_R(a,u)<=B} is closed. Since Pi_n(C_R)=T eventually,
the closed-set Portmanteau inequality gives Pi(C_R)=T. Thus eta is
almost surely supported, for almost every time, on F_R(a,u)<=B.

Use R=2,3,... and take the intersection of the countably many full-measure
sets. Monotone convergence in R gives

    integral |u-a|^2 dmu_log <= B
                              for eta-almost every (t,u), a.s. (RWC3.1)

The order matters: one first fixes R, passes n, and only then lets R
increase. The finite-window classes have no uniform total budget before
the limit.

## RWC4. Predictable barycenters and actual martingale passage

Disintegrate eta(dt,du)=dt q_t(du), choose the predictable version by
left time averages as in MRP4, and set k_t=integral u q_t(du). Annular
conditional Jensen gives

    integral_(A_R)|k_t-a|^2 dmu_log
       <=integral q_t(du) integral_(A_R)|u-a|^2 dmu_log <=B.

The countable monotone limit proves RWC1.2. The same conclusion holds
after conditional averaging of k_t on the current phase point. This
last averaging is optional and does not assert Markov uniqueness.

For completeness, on compact smooth phase tests phi the map

    (z,u) -> v.grad_x phi(z)
              +(1/2) integral delta_w^2 phi(z) u(w) nu(dw)

is jointly continuous and bounded. Divide the second difference by
1 wedge |w|^2 and use its continuity in z in L1(m). Under convergent
cadlag paths, state convergence holds at almost every time, while eta
has atomless Lebesgue time marginal. The test martingale identities,
including bounded tests of the past control history and the initial
tag, therefore pass to the limit. The barycenter is the resulting
predictable compensator multiplier. The estimate

    integral_(|w|<epsilon)|w|^2 k_t(w)nu(dw)
                      <= C epsilon^(2-sigma)

excludes a hidden Brownian velocity covariance. The transport integral
passes by the same path compactness and identifies X'=V. These are the
MRP4 arguments, with the extra closed constraint now retained.

## RWC5. Finite testing-channel removal is harmless

The LSP channel has ordinary density J(w)=c(1+|w|)^(-d-sigma),
0<c<=lambda/2. Put j(w)=J(w)|w|^(d+sigma). It is deterministic, even,
and 0<=j<=lambda/2. Removing this channel changes the control and
baseline simultaneously to

    k_n^new=k_n-j,  a_n^new=a_n-j.

Both remain in [lambda/2,Lambda], and their difference is unchanged.
The bounded no-selected-jump likelihood preserves every pointwise
control constraint, the initial tagged law, and tightness. Thus RWC
applies to LSP's removed-channel laws if their input laws really had
RWC1.1. One must not leave the baseline unchanged and charge j across
infinitely many scales without checking its budget.

## RWC6. What remains before a row-window Holder theorem

RWC plus RGL proves the following conditional implication: no family of
actual row-window laws can satisfy LSP1's sharp near-binary hypotheses
with alpha_n->0, L_n->infinity, and nontrivial label masses. LSP supplies
the limiting visible label; RWC supplies its global budget; RGL excludes
that label. All three use the same actual path/control limit.

What is NOT supplied here is that failure of a uniform classical Holder
estimate in the row-window class creates such laws while keeping its
controls in that class. The inherited LSP application uses MRP, and
MRP uses unrestricted TVA. An arbitrary Pucci selector generally leaves
the row budget. A valid closure must instead construct the sharp laws
from the original failing classical equations or establish a constrained
approximation for the convex row-control class. This is the first
unpaid bridge; no new Holder theorem is claimed in this note.

Sources: sharp_profile_relaxed_martingale_realization_20261027a.md (MRP4);
limiting_spatial_label_partition_20261027a.md (LSP);
row_global_budget_label_rigidity.md (RGL).
