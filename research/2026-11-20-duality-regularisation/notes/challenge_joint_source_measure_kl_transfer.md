# Exact relative entropy of the tested source measures

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **JKT34**.
Status: complete finite positive-channel identities and an exact native
entrance allocation. Independent review requested. The remaining
row-specific clock-profile and operational matrix transfers are not
claimed here.

## 1. The source measure includes its actual feature and first variation

Let mu be a finite positive parent measure, and let K_0(dy|z) be a
probability observation channel. For i=0,1 let u_i,m_i be positive
height fields, initially with 1<=u_i,m_i<=U<infinity. Fix p>0 and
F(u)=u^(-p). Write

    a_i(y)=int F(u_i(z))K_0(y|z)mu(dz),
    b_i(y)=int F(m_i(z))K_0(y|z)mu(dz),
    e_a=sqrt(a_0 a_1),     e_b=sqrt(b_0 b_1),
    T_i(a)=e_a/(2a_i),     T_i(b)=e_b/(2b_i),
    E_a=int e_a,          E_b=int e_b.                 (J1)

Use a common dominating output measure for the displayed densities.
At zero common output density the measures below vanish. The finite
cap and common parent bound all test ratios, so the calculations are
ordinary integrable identities. They extend whenever their displayed
terms are integrable; no unbounded-test limit is silently asserted.

Define positive measures on the SAME space (i,y,z):

    dL_u=T_i(a;y)F(u_i(z))K_0(y|z)mu(dz)dy,
    dL_m=T_i(b;y)F(m_i(z))K_0(y|z)mu(dz)dy.           (J2)

Their masses are E_a and E_b. For every y each colour has mass
e_a(y)/2 under L_u, and e_b(y)/2 under L_m. These are exactly the
first-variation-weighted native feature measures, including their
true latent parents. They are not merely the output densities.

For finite positive measures define the unnormalized relative entropy

    KL(L||N)=int log(dL/dN)dL - mass(L)+mass(N).       (J3)

It is nonnegative, with the usual value infinity if domination fails.

## 2. Height Bregman remainder controls the complete joint source law

Put r_i(z)=m_i(z)/u_i(z). Directly from J2,

    log(dL_u/dL_m)=p log r_i+log[T_i(a)/T_i(b)].

The test contribution integrates to zero. Indeed, at each y its sum
is e_a(y)/2 times the logarithm of

    T_0(a)T_1(a)/[T_0(b)T_1(b)]=1.

Thus the exact identity is

    KL(L_u||L_m)=E_b-E_a+p sum_i int log(r_i)dL_u.    (J4)

Let J_0(u)=E_a. Its complete height derivative satisfies

    DJ_0(u)[m-u]=-p sum_i int (r_i-1)dL_u.

Consequently the FULL observed height Bregman remainder is

    B_0=J_0(m)-J_0(u)-DJ_0(u)[m-u]
       =KL(L_u||L_m)
           +p sum_i int [r_i-1-log r_i]dL_u
       >=KL(L_u||L_m)>=0.                           (J5)

This holds for every p>0. It compares the feature AND its actual
optimal first variation together. It is different from comparing
only the test at m with the feature at u, which has a different
height-convexity cost and can fail without additional conditions.

## 3. A common observation coarsening has an exact joint KL cost

Let P(dy_1|y_0) be a further probability channel and K_1=P K_0.
Keep the same height u for the moment, set a_i^1=P a_i^0, and let
T_i^0,T_i^1 be its actual optimal tests in the two channels. Extend
both tested measures to (i,z,y_0,y_1):

    dL_0=T_i^0(y_0)F(u_i(z))K_0(dy_0|z)mu(dz)P(dy_1|y_0),
    dL_1=T_i^1(y_1)F(u_i(z))K_0(dy_0|z)mu(dz)P(dy_1|y_0).
                                                               (J6)

Their masses are E_0,E_1. The likelihood ratio is T_i^0/T_i^1.
At each (y_0,y_1), the colour masses of L_0, after integrating z,
are equal to e_0(y_0)P(dy_1|y_0)/2. Both test products are 1/4.
The logarithmic contribution therefore cancels pointwise, and

    KL(L_0||L_1)=E_1-E_0.                            (J7)

In particular the ordinary common-channel Hellinger gain is exactly
the relative entropy of these extended tested source measures. No
Gaussianity, translation invariance, or density of mu is required.
For a common Gaussian heat increment, the right side is exactly its
usual nonnegative heat gain, with its actual covariance convention.

## 4. Simultaneous height change and observation coarsening

Use u with the fine channel K_0, and m with the coarse channel K_1.
On the same extended space define

    dL_(u,0)=T_i(u,0;y_0)F(u_i(z))K_0 mu P,
    dL_(m,1)=T_i(m,1;y_1)F(m_i(z))K_0 mu P.          (J8)

The same balanced-colour cancellation gives

    KL(L_(u,0)||L_(m,1))
       =J_1(m)-J_0(u)+p sum_i int log(r_i)dL_(u,0).

Define the exact positive remainder

    R_entr=J_1(m)-J_0(u)-DJ_0(u)[m-u]
          =B_0+[J_1(m)-J_0(m)].                     (J9)

The second term is the receiving-mean observation gain. Then

    R_entr=KL(L_(u,0)||L_(m,1))
             +p sum_i int [r_i-1-log r_i]dL_(u,0)
          >=KL(L_(u,0)||L_(m,1)).                  (J10)

This formulation keeps the two changes on one common carrier. It
does not need to pay a separate heat gain for an incorrectly frozen
height or to identify different posterior tests.

## 5. Bounded tags transfer with a multiplicative allowance

For any finite positive measures L,N,

    int (sqrt(dL)-sqrt(dN))^2 <=KL(L||N).            (J11)

The scalar inequality behind J11 is
`x log x-x+1 >=(sqrt(x)-1)^2`. Let h be ANY common measurable tag on
the chosen extended space, with 0<=h<=H. For delta>0, the elementary
square inequality gives

    int h dL <=(1+delta)int h dN
                  +(1+1/delta)H KL(L||N).          (J12)

The same bound with L and N interchanged on the left and first term
also follows from J11, using the SAME forward KL as an upper bound
for the symmetric square-root distance. Thus a reverse KL estimate
is unnecessary for this bounded-tag statement.

In particular J5, J7 and J10 respectively permit the costs B_0,
the exact observation gain, and R_entr in J12. For delta=1,

    M_(u,0)(h)<=2 M_(m,1)(h)+2H R_entr,             (J13)

and likewise in the reverse direction. There is no cap-dependent
constant in J13. The tag may depend on the true parent, original
mark, frozen row and colour; for the native application below it
is a bounded incoming-row tag. Allowing a general common tag in
J12 does not turn a newly introduced output-dependent tag into a
passive source weight in some other stochastic identity.

These statements do NOT imply stability of a whole finite Gaussian
action under a bounded parent reweighting. That distinct claim is
false, as shown in `challenge_bounded_parent_reweight_action_diagnostic.md`,
exact blob **e812b30d0f423d38f9ba2bbb9755af978857839f**. Here the
original action/remainder is spent once and a multiplicative allowance
on the retained tagged mass is essential.

## 6. Exact allocation at the native residual entrance

The finite-cap original-law entrance is HC5 in
`challenge_finite_cap_hellinger_signed_rectangle.md`, exact blob
**5352fbe7d36674c77cd31754d1a9e06c1c580301**. Its base observation is
K_0=G_C, C=b Gamma. Its actual entrance observation is
K_1=G_(C+B), B=bQ D_r D_r^T. Actual Gaussian covariance is twice
the heat matrix. The incoming heights are the true capped u_i;
m_i are their true conditional receiving means under this residual
row. If a further initial germ is disclosed, its own positive
height-convexity increment is additional and is not used below.

Before discarding any positive receiving-mean heat, the entrance
identity is EXACTLY

    J_1(m)-J_1(u)
       =DJ_0(u)[m-u]+R_entr-Heat_pre,
    Heat_pre=J_1(u)-J_0(u),
    R_entr=B_0+[J_1(m)-J_0(m)]>=0.                  (J14)

Thus one may strengthen the old entrance reserve B_0 to R_entr.
The signed original height mean still uses its BASE test DJ_0(u),
and is unchanged. The only adverse finite frame term is still the
literal frozen-pre heat Heat_pre, precisely the one paid by CTA34
(`challenge_capped_tempering_and_incoming_heat_absorption.md`,
**c227ee4f95191ee9ab0514d42d3965c90ec975fb**).

Take the bounded native row tag

    h(Q,z)=||J_(R,0)(Q,z)-I||_F^2<=H_*.

ICT34's exact auxiliary entrance reserve is

    epsilon kappa w_Q M_(m,1)(h),

with its actual receiving mean and mirrored entrance observer; see
`mollification_initial_coefficient_trace_and_entrance_reserve.md`,
exact blob **a97d3c4f2f1ddf36b37a8a6e6662cb5790ef5a33**.
Since 0<=w_Q<=1, J13 gives the honest allocation

    (epsilon kappa/2) w_Q M_(u,0)(h)
       <=epsilon kappa w_Q M_(m,1)(h)
                           +epsilon kappa H_* R_entr. (J15)

For epsilon kappa H_*<=1/2 this spends at most half of the strengthened
native entrance remainder and retains a physical-base initial-row
tag with the same small epsilon. It is integrated against the SAME
residual original Q Palm measure once. No independent infinite mark
rate multiplies R_entr. No second copy of the entrance source or the
Gaussian action is introduced.

This resolves the height/test/mirror part of the initial-tag mismatch.
It does not by itself compare different Q profiles or transfer a
physical-base tag to an arbitrary operational fraction. NWR's
row-specific resolvent still has to be applied to its actual parent
and Q-dependent weight, and the signed matrix term still has its
actual operational posterior. Those are separate remaining obligations.
