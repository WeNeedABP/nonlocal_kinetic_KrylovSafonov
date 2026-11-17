# Unequal Gaussian overlap defeats a specified coefficient-bit score remainder

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **BSC27**, version 1.
Status: exact countertest to a specified STATIC Gaussian inequality;
independent audit requested. This is not a target counterexample or an
actual positive-age native law construction.

BCV's positive Gaussian coefficient channels and BCC's all-contrast
no-score square are valid. They do not imply the proposed completion

    J_B <= b(-partial_tau Psi_b)+C_* kappa B,               (BSC1)

with C_* depending only on the coefficient bounds and copy amplitude.
Here Psi_b is the coefficient-bit gain in BCV, tau is unit auxiliary
heat in the physical direction, and kappa is the Gaussian leverage.
The same failure occurs with b Psi_b replaced by Psi_A/2.

## 1. A two-atom prior with an explicit overlap coordinate

Fix 0<h<1 and put c=h-1/2. The explicit example below has h=9/10,
so c>0. At unit Gaussian covariance take two atoms at velocity 0 and
L>0, with original tags 0 and 1, coefficient labels a_0,a_1>0, and
weight ratio epsilon_L=exp(-cL^2). Thus

    P_0(y)=phi(y)/(1+epsilon_L),
    P_1(y)=epsilon_L phi(y-L)/(1+epsilon_L),
    phi(y)=(2pi)^(-1/2)exp(-y^2/2).                        (BSC2)

These are one common Gaussian observation of one fixed latent prior.
The labels are a deterministic function on its two distinct atoms;
there is no tag-dependent coefficient at a shared latent point.
Let u=P_1/(P_0+P_1), U=u(1-u), Delta=a_1-a_0. Then

    u(y)=logistic(L(y-hL)),
    u'=L U,
    A=a_0+Delta u,
    C=Delta U,
    g=Dlog P=L(u-h)-logit(u)/L.                            (BSC3)

With y=hL+logit(u)/L, the ambiguity measure is

    P(y)U(y)dy
       =Z_L exp[-logit(u)^2/(2L^2)]
                         u^(-h)(1-u)^(h-1) du,
    Z_L=exp(-h^2L^2/2)/[(1+epsilon_L)sqrt(2pi)L].            (BSC4)

Consequently B/Z_L tends to Beta(1-h,h), and the normalized ambiguity
measure tends to the Beta(1-h,h) probability law. Dominated convergence
applies to every bounded rational function used below, and to those
functions multiplied by U logit(u). The latter is integrable under
this beta law. This is the source of the asymmetric overlap weight;
using the symmetric Beta(1/2,1/2) law would miss the example.

## 2. Physical current and auxiliary heat have different leading weights

Keep a fixed 0<=theta<min(a_0,a_1)/4. The exact scalar Brier current
from BCV9 becomes

    J_B=-2 L^2[A_h-theta]int P U^2
                         +2Delta int P U^2 logit(u),
    A_h=h a_0+(1-h)a_1.                                  (BSC5)

Since the beta mean of U is h(1-h)/2,

    J_B/(B L^2) -> -h(1-h)(A_h-theta).                     (BSC6)

For any fixed C2 function F on [0,1] with F=O(U^2) at both endpoints,
the auxiliary common heat identity is

    -partial_tau int P F(u)=int P F''(u)(u')^2.

Thus its ratio to B L^2 tends to E_beta[U F''(u)]. Integration by
parts twice gives the exact beta identity

    E_beta[U F'']=-h(1-h)E_beta[F/U].                     (BSC7)

Indeed for v(u)=u^(1-h)(1-u)^h one has
v''=-h(1-h)u^(-h)(1-u)^(h-1)/U, and both boundary terms vanish because
F=O(U^2). This proves the limiting heat calculation directly; no
interchange of a moving asymptotic formula with a time derivative is
assumed.

For the positive-mixture potential Psi_A=int P C^2/A, take
F_A=Delta^2 U^2/(a_0+Delta u). Define

    V(a_0,a_1;h)
       =h a_1+(1-h)a_0-a_0^(1-h)a_1^h.                   (BSC8)

The beta integral gives

    E_beta[F_A/U]=V(a_0,a_1;h),
    (-partial_tau Psi_A)/(B L^2)
                         ->-h(1-h)V(a_0,a_1;h).          (BSC9)

For completeness, E_beta[1/(a_0+Delta u)]
=a_0^(-h)a_1^(h-1). It follows either by the elementary substitution
t=u/(1-u) in the beta integral, or by evaluating that integral after
rescaling t. Polynomial division then gives
Delta^2 E_beta[U/A]=h a_1+(1-h)a_0-a_0a_1 E_beta[1/A], which is BSC8.

For Psi_b=int P C^2/[A(2b-A)], b>a_1/2 and b>a_0/2, partial fractions
give

    b Psi_b=(Psi_A+Psi_(2b-A))/2.                         (BSC10)

The complementary positive label has endpoint values 2b-a_0 and
2b-a_1. Consequently

    (J_B-b(-partial_tau Psi_b))/(B L^2)
       ->h(1-h){ [V(a_0,a_1;h)+V(2b-a_0,2b-a_1;h)]/2
                                             -A_h+theta }. (BSC11)

Every V is nonnegative by weighted arithmetic-geometric mean. The
physical coefficient A_h in BSC6 uses the REVERSE overlap weights
from the arithmetic term in V. That distinction is material.

## 3. Explicit positive constants

Take

    a_0=1,       a_1=100,       h=9/10,
    b=300,       theta=1/8.                              (BSC12)

Then

    A_h=10.9,
    V(1,100;0.9)=90.1-100^0.9
                =27.004265551980675...,
    V(599,500;0.9)=0.785242258395182... .                  (BSC13)

In particular the right side of BSC11 is

    0.280777851466913... >0.                              (BSC14)

For Psi_A/2 alone the corresponding constant is
0.245441949839130...>0. The positivity does not rely on floating-point
rounding: for example 100^0.9<64 gives V(1,100;0.9)>26.1, so
V/2-A_h+theta>13.05-10.9+0.125>0. The complementary V is nonnegative.

The leverage is one in BSC2. Hence the left side of BSC1 minus its
potential term, divided by kappa B, grows quadratically in L. No
fixed C_* can prove BSC1 on all such same-prior Gaussian mixtures.
Both coefficient-positive channel densities remain literal Gaussian
mixtures throughout. Their separate log-Hessian lower bounds therefore
do not, by themselves, give BSC1.

## 4. Fixed color masses and compact latent support can be retained

The vanishing color-1 mass in BSC2 is not essential. Instead take
mass 1/2 at 0 with tag 0, mass epsilon_L/2 at L with tag 1, and mass
(1-epsilon_L)/2 at -4L with tag 1. Give both tag-1 atoms coefficient
100 and the tag-0 atom coefficient 1. Each original color now has
mass exactly 1/2, and A=a_0+Delta u, C=Delta U remain exact.

The original overlap near hL still has Brier mass of order
L^(-1)exp(-0.405L^2). The overlap of the new -4L atom with 0 is
O(exp(-2L^2)), including every fixed polynomial derivative factor.
One can check this by the Gaussian Hellinger integral
int sqrt(phi(y)phi(y+4L))dy=exp(-2L^2).

For a precise localization, split at y=-L. To the right the added
Gaussian and all its relevant derivative moments have exponentially
smaller total mass than the primary overlap. To the left, the primary
rare color-1 Gaussian has mass O(exp(-2.4L^2)), while the new overlap
is bounded by the displayed Hellinger integral. The Brier and potential
integrands are homogeneous smooth functions of the two densities;
their derivatives with respect to a colored density are bounded for
the potentials F in Section 2. Their current and heat integrands have
at most a fixed polynomial in L and |y| times the ambiguity mass:
|u'|<=4L U, C'=Delta(1-2u)u', and |g|<=4L+|y|.
These bounds justify discarding the two exponentially smaller regions
in BSC6--11. The same positive limits therefore survive.

Finally rescale velocity by 1/L. The three latent atoms are now the
FIXED compact set {-4,0,1}, the Gaussian variance is L^(-2), and
kappa=L^2. Both the physical current and the auxiliary unit-direction
heat derivative acquire the same factor L^2. Therefore

    [J_B-b(-partial_tau Psi_b)]/(kappa B) ->infinity         (BSC15)

still holds, with all latent polynomial moments uniformly bounded and
both colors balanced. Thus a missing compactness or color-mass premise
is not the issue for this STATIC proposed inequality.

## 5. Computational discovery, scope, and next action

The discovery scan is reproducible in
`../code/alternative_coefficient_bit_score_probe.py` and the two files
`../results/alternative_coefficient_bit_score_probe.json` and
`../results/alternative_coefficient_bit_score_scaling.json`.
It used positive finite Gaussian mixtures, exact posterior formulas,
and deterministic Gauss-Legendre quadrature. The leading candidate was
checked at 48, 96 and 128 nodes per integration panel. The proof above
reduces that multi-atom numerical example to an explicit two-atom beta
integral; numerical quadrature is not its justification.

This is a countertest to BSC1 and its positive-PA half-potential variant.
It is not an actual positive-age native counterexample, does not satisfy
the repository's entire original-color zero-defect chronology, and
does not contradict the exact Hölder target. It also does not invalidate
BCV's identities or BCC's explicitly no-score square completion.

The next executable alternative is to change the binary entropy/potential
together. An asymmetric Hellinger affinity with a small exponent changes
the overlap weights and the coefficient arithmetic-geometric deficit;
the particular Brier obstruction above does not automatically transfer
to that family. Any such change must retain its true exit derivative
and the extra directions of the full kinetic covariance.

Dependencies: BCV27 v1,
`alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
blob `26a80737e803e717c29fc3b48f445d21c3d0dee7`; the physical Brier
sign convention is also BGR16/18.
