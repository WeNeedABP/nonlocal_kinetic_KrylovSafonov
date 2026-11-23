# Reconstructed rescue: material-price cost and noise moments

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **PEC37-R**.
Status: complete reconstructed proof after executor loss. Original PEC37
was frozen as `4e45b667a80fda8b1840975920abde63612f3055`; its full bytes
were no longer accessible after compaction. THIS IS A NEW SOURCE, with
explicit provenance, not an exact-byte recovery or an automatic transfer
of an old audit.

## 1. Exact original objects

Use the actual original VSL feature v=u^alpha, alpha fixed, and
`0<p<=1/4`, `m=2/p`. The colored measure is
`g mu=u^(2alpha/p)mu=v^m mu`, with unweighted base `P=K*mu` and
Gaussian `Gamma=p Sigma`. Define

    A=K(g mu), R=A/P, B=K(R^(p-1)), C=gB,
    pi=2u^(2alpha/p-alpha)B,
    rho_z(dy)=K(y-z)R(y)^(p-1)dy/B(z),
    dPi=C(z)mu(dz)rho_z(dy).                           (P1)

These are the OLD original power-law material price and Euler joint,
not the Moreau price from QSE. Use the full native cost, contact gap and
noise estimates reconstructed in ECR37-R,
`potential_rescue_native_euler_cost_gap.md`, blob
`ca00802957a147a43638bb60b9bf23f58e3e6a36`, whose original predecessor
was `4c352d5a6f41e187ed6a1bdeab9d1356dc70f24d`. In particular, under
its fixed-stage actual PBO assumptions,

    Pi{G>=delta}<=min(1,C p^(-Q)exp[-c delta/p]),
    int G^j dPi<=C_j[p log(e/p)]^j,
    int exp(lambda p|xi|^2)dPi<=C_lambda,
    xi=Gamma^(-1/2)(y-z),                              (P2)

for every fixed j>0 and 0<lambda<1/2. The source contact gap Delta
satisfies Delta<=G pointwise. Normalize mu to mass one; fixed masses
can be restored by homogeneity.

## 2. The exact negative-feature moment

Conditional Holder in the ORIGINAL base posterior gives

    K(g^(1-p)mu)<=A^(1-p)P^p.

Since `g u^(-2alpha)=g^(1-p)`, multiplication by R^(p-1) and
integration prove

    int u^(-2alpha)dPi<=int P=1.                      (P3)

Every zero-feature source is absent from Pi, so no zero times infinity
is introduced. P3 is a source-moment identity on the actual old joint;
it is not an independent posterior source-action estimate.

## 3. Transfer to the actual material price

For any fixed exponent `0<=b<alpha`, define the finite price joint

    dLambda_b=pi(z)u(z)^(-b)mu(dz)rho_z(dy)
              =2u(z)^(-(alpha+b))dPi.                 (P4)

Take

    r=2alpha/(alpha+b),   r'=2alpha/(alpha-b).

These are conjugate exponents. Holder and P3 give, for every
nonnegative measurable F,

    int F dLambda_b <=2[int F^(r')dPi]^(1/r').         (P5)

This keeps both the original source and its original conditional rho.
The endpoint b=alpha is excluded from the concentration conclusion:
there P3 gives only the finite total mass bound `Lambda_alpha(1)<=2`.
There is no finite r' with which to transfer a small cost moment.

Apply P5 to G^j and then P2 with exponent j r'. For every fixed j>0,

    int G^j dLambda_b+int Delta(z)^j dLambda_b
                         <=C_(b,j)[p log(e/p)]^j.     (P6)

Applying P5 to an event gives the complete cost tail

    Lambda_b{G>=delta}
       <=2 min(1,C p^(-Q)exp[-c delta/p])^(1/r').      (P7)

Thus the material-price cost is small even with a fixed negative
native-feature weight u^(-b), strictly below the endpoint alpha.
No truncation of the cost or Gaussian output is hidden in P6-P7.

## 4. Noise moments under exactly the same price joint

Use P5 with `F=exp[(lambda/r')p|xi|^2]`. Its r' power is the
literal exponential integrand in P2. Therefore

    int exp[(lambda/r')p|xi|^2]dLambda_b<=C_(lambda,b). (P8)

Equivalently, since Gamma=p Sigma, P8 is an exponential moment of
`|Sigma^(-1/2)(y-z)|^2` with a smaller fixed coefficient. All fixed
polynomial moments follow. It is not a statement that rho has a
uniform conditional Gaussian density, nor a transfer of arbitrary
source action from Pi's colored marginal to the unweighted law.

## 5. Consequences and exact remaining scope

The b=0 case gives full actual material-price cost expectation
`O(p log(e/p))`. The stronger b>0 cases pay controlled low-feature
factors that arise in fixed native-field Taylor or curvature
estimates. The source gap Delta inherits the same bounds because
Delta<=G. The cost smallness is quantitative but does not supply a
physical joint history or a source-row feasibility transfer by itself.
A complete source commutator still has to keep the original sending
phase, the contact/output phase and their true receiving jets.
