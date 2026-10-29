# Unequal Cauchy rows obstruct universal homogeneous two-point barriers

Date: 2026-10-29. Author: /root/coupling.
Status: analytic extension awaiting independent audit.
Input: ACO2--4 and ACO6's projective comparison mechanism in
`coupling_all_profile_cauchy_obstruction.md`, frozen Git blob
`34e0af28bd36562ed5fc662799e431d71dc8cc28`.

## URO1. What this extension does and does not say

At sigma=1 and sufficiently large Lambda/lambda, there is no smooth
homogeneous difference-only logarithmic cost Phi that has a strictly
negative controlled generator for EVERY pair of admissible even rows,
even if the control can use ANY joint Levy coupling of their increments.
In fact the two fixed rows

    k_1(h)=Lambda |h|^(-2),
    k_2(h)=lambda |h|^(-2)                         (URO1.1)

already preclude such a cost. This strengthens ACO's obstruction to
the safe independent-residual/common-floor decomposition.

The conclusion concerns a universal homogeneous two-point generator
barrier, with the regularity and endpoint matching used in SLP. It
does NOT say that no coupling argument for a single operator can
prove the target, that no nonhomogeneous or additional-state cost
can work, or that the requested Holder theorem is false. Two fixed
unequal rows do not themselves describe the rows of one original
kernel at every pair state, particularly when the two states meet.
That distinction is part of the theorem's scope.

## URO2. General joint generator and a marginal perturbation estimate

Let Q(dh_1,dh_2) be any Levy measure on R^2 minus its origin whose
nonzero-coordinate marginals are exactly the rows in URO1.1. It need
not be centrally symmetric as a joint measure. Each coordinate
marginal is even, so changing its compensation cutoff from one to
any r>0 adds zero drift.

For a function f of W=V_1-V_2, its velocity generator with coordinate
compensation at r is

    G_Q f(W)=integral [f(W+h_1-h_2)-f(W)
       -f'(W)(h_1 1_(|h_1|<=r)-h_2 1_(|h_2|<=r))]dQ. (URO2.1)

Atoms on either coordinate axis are allowed. All estimates below use
only the two stated marginals and apply to arbitrary dependence of
Q on the current state.

Let u be ACO's positive potential profile, with q=1/2, and write

    M_j=||u^(j)||_infinity, j=0,1,2.

These constants are finite by ACO3. At a fixed Y!=0 put

    kappa=pi Lambda,
    r=sqrt(|kappa Y|),
    f(W)=U(kappa Y,W).

Then ||f^(j)||inf<=M_j r^(-q-j), up to the harmless reflected
argument when Y<0. Subtract the generator of the first marginal:

    G_Q f-Lambda I_1 f
       =integral [f(W+h_1-h_2)-f(W+h_1)
                         +f'(W)h_2 1_(|h_2|<=r)]dQ. (URO2.2)

The difference is understood first with the usual compensated
truncations; the following absolute bounds prove convergence of
the difference itself.

On E_0={|h_1|<=r, |h_2|<=r}, Taylor's theorem gives absolute integrand
at most

    M_2 r^(-q-2)(|h_1 h_2|+h_2^2/2).

The two marginal quadratic integrals are at most 2Lambda r and
2lambda r. Cauchy--Schwarz therefore bounds this contribution by

    [2M_2 sqrt(Lambda lambda)+M_2 lambda]r^(-q-1). (URO2.3)

On E_1={|h_2|>r}, the compensator in URO2.2 is zero and the integrand
has absolute value at most 2M_0 r^(-q). This set has Q mass
2lambda/r, so its contribution is at most

    4M_0 lambda r^(-q-1).                         (URO2.4)

On E_2={|h_1|>r, |h_2|<=r}, another Taylor expansion gives

    2M_1 r^(-q-1)|h_2|+M_2 r^(-q-2)h_2^2/2.

Here Q(E_2)<=2Lambda/r, while integral_(E_2) h_2^2 dQ<=2lambda r.
Thus Cauchy--Schwarz gives integral_(E_2)|h_2|dQ<=2sqrt(Lambda lambda),
and the contribution is at most

    [4M_1 sqrt(Lambda lambda)+M_2 lambda]r^(-q-1). (URO2.5)

These three regions partition the joint mark space. Consequently

    |G_Q f-Lambda I_1 f|
      <=[C_1 sqrt(Lambda lambda)+C_2 lambda]r^(-q-1),
    C_1=2M_2+4M_1,  C_2=2M_2+4M_0.              (URO2.6)

The proof requires no joint-density assumption, no optimal-transport
structure, no smallness of the chosen marks, and no common-floor
decomposition. The exact coordinate compensation is retained.

## URO3. A potential superharmonic for every joint coupling

ACO4 and kappa=pi Lambda give

    (W partial_Y+Lambda I_1)U(kappa Y,W)
                               =-pi Lambda r^(-q-1).

Hence URO2.6 implies, for every Q with the prescribed marginals,

    (W partial_Y+G_Q)U(kappa Y,W)
       <=-[pi Lambda-C_1 sqrt(Lambda lambda)-C_2 lambda]r^(-q-1). (URO3.1)

This is strictly negative whenever R=Lambda/lambda satisfies

    pi R>C_1 sqrt(R)+C_2.                         (URO3.2)

For example it suffices that

    sqrt(R) > [C_1+sqrt(C_1^2+4pi C_2)]/(2pi).

This is a finite universal threshold. It is not optimized.

## URO4. Global comparison

Put B=-(1/q)log U(kappa Y,W). The convex chain rule makes its
generator strictly positive under every such Q at every Y!=0,
by URO3.1. Suppose a candidate Phi with SLP's logarithmic homogeneity,
projective continuity, and C1 spatial / C2 velocity regularity has,
at every nonzero state, some Q with these two row marginals and

    (W partial_Y+G_Q)Phi<0.

As in ACO6, B-Phi is a continuous degree-zero function on the compact
projective circle. Its axial odd cusp excludes a maximum at Y=0.
At an interior maximizing state the transport derivative vanishes
and every joint jump increment of B-Phi is nonpositive. Its first
velocity derivative also vanishes, so the exact coordinate
compensators in URO2.1 cause no remainder. Therefore

    (W partial_Y+G_Q)B<0

for the candidate's chosen coupling at that state, contradicting
the strictly positive convex-chain bound. This proves URO1.

## Consequence for further research

At high Cauchy contrast, merely replacing PCS/PSR by a more general
joint Levy transport of the two rows cannot rescue a universal
smooth homogeneous cost depending only on the pair difference.
A different successful method must use information or structure
absent from this universal two-point requirement. The theorem does
not decide which such method establishes the exact target.
