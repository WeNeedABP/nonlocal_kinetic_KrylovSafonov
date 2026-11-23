# The joint Moreau cofactor ledger retains a determinant reserve

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **SMR31**, version 1.
Status: exact refinement of the audited smooth SMF31 ledger and an
algebraic Maxwell-interface calculation. No rough source passage is
inferred from the regularization algebra.

Frozen main source: SMF31 v2,
`communication_spatial_moreau_weighted_fan_source.md`, blob
`9a9f6cdb777bab068a06433387de8bbd9e3ad9cb`.
The new observation was proposed by the parent and independently
expanded here. It retains the positive term which SMF bounded away
in its diffusion estimate.

## 1. Exact nonnegative reserve and its simultaneous payment

In the same smooth actual true-minimizer setting put

    A=Y_x=1-delta U_xx,
    R_det=A(2b-U_cc)-delta U_xc^2.                       (SMR1)

The joint semiconcavity Hess U<=diag(1/delta,2b) gives R_det>=0.
The exact diffusion term in SMF33 is

    a^2 E[W(AU_cc+delta U_xc^2)]
                  =2ba^2 E[AW]-a^2 E[W R_det].         (SMR2)

Keeping the last term on the left when inserting the original
positive-receiving source inequality therefore strengthens SMF35 to

    E integral_(t_0)^T
            [(lambda/2)AW P_R+a^2 W R_det]dt
                                   <=C_(delta,t_0,T,L,a). (SMR3)

This is one simultaneous budget, not two independent expenditures
of the same diffusion gain. Every other term is paid by exactly the
same cofactor-height, ordinary-score and grouped-G Lyapunov estimates
as in SMF31. In particular the original source is still at the true
minimizing (Y,V), and the smooth/global-contact scope is unchanged.

## 2. It is the full minimizing-phase Jacobian

The actual minimizer derivatives are

    Y_x=A, Y_c=-delta U_xc,
    V_x=-U_xc/(2b), V_c=1-U_cc/(2b).

Thus

    det partial_(x,c)(Y,V)=R_det/(2b)>=0.                (SMR4)

Condition on the terminal center c and the Brownian bridge beta,
as in BRF31. The map (z,c) to (X_T(z,c,beta),c) has Jacobian W.
Consequently its composition with the joint minimizer map has

    det partial_(z,c)(Y_T,V_T)=W R_det/(2b).             (SMR5)

The estimate (SMR3) therefore pays the mass of this positive smooth
minimizing-phase area current over warm times. It does not give that
current a common lower floor in (y,v), and it does not make a rough
completed phase image consist of true minimizers. Those are separate
claims from the actual positive determinant identity.

## 3. Exact rank-one Maxwell algebra, including the background

Consider a smooth regularization of a two-branch minimum. Its phase
Hessian has the form

    Hess U=B-rho d d^T,       rho>=0,
    d=(Delta q,Delta p),
    B=theta Hess U_a+(1-theta)Hess U_b,  0<=theta<=1.
                                                               (SMR6)

For example regularizing min by
`(U_a+U_b-sqrt((U_a-U_b)^2+epsilon^2))/2` gives
`rho=epsilon^2/[2((U_a-U_b)^2+epsilon^2)^(3/2)]`.
The following is solely Hessian algebra; the regularized function
has NOT been assigned the original true-minimizer source inequality.

Write

    A_0=1-delta B_xx, C_0=2b-B_cc,
    R_0=A_0 C_0-delta B_xc^2.

Direct expansion yields

    R_det=R_0+rho [A_0(Delta p)^2
                 +delta C_0(Delta q)^2
                 +2delta B_xc Delta q Delta p].         (SMR7)

The rho^2 terms cancel EXACTLY. If B obeys the same joint
semiconcavity, the bracket in (SMR7) is nonnegative. Indeed it is
the quadratic form of the positive semidefinite matrix

    [[A_0, -sqrt(delta) B_xc],
     [-sqrt(delta) B_xc, C_0]]

on the vector `(Delta p,-sqrt(delta)Delta q)`.

The structural-looking expression
`(Delta p)^2+2bdelta(Delta q)^2` is exact when B=0. For a general
background it requires a quantitative lower bound on the displayed
matrix to obtain a comparable lower estimate. Semidefiniteness alone
does not supply such a bound: the contact separation can lie in a
null direction of the background form. This distinction is retained
before any proposed interface payment.

## 4. What the reserve does and does not add

Unlike center local time alone, the algebra in (SMR7) can retain a
pure spatial interface contribution with Delta p=0. For example if
B_cc=B_xc=0, that contribution is
`2bdelta rho(Delta q)^2`, including the pure spatial gaps of CML31.

CML31 v1, blob `4d3f1b3d2852b2e2ba07cfad265f07edfae3f859`, also
shows why paying finite interface mass is not by itself the missing
native comparison. In that example R_det=2bA, the completed gap mass
is finite, and the original own field on its middle portion is of
order M. Its actual contact ledgers remain uniformly bounded while
the off-contact PDE fails. A reserve-mass bound does not replace
that large original receiving height by the bounded envelope value.

The established refinement is the simultaneous positive budget
(SMR3), its true phase-Jacobian interpretation, and the exact
background-sensitive interface coefficient (SMR7). Passing it to
nonunique contacts while retaining original off-contact source and
receiving information remains an open obligation.
