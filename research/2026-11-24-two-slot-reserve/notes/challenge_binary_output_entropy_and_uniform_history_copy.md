# Binary output entropy gives a uniform full-copy limit for the continuous balanced history

Date: 24 November 2026 UTC. Author: /root/challenge.
Identifier: **BOE38**, version 1.
Status: written strengthening of CRI38; independent audit pending.
The reference-law construction remains the declared application.
The abstract estimates are pointwise in the prior and may be applied
to other histories only after their listed hypotheses are verified.

## 1. Exact dependencies and improvement

CRI38, `notes/challenge_continuous_reference_history_full_current_limit.md`,
exact blob `50856a815a48fc329c774a6e8980eb6772d58f9d`, proves the balanced
RPF value limit, actual rare-source optimization, and local rare Fisher
limit. It then averages covariance amplitudes on the SAME reference law
to remove all remaining copy. Its source is preserved unchanged.

CDF38, `notes/reserve_common_slot_deficit_controls_gaussian_fisher.md`,
exact blob `56e3e78739f229fd14aea39df712f86eba7ebe15`, proves a conditional
Gaussian entropy estimate. Its independent audit is
`audits/challenge_audit_common_slot_deficit_fisher.md`, exact blob
`2a5aa679a10b2fc173c1d7ce61308c5d06a67e09`.

Retaining the entropy integrand in that proof gives a stronger conclusion
for features whose output power becomes binary. It applies even if the
feature has an order-one native deficit on a distant spectator.

For CRI's balanced continuous reference history, the ENTIRE full scaled
Fisher converges uniformly on its covariance/age rectangle to the local
rare Fisher. Therefore the integrated current conclusion holds for
EVERY observer amplitude in that rectangle. No amplitude selection is
needed. In particular this analytic step does not require the physical
prior to be independent of the observer amplitude.

## 2. Keep output entropy in the conditional Gaussian inequality

Let mu be any finite prior of mass M. Let Gamma=p Sigma, with Sigma
uniformly positive definite. For ANY measurable source input 0<=t<=1,
not necessarily a source optimizer, put

    P=K_(pSigma)mu,
    A=K_(pSigma)(t^(2/p)mu), R=A/P, g=R^p,
    H_g=int P g(-log g),

with the zero input interpreted by continuity and zero Fisher.

CDF's exact equal-mass conditional entropy identity, before its final
bound -g log g<=1-g, gives

    D(nu||pi)<=((1-p)/p) H_g.

The same Gaussian-noise moment and the same two posterior Jensen
inequalities consequently give

    p^2 int P g (grad log R)^tensor2
      <=[8(1-p)H_g+5 n p M] Sigma^(-1)                         (1)

in the positive-semidefinite order. Equivalently, contract (1) with
any vector or positive semidefinite matrix. No native near-one
hypothesis is used. In particular,

    H_g ->0 implies the entire scaled Fisher matrix tends to zero. (2)

All source and noise-moment issues are exactly those already settled
in CDF. The source-dependent factor B is at least one because R<=1.
There is no new reference law or population in (1).

Here is a useful elementary criterion for (2). Suppose there are output
sets E_p and a number q0>=0 with

    P(E_p)->q0, int P g->q0,
    int_(E_p complement) P g^r ->0                             (3)

for one fixed 0<r<1. Then H_g tends to zero. Indeed on E_p use
-g log g<=1-g, and on its complement use -g log g<=C_r g^r.
The first integral is at most

    P(E_p)-int P g+int_(E_p complement)P g,

which tends to zero by (3), since g<=g^r. This criterion requires
neither a pointwise output limit nor a density bound.

## 3. The actual far source component has vanishing output entropy

Use CRI's notation and its ACTUAL color0 minimizer s=s_r+s_s, whose
two source supports are disjoint. Every scalar optimizer satisfies
s<=t0=k/(k+1), by CDF's exact supremum argument. Normalize the far
component by

    t_s=s_s/t0<=1,
    A_s=K(t_s^(2/p)mu), R_s=A_s/P, g_s=R_s^p.

This normalized component is not asserted to minimize a different
objective. Inequality (1) applies to arbitrary inputs, so no such
assertion is necessary.

First,

    int P g_s ->M_s.                                           (4)

To see this, the bounded actual total source objective implies
int(v_s-s_s)^2dmu=O(1/k), so int s_s^2dmu->M_s by CRI's native far
fidelity. The exact power-mean lower bound and monotonicity give

    int s_s^2dmu <=N_p(s_s)<=N_p(v_s)->M_s.

Divide by t0^2, which tends to one. This proves (4) directly for the
actual coupled optimizer.

Let E_s=B_(D_s/4)(z_s). The entire far colored source is supported in
B_(3R_s)(z_s), with R_s/D_s tending to zero. Thus

    P(E_s)->M_s,
    int_(E_s complement) A_s <=C exp(-cD_s^2/p).

Holder with exponents 1/(1-pr) and 1/(pr) then gives

    int_(E_s complement)P g_s^r
       =int_(E_s complement)P^(1-pr) A_s^(pr)
       <=M^(1-pr)[int_(E_s complement)A_s]^(pr)
       <=C exp(-c r D_s^2) ->0.                               (5)

The criterion (3), (4), and (5) prove H_(g_s)->0 uniformly on CRI's
rectangle. Therefore the far component's ENTIRE scaled Fisher tends
to zero. This includes outputs outside the spectator neighborhood.
The estimate retains the same full base prior P throughout.

The unnormalized component output is t0^(2/p)R_s; its power is
t0^2 g_s and its logarithmic gradient is unchanged. The conclusion
therefore holds for the actual unnormalized source s_s as well.

## 4. The actual common slot also has vanishing output entropy

Let s1 be the actual common-slot optimizer, t1=s1/t0, and define
R1n=K(t1^(2/p)mu)/P, g1=R1n^p. CRI proves Q1->1/2 and
int v1^2dmu->1/2. Its nonnegative fidelity penalty is bounded, so
int(v1-s1)^2dmu=O(1/k). The lower bound N_p(s1)>=int s1^2dmu and
the upper bound N_p(s1)<=Q1/c now yield

    int P g1=N_p(s1)/t0^2 ->1/2.                              (6)

Set E1 to be the complement of B_(R_s/4)(z_s). Then P(E1)->1/2.
On the entire source ball B_(R_s/2)(z_s), v1 is exactly zero for small
p, because the reference backward value U remains close to +1 there.
Hence s1 is zero there too. For output y in B_(R_s/4)(z_s),

    K(t1^(2/p)mu)(y)<=K_(pSigma)(0)exp(-cR_s^2/p) M.

Integrate its pr-th power against P^(1-pr) on that ball. Holder bounds
the latter integral by its probability mass to the power 1-pr times
its volume to the power pr. Both K_(pSigma)(0)^(pr) and this volume
factor are bounded, because R_s is a fixed polynomial of k=p^(-a).
Consequently

    int_(E1 complement)P g1^r <=C exp(-c r R_s^2) ->0.          (7)

The criterion (3), (6), and (7) imply H_(g1)->0 uniformly. By (1),
the common slot's ENTIRE scaled Fisher tends to zero.

This proof does not apply the bound D_v=o(1) to the balanced common
slot: that bound would be false. Its order-one spectator deficit is
handled through the binary output-power entropy and the true Gaussian
source separation.

## 5. Mixture convexity completes the color0 Fisher limit

For any nonnegative colored outputs A_r,A_s and the SAME base output P,
put A=A_r+A_s and W=P^(1-p)A^p. For every vector e, Jensen with weights
A_r/A,A_s/A gives the exact pointwise inequality

    W |e.grad log(A/P)|^2
       <=sum_(j=r,s)P^(1-p) A_j^p
                              |e.grad log(A_j/P)|^2.           (8)

Indeed the weights after multiplying by W are P^(1-p)A^(p-1)A_j,
which are at most P^(1-p)A_j^p because p-1<0. Zero components are
handled by a limit. Thus (8) is a matrix inequality after integration.

Apply (8) to the actual unnormalized sources s_r and s_s. CRI's rare
optimizer has shrinking support and high-power norm converging to
t_*=1/(1+D). SPF's complete Gaussian-coefficient and posterior-noise
argument therefore gives the FULL rare-component limit

    p^2 int P R_r^p (grad log R_r)^tensor2 ->T(A,u).              (9)

Here R_r=K(s_r^(2/p)mu)/P still uses the entire prior. The rare source
need not independently minimize an isolated-slot objective: the proof
of (9) only uses the already proved high-power norm, the shrinking
support, and the exact Gaussian sandwiches. In particular it retains
the escaping spectator in the same base output before taking limits.

Section 3 makes the far term in (8) vanish after p^2 scaling, so the
limsup of the full color0 matrix is at most T. CRI's local actual
color0 Fisher on the common output set converges to T and is a
positive-semidefinite subintegral of that full matrix. These upper and
lower bounds prove

    p^2 int P R0^p (grad log R0)^tensor2 ->T(A,u)                (10)

uniformly on the full parameter rectangle. Together with Section 4,
this is the desired uniform ENTIRE two-slot Fisher limit. The factors
c(1-p) in the literal optimized covariance derivative tend uniformly
to one.

## 6. Consequence for the complete reference current

Every temporal covariance contraction now converges uniformly to
the derivative of f(A,u) computed in CRI. Therefore for EVERY A,
uniformly in the compact amplitude interval,

    int_I Copy_total du
       =f(A,u_a)-f(A,u_b)+o(1).

CRI's value limits, exact full-tail current identity, material bound
CkD_p=o(1), and full native energy bound give

    sup_A |int_I epsilon P_Q(p,A,u)du| ->0,
    k int_I E_native du ->0.

The enhanced integrated Fisher demand remains uniformly positive by
the spanning common-source geometry. Thus CRI's reference comparison
holds without selecting amplitudes. All physical receiving responses
are still included through its exact chain rule.

The same analytic argument is pointwise in any family of finite priors
and fields satisfying the following uniform hypotheses: the rare
shrinking support and mass/fidelity conditions; the separated far
support and vanishing common feature on a far core; the stated weak
cluster and Gaussian output-mass limits; and the bounded actual source
objectives. To obtain an integrated current statement on another
history, one must additionally prove its exact source-material and
native-energy bounds and its own time chain rule.

In particular an observer-dependent selected law is no longer excluded
by an amplitude-average technical restriction. It is nevertheless NOT
constructed or verified in this note. The original full-J constraints,
raw selection, and fixed macroscopic cohort birth remain separate
research obligations. The exact kinetic target remains unresolved.
