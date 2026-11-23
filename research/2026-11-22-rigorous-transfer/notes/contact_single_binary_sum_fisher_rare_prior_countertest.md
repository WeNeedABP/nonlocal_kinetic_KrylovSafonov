# A rare prior defeats an individual binary sum-Fisher/KL comparison

Date: 22 November 2026. Author: `/root/contact_envelope`.
Identifier: **BIF35**. Status: exact one-dimensional Gaussian calculation.
This concerns ONE sum-entropy term. It does not refute an inequality
for the SUM of both complementary binary terms or a native-history bound.

## 1. The individual inequality under test

For 0<p<1/2, P=a+c, r=a/P and R=P r^p, define

    V=p(1-p)int R |partial_y log r|^2,
    J=int R(-log r).                                         (B1)

If a and c arise from disjoint indicator colors under one Gaussian
observation, J is exactly that color's native posterior KL. The
equal-prior far-atom calibration suggests a finite V/J ratio, but
that calibration is not uniform over the mixing weights. We prove
that for Gaussian variance one no constant C_p can bound V<=C_p J
for every individual term.

## 2. An exact critical rare-prior family

Let phi be the standard Gaussian density. For D>0 set

    lambda_p=1/2-p>0,
    m_1/m_0=exp(-lambda_p D^2),  m_0+m_1=1,
    a_D(y)=m_0 phi(y),  c_D(y)=m_1 phi(y-D).                    (B2)

These are the observed components of the SAME prior
mu_D=m_0 delta_0+m_1 delta_D, with the literal indicator color
equal to one at zero and zero at D. Put

    y_0=(1-p)D,  x=y-y_0,  A_D=m_0 phi(y_0).

Then, with no asymptotic approximation,

    c_D/a_D=exp(Dx),
    r_D=(1+exp(Dx))^(-1),
    R_D=A_D exp[-(1-p)Dx-x^2/2](1+exp(Dx))^(1-p),
    partial_y log r_D=-D exp(Dx)/(1+exp(Dx)).                  (B3)

For x>=0, write the last density as

    R_D=A_D exp(-x^2/2)(1+exp(-Dx))^(1-p).                   (B4)

Thus the rare-output saddle for this individual term lies at the
boundary x=0, with an order-one Gaussian right half-tail.

## 3. The two asymptotics and their rigorous domination

On x>=0, B4 and
`-log r_D=Dx+log(1+exp(-Dx))` give by dominated convergence

    J_D^+/(A_D D) -> int_0^infinity x exp(-x^2/2)dx=1.        (B5)

The dominator is a constant times `(x+1)exp(-x^2/2)` for D>=1.
On x<=0, `(1+exp(Dx))^(1-p)log(1+exp(Dx))<=C exp(Dx)`.
Consequently

    0<=J_D^-<=C A_D int_(-infinity)^0
                               exp(pDx-x^2/2)dx<=C A_D/(pD).

It follows that J_D/(A_D D)->1.

For the Fisher term, B4 gives on the right

    V_D^+/[p(1-p)A_D D^2]
          ->int_0^infinity exp(-x^2/2)dx=sqrt(pi/2).          (B6)

The logistic square is bounded by one and the residual factor in
B4 by 2^(1-p), so ordinary Gaussian domination applies. On the
left the same logistic square is at most exp(2Dx), and therefore

    V_D^-<=C_p A_D D^2 int_(-infinity)^0
                       exp[(1+p)Dx-x^2/2]dx<=C_p A_D D.

Together these prove the exact asymptotic contradiction

    J_D~A_D D,
    V_D~p(1-p)sqrt(pi/2) A_D D^2,
    V_D/J_D~p(1-p)sqrt(pi/2) D ->infinity.                   (B7)

The prior masses in B2 vary with D. An experiment which keeps their
logarithms in a fixed bounded interval will miss this obstruction.

## 4. The restriction is individual, not two-color

This test cannot be used to discard the other complementary PNS
term. Its posterior power is P(1-r_D)^p; its dominant rare-output
region is on the opposite side of the interface. In particular
neither its Fisher nor its KL is bounded by the quantities in B7.
The whole-sum inequality proposed for both complementary labels
remains a separate question.

Likewise this is a static arbitrary-prior calculation. It supplies
no native capped PDE, no actual kinetic source law and no violation
of the authoritative regularity problem. Its precise conclusion is
that a proof of the PNS copy bound may not apply a uniform individual
binary reverse-Fisher/KL inequality before summing the colors.
