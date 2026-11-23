# Only negative height curvature retains a first-power excess price

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HCR37**.
Status: proved scalar sign localization and exact complete-current
reduction. Independent audit requested. The retained negative-curvature
price is not paid by this note.

## 1. Exact antecedents and common law

Use HCC37 `cdac4e0e23ff24d79836323b9d8d1a80bf60df68` with its
independent audit `652943deb2e74e2d1736b35bb0d978ae25e29c83`;
HOC37 `cf6aa27d153c094cf6489bedb5f551953ed97780`; KHG37
`81fc4fcc6eec5ffe0285a89b5991bcd1e61430e8`; and HNG37,
`repair_negative_curvature_raw_credit_from_actual_headroom.md`,
exact `1ecc631b6214221593662176d80e586584e7aebe`. All were read
in full. HOC/HNG explicitly verify the current hinge risk's Gaussian
noise estimate and Poisson covariance association; no Brier decision
is substituted here.

Work on one actual HSL law with H>4L, fixed terminal, finite controlled
annulus E and positive observation age tau. Let q=a+r1_E, 0<=r<=Q,
be its actual row or an honestly declared instantaneous comparison
row on the same prior. All heights, old decisions and covariance
copies remain those of that same actual law.

## 2. The exact scalar completion by curvature sign

At a sender with positive own hinge p=P_i(z,y)>0, put

    d=delta_w^2 f_i(z)=delta_w^2 h_i(z),
    x_+=1-h_i(z+L_t w)/L-s_i theta(y),
    x_-=1-h_i(z-L_t w)/L-s_i theta(y),
    S=x_++x_-=2p-d/L.

The two Gaussian ratios are r_+=exp(-B+A), r_-=exp(-B-A), where
B=kappa^2|w|^2/2 and A=kappa w dot xi. Put

    h_G=exp(-B)/cosh(A), 0<h_G<=1.

The own-cap completed scalar is

    T=r_+(x_+)_+^2+r_-(x_-)_+^2+2p^2-2pS.            (C1)

Every receiving hinge of the other cap is an additional nonnegative
term. For any real S, weighted Cauchy--Schwarz gives

    r_+(x_+)_+^2+r_-(x_-)_+^2>=(h_G/2)(S_+)^2.       (C2)

If d>=0, then S<=2p. For S<=0 the right side of C1 after C2 is
nonnegative. For 0<=S<=2p the derivative of
(h_G/2)S^2-2pS+2p^2 is h_G S-2p<=0. Its minimum is at S=2p.
Consequently the COMPLETE scalar obeys

    T>=-2p^2(1-h_G)>=-C p^2 min(B+A^2,1), d>=0.      (C3)

This is a full-mark squared-risk estimate, not merely the small
Gaussian core of HOC. It needs no assertion that receiving caps
are unchanged.

If d<0, HNG instead gives the same bound for the RAW scalar

    R=r_+(x_+)_+^2+r_-(x_-)_+^2-2p^2,
    R>=-C p^2 min(B+A^2,1).                          (C4)

Here H>4L and d<0 ensure both receivers retain the source cap;
the full threshold-crossing proof is in HNG. The complete scalar
is exactly

    T=R-(2p/L)|d|, d<0.                              (C5)

At a source/output with no active sender hinge, every raw or
completed receiving term is nonnegative. Thus C3--C5 include those
births without a derivative or sign ambiguity.

## 3. An exact global decomposition with a single scalar price

Let R_N(z,y,w) be HNG's literal full paired raw density, including
both possible receiving caps. Where one cap f_i is below H choose
that unique cap i(z), exactly as in HNG. At a common H plateau the
sender derivative is zero; put d=0 for this sign partition only,
so its nonnegative incoming birth belongs to P_up. Actual curvature
in feasibility, J_full and KHG's gain is not changed. Define

    b_N(z,y)=(2/L)K_N(y-z)P_(i(z))(z,y),
    C_N(z,y,w)=R_N(z,y,w)+b_N(z,y)d(z,w),
    pi(z)=E_N int b_N(z,y)dy.                         (C6)

Away from that plateau the sign partition uses
d=delta_w^2 f_(i(z)); everywhere it is independent of the observer.
With dm=nu/2 on E, define nonnegative quantities

    P_up(r)=E int mu(dz)int_(E,d>=0)r(z,w)dm
                                                   int (C_N)_+dy,
    P_down_raw(r)=E int mu(dz)int_(E,d<0)r(z,w)dm
                                                   int (R_N)_+dy,
    D_down(r)=int mu(dz)pi(z)int_(E,d<0)r(z,w)|d|dm,
    N_r=E int mu(dz)int_E r(z,w)dm int dy
           [1_(d>=0)(C_N)_-+1_(d<0)(R_N)_-].          (C7)

Then the source-completed excess receiving term has the EXACT split

    T_r=P_up(r)+P_down_raw(r)-D_down(r)-N_r.           (C8)

The scalar price D_down has no hidden posterior or covariance weight:
the actual row and curvature are observer-independent, so its height
derivative price is precisely pi(z). This is the actual first-power
price, not a copy of a raw dual multiplier.

By C3--C4, full stable integration and the old-loss Gaussian estimate,
followed by the actual covariance association,

    N_r<=(C Q/tau)omega(Fbar),
    omega(x)=x[log(C/x)]^(sigma/2).                   (C9)

The exponent is sigma/2<1 for every order 0<sigma<2. Constants are
uniform in H, the finite annulus and the classical cap stage at fixed
structural row/observer parameters. The positive quantities in C7
are retained; C9 does not remove their native receiving geometry.

## 4. Complete current with source and copy still present

HCC's constant-floor Euler cancellation gives exactly

    Fbar'=E[S_q+a B_1-Copy_t F]+T_r.                  (C10)

The full constant JOINT Bregman floor a B_1 is nonnegative; the
literal Copy_t F includes its actual changed-copy adaptation once.
Equations C8--C9 therefore yield

    Fbar'>=E[S_q+a B_1-Copy_t F]
             +P_up(r)+P_down_raw(r)-D_down(r)
             -(C Q/tau)omega(Fbar).                 (C11)

This is a more specific complete-current frontier than an unsigned
first-power amplitude clock. All such remaining excess price lies
on negative actual height curvature. It still must be compared with
the retained source, positive receiving terms, joint floor and copy.

For KHG's strict inner comparator r_0=r_ref+kappa_h, evaluated at
the actual optimized law's prior, its pointwise source bound gives

    E S_(q_0)>=int pi(z)[(delta+kappa_h)J_full(z)+2eta]mu(dz).
                                                               (C12)

In contrast, D_down(r_0) can have coefficient as large as
Q_ref=Q_0+kappa_h on its negative-curvature part. The simple source
bound therefore does not automatically pay D_down at arbitrary
contrast. The gap in coefficients is Q_0-delta, when positive.
This statement only diagnoses the direct scalar absorption; it is
not a failure of the complete native geometry.

## 5. Combine the actual optimizer credit without double counting

With KHG/HNG's fixed surplus B_extra=Q-Q_0-2kappa_h>=0, let
G_KHG denote the integrated retained gain

    G_KHG=int [kappa_h int_E|Abar-lambda d|dm
                           +lambda(eta+kappa_h J_full)]dmu.

Write P_down_raw(1) for the unweighted positive raw receiving mass
on E,d<0. HNG and the exact same-prior comparison give

    Fbar'>=E[S_(q_0)+a B_1-Copy_t F]
       +P_up(r_0)+P_down_raw(r_0)+B_extra P_down_raw(1)
       -D_down(r_0)+G_KHG
       -[C(Q_ref+B_extra)/tau]omega(Fbar).            (C13)

Only one use of the exact gain was made: HNG's disjoint box-margin
allocation leaves G_KHG and uses the additional B_extra coefficient
for the raw receiving credit. The signed price D_down is unchanged.
All terms use the actual optimized prior, its old decisions and its
literal copy, even though q_0 is the instantaneous comparison row.

The formulas hold first on the declared finite stage. Negative-part
bounds have full-mark uniform majorants, but no selected-law or
singular-face limiting theorem is inferred here.

## 6. Relation to common-receiver geometry

FRC37, `root_common_receiver_far_mark_coercivity.md`, exact
`6a2f9bca23de9099d295d95ea9cb92e644246ce6`, was read in full and
independently audited at `aef2191170485c30ffac58a97dd077293f8403f0`.
Its native far-receiver estimate retains both Gaussian receiver
squares before using a large common-velocity height barrier.

There is a compatible sign fact. On a negative-curvature mark from
an active source, each own receiving height is below 4L. If the
opposite old-pair source has own height below 2L and its common
receiver has height above 4L, its paired curvature at that offset
is positive, since the other receiving height is nonnegative.
Thus FRC's native opposite receiving payment lies in the positive-
curvature resources retained in C13, rather than in an invented
unweighted action budget.

Its actual stable densities and receiver domains must still be
matched. FRC gives rate |v_0-v_1|^(-sigma), not automatically the
observer rate kappa^sigma. C13 supplies the exact resources and
single remaining negative-curvature price for that comparison;
it does not finish the near-receiver or removed-copy estimate.
