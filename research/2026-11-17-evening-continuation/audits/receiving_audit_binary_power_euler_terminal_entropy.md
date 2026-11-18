# Independent audit of binary-power Euler terminal entropy

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Identifier: **EGE28-AUDIT**, version 1.
Verdict: **NO_GAP_FOUND** in the stated terminal and conditional scope.

## Sources inspected

Audited `notes/material_binary_power_euler_gradient_terminal_entropy.md`,
EGE28 v1, blob `32b8f595131a6c3a2f670c681406d44cdedff045`.
I also read the complete NTE28 v1 dependency,
`notes/material_native_compensator_terminal_entropy_payment.md`,
blob `2e852ea208ba6e584b5c29e85033314994668c4b`, including its
continuity, true-stop, and genuine-future-test qualifications.

## 1. Euler gradient and the entropy cancellation

For R=P[u(1-u)]^p, 0<p<=1/2, direct differentiation gives

    beta_i=[u0 u1]^p[(1-2p)+p/u_i],
    r_i=P_i beta_i/R=(1-2p)u_i+p.

The r_i sum to one and are the convex mixture
(1-2p)u+2p(1/2,1/2). Therefore

    sum_i (P_i beta_i/R) log beta_i
        =log([u0 u1]^p)+D_KL(r||u)
        <=-p log 4.

The direction of the KL convexity inequality is correct. In
particular, the nonsingular part of the degree-one gradient is
necessary; discarding it would not preserve this cancellation.
At p=1/2 the displayed bound is an equality pointwise.

On the joint probability space with total source mass M, the
mean of the actual terminal Euler test is E/M. Integrating the
pointwise estimate and subtracting log(E/M) gives exactly

    Ent(X/(E/M))<=log(4^{-p}M/E).

No reciprocal p is introduced.

## 2. Bounded feature weights

For X=a_i beta_i(Q), 0<=a_i<=delta, the identity
X log X=a_i beta_i log a_i+a_i beta_i log beta_i
gives the weighted entropy bound. The first integrated summand
is at most log(delta) E; this remains true when delta<1, where
the logarithm is negative. At a_i=0 the convention 0 log 0=0
is legitimate. The second summand uses the output densities
Q_i exactly, so there is no change of normalization or law.

The weighted mean remains E/M. The resulting upper bound
log(delta 4^{-p}M/E) is nonnegative because
E<=delta 4^{-p}M.

## 3. Critical moment and compensator Holder payment

For r=1/(1-p), the power of u_i in u_i beta_i^r cancels:
1+(p-1)r=0. The remaining factor is

    u_(1-i)^{p/(1-p)}[(1-2p)u_i+p]^r<=1.

Summing gives the claimed uniform upper bound two. In the
weighted version, a_i^r<=delta^{r-1}a_i and
sum int Q_i<=delta M give 2 delta^r after normalization by M.

NTE's continuous-compensator moments imply for q=1/p>=2,

    ||K_H||_q<=C B q (epsilon/B)^{1/q}.

For noninteger q, interpolate the adjacent integer moments;
the single power of epsilon is retained before taking the
q-th root. Holder with the critical Euler moment then yields
exactly C delta B p^{-1}(epsilon/B)^p. The constant is uniform
over the stated p range.

## 4. Exact conditional scope

NTE applies only when the actual source test is a nonnegative
submartingale with the declared terminal Euler test. Under
that premise the first NTE inequality is conditional projection
against a continuous predictable increasing measure; its
entropy inequality gives EGE7 with the actual terminal mass E
when M=1.

EGE28 correctly does NOT infer that a moving optimizer is such
a test, that multiplying a Gaussian phase test by a live
coordinate preserves its submartingale property, or that a
near-cap killed population has the same terminal mass. Its
receiving and phase/label cross-term limitations are explicit.

The NTE continuous-increasing-process qualification is also
retained. No strong jump-BMO assertion or unpriced reset is
used.

All stated algebraic bounds and their conditional application
check. No repair is requested; the native current bridge and
the authoritative target remain unresolved.

Fixed active deadline: 2026-11-18 04:39:15 UTC.
