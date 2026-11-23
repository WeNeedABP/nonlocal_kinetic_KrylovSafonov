# Negative feature powers preserve the small obstacle contact error

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **NWC37**.
Status: proved exact same-price weighted contact estimate.

The root and this author independently derived the strengthening below
while the repair worker investigated the Gaussian obstacle's lower
curvature. The root supplied the clean C-moment formulation. It is
recorded separately to preserve the frozen NBO source.

## 1. Exact inputs and notation

Use NBO37,
`potential_bounded_negative_power_obstacle_and_price_contact.md`, exact
`4dbc1d752be9b8ad392dd9168024601c231a18cd`, with the complete joint
audit `980bcbe779c3451a548e81e3970ade7f37f61b3b`. Its NPP37 input is
`2bc596e5b06553e3ab1baf0f64a43b0b44d136dd`, independently audited at
`b43ab0a11e0b2e36db4f191c85d87ea9e53f896c`.

Retain exactly the actual prior mu of mass M, fixed native feature
`u`, powered feature `v=u^alpha`, `k=2alpha/p`, `m=2/p`, and

    R=K(u^k mu)/(K mu), B=K(R^(p-1)),
    C=u^kB, pi=2u^(k-alpha)B,
    epsilon=p/(2-p), w=B^(-epsilon),
    a_p=(D p^(-Q))^epsilon, h=a_p w-v>=0.              (W1)

The uniform price bound is `pi<=2D p^(-Q)`, and `a_p-1=O(p log(e/p))`.
Inactive sources have zero C and pi. Every displayed weighted integral
below is interpreted as zero there, without an undefined product of
zero and an infinite negative power.

## 2. Exact negative-feature moments

For every `0<=s<=2alpha`,

    int_(u>0) C u^(-s)dmu<=M.                           (W2)

Indeed `k-s>=k(1-p)`, so `u^(k-s)<=u^(k(1-p))` on `[0,1]`.
Conditional concavity under the original base posterior gives

    E[u^(k(1-p))|y]<=R(y)^(1-p).

Multiplication by the literal old `R^(p-1)` and integration against
P cancel the powers. This proves W2 with no posterior replacement.
The exact pi identity also gives

    int pi u^(-s)dmu<=2M,       0<=s<=alpha.             (W3)

## 3. Small contact with the same negative powers

For every fixed `0<=s<=alpha`,

    int pi |w-v|u^(-s)dmu
       +int pi h u^(-s)dmu
                            <=C M p log(e/p).          (W4)

To prove it, put `zeta=pi/2`. The exact identity
`v/w=zeta^epsilon` implies

    pi |w-v|u^(-s)
       =2u^(alpha-s)|zeta^(1-epsilon)-zeta|.            (W5)

On `0<zeta<=1`, the last absolute value is at most epsilon, and
`u^(alpha-s)<=1`. Integrating this part costs at most `2epsilon M`.
On zeta>=1,

    pi |w-v|u^(-s)
       <=2epsilon log(D p^(-Q)) C u^(-s).

Equation W2 pays this term. Finally,
`h=a_p(w-v)+(a_p-1)v`, so the h term is bounded by a_p times the first
weighted integral plus `(a_p-1)int pi v u^(-s)`.
The latter equals `2(a_p-1)int C u^(-s)` and is again paid by W2.
This proves W4 without a Holder loss in its small-p exponent.

## 4. Logarithmic contact factors

For any fixed `0<=s<alpha` and any finite j>=0,

    int pi h u^(-s)[1+|log u|]^j dmu
                            <=C_(s,j,alpha) M p log(e/p). (W6)

Choose a positive delta with `s+delta<=alpha` and use
`[1+|log u|]^j<=C_delta u^(-delta)` followed by W4.

An equivalent useful form uses the nonnegative logarithmic obstacle gap

    d=log(a_p w/v),          u>0.

Since `w<=1` and `a_p<=2`, `d<=log 2+alpha|log u|`.
For every fixed j>=1,

    a_p w d^j
       =h d^j/(1-exp(-d))<=C_j h(1+d)^j.

Consequently, for `0<=s<alpha`,

    int pi w d^j u^(-s)dmu
                            <=C_(s,j,alpha) M p log(e/p). (W7)

The formulas extend at d=0 by their limits. W7 retains the factor w;
it is not an unweighted bound on log(w/v) near a vanishing feature.

## 5. Scope

These are actual old-price estimates at the original prior and native
field. They can pay polynomial or logarithmic losses near u=0 when
the available exponent alpha has been chosen large enough first.
They do not control a material derivative, a receiving generator, or
an observer copy on their own. Such uses must retain their stated
weights and full receiving terms.
