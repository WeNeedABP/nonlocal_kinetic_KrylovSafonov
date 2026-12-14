# A localized gray hinge reserve and its complete actual current

Date: 23 November 2026. Author: `/root/proof_frontier`.
Identifier: **LGR37**.
Status: proved finite-increment reserve and complete actual gauge inequality;
independent audit requested. The localized gray/history debit remains open.
No closing estimate or unrestricted target theorem is claimed.

## 1. Exact sources and one unchanged feasible law

Use HCC37, `repair_joint_hinge_complete_current_and_raw_optimizer.md`,
exact `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; HPE37, exact
`988fa0496328671ae425faede1f9ee56f8c767c1`, with audit
`132b081412c387b26b705eee181846295b51fede`; and KCS37,
`challenge_compact_score_full_rough_kernel.md`, exact
`bd3e3147d890f3fe462554be4ad560d29efaf8e0`, independently audited
at `55a2b64c570f2c6ee59831ddc03056b08df4604c`.

The HCC and HPE sources were read in full. The CPC/GSC inputs to
KCS were also read in full. The original full physical row q in
[a,b], its actual prior mu, original native cap fields, and revealed
observer are kept. The row is feasible for

    A_q h_i+delta_src J_i<=-eta, h_i=f_i+u>=0,
    max(f_0,f_1)=H, H>2L.                              (L1)

This note does not require optimality of q for the new gauge. In
particular the existing HSL-selected hinge law can be used without
being reoptimized for a different objective. Choose the same fixed
observer intensity allowed by CPC/KCS.

## 2. A compactly supported height regularizer

Set

    a_i=(1-h_i/(2L))_+,
    P_i=(1-h_i/L-s_i theta)_+
        =(2a_i-1-s_i theta)_+,
    s_0=1, s_1=-1, theta in [-1,1],
    phi(h,theta)=P_0^2+P_1^2,
    ell_R(h,theta)=phi(h,theta)+R(a_0^2+a_1^2-1).       (L2)

The identity for P_i is valid also when h_i>=2L, since both sides
are then zero over the entire decision interval. At each actual
source, at most one a_i is positive, and 0<=a_i<=1. Hence

    G(h)=1-a_0^2-a_1^2 in [0,1],
    G(h)<=min(1,(D+u)/L), D=min(f_0,f_1).              (L3)

The decision-independent term does not change the unique old
hinge minimizer or its exact first-derivative balance. Its integrated
value is the signed gauge

    F_R(Gamma)=F_hinge(Gamma)-R Gbar,
    Gbar=int G(h(z))mu(dz).                            (L4)

Gbar has no covariance dependence. All true covariance-copy changes
and all copy adaptations in F_R are therefore those of F_hinge.

## 3. A full finite-increment near-one reserve

First regard ell_R as a function of (a,theta). Let D_joint,a denote
its full joint Bregman increment, and let D_theta denote the
frozen-SENDER-height decision Bregman of phi, as in HCC H16.
The exact Bregman split is

    D_joint,a=D_theta+D_a ell_R(a',a;theta')
             +[grad_a phi(a,theta')-grad_a phi(a,theta)].Delta a. (L5)

The height remainder is at least R|Delta a|^2. Also grad_(a_i)phi=4P_i.
The scalar squared-hinge identity gives

    sum_i|P_i(a,theta')-P_i(a,theta)|^2<=D_theta.        (L6)

Thus the last term in L5 is bounded below by
-4 sqrt(D_theta)|Delta a|. Minimizing the resulting quadratic proves

    D_joint,a >= (1-4/R)D_theta.                       (L7)

This is a finite-increment estimate, including every threshold
crossing, not a Hessian estimate with an omitted remainder.

To return to the original h coordinates, each a_i(h_i) is convex,
and grad_(a_i)ell_R=4P_i+2Ra_i is nonnegative. Consequently

    D_joint,h-D_joint,a
      =sum_i grad_(a_i)ell_R(a,theta)
          [a_i(h_i')-a_i(h_i)-a_i'(h_i)(h_i'-h_i)]>=0. (L8)

At h_i=2L the outer derivative is zero, so any subgradient of a_i
gives the same composite derivative. Hence L7 holds for the actual
height/decision Bregman D_joint,h. In particular R>=8 retains at
least half of the full frozen-height decision energy.

## 4. Complete source and physical current

The exact original-height derivative is

    partial_(h_i)ell_R=-(2P_i+R a_i)/L.               (L9)

Its sign is favorable for the SAME actual row's constraint. Define

    S_R=-(1/L)int mu(dz)dy K(y-z)
                                  sum_i(2P_i+R a_i)A_q h_i,
    S_R>= (1/L)int mu(dz)dy K(y-z)
                           sum_i(2P_i+R a_i)(eta+delta_src J_i)>=0. (L10)

Using HCC's exact simultaneous source/output translation and the
same old decision gives

    Physical_R=S_R+int mu K int q D_joint,h nu
                         +int mu K int q phi_theta Delta theta nu. (L11)

Let P_theta=int mu K int D_theta nu be the full unweighted frozen
decision energy. Let J_fr(q) be the frozen-height decision current,
namely the same integral with D_theta+phi_theta Delta theta. A
change of output variable gives its exact kernel expression

    J_fr(q)=int mu(dz)dy phi(h(z),theta(y))L_(q,z)K(y-z). (L12)

For a constant row the linear decision term cancels by the old
Euler equation, so J_fr(a/4)=(a/4)P_theta. From L7 and q<=b,

    Physical_R>=S_R+J_fr(q)-(4b/R)P_theta
      =S_R+J_fr(q-a/4)+(a/4-4b/R)P_theta.             (L13)

Fix R>=32b/a. Then the last coefficient is at least a/8. The
original feasibility equation has only been used for q, not for
the auxiliary kernel row q-a/4. The latter remains at least 3a/4
and is used only in the pointwise kernel comparison.

## 5. The literal copy and the complete compact-score inequality

For every actual receiving covariance, HCC's exact identity gives

    Copy F_hinge=int mu(dz)dy (B_copy K)(y-z)
                             phi(h(z),theta(y))-D_copy,
    D_copy>=0.                                       (L14)

Gbar is covariance independent, so L14 is also the copy of F_R.
Combine L13--L14 and apply the complete rough-kernel estimate KCS
to the nonnegative OLD loss phi. If xi is the actual directional
Gaussian score, this gives

    Physical_R-Copy F_R
      >= S_R+(a/8)P_theta+D_copy
          -C kappa^sigma int mu(dz)dy K(y-z)
                       phi(h(z),theta(y))1_(|xi|<=R_*). (L15)

Every height receiver, the full original source, the entire actual
capped copy and its favorable adaptation are retained. The positive
floor spent in KCS has not been reused: L13 explicitly held out a/4
before that comparison. The other copy representation ACD is not
added to L15; it describes the same copy already present here.

These calculations are first made on honest finite physical and
observer cutoffs, with HCC's completed full-mark passage. Bounded
loss and Gaussian L1 estimates control the full variance measure.
The nonnegative Bregman terms have monotone physical limits. Thus
the actual RTO averaged derivative satisfies the averaged version
of L15 on every legal positive-age band.

## 6. A simple averaged inequality and its exact unresolved debit

Write tau=T-t, kappa^sigma=tau^(-1)g_N^(sigma/2), and
Fbar=E_N F_hinge(Gamma_N). For fixed prior and heights, F_hinge is
increasing under Gaussian covariance addition, while g_N is
decreasing under each future Poisson mark addition. Poisson
association and the finite inverse-block moment imply

    E_N[kappa^sigma F_hinge(Gamma_N)]<=(C/tau)Fbar.     (L16)

Dropping the compact score indicator in L15 is therefore legal and
proves the complete but weaker consequence

    d Fbar_R >= [E_N S_R-(C/tau)Fbar]dt,
    Fbar_R=Fbar-R Gbar.                               (L17)

The right side is Fbar, NOT Fbar_R. This distinction is the
remaining localized gray/history gate. Replacing it by Fbar_R
would discard the nonnegative debit (CR/tau)Gbar. No such
replacement follows from the reserve or from Poisson association.

At a coarse time, HPE and L3 give

    Fbar_R >=4 Jbar_binary-((R+4)/L)E(D+u).            (L18)

At fine positive ages, the original native HPE face gives

    Fbar_R<=Fbar
       <=C exp[-c exp(-C_2 L)tau^(-1/sigma)].          (L19)

Choosing a large fixed L can preserve the coarse face for fixed R.
It also pushes the native fine scale far inward. Equations L17--L19
do not by themselves bridge that interval or exclude an earlier
zero of the signed gauge. A time-dependent R or L introduces its
actual parameter derivatives and is not a free cancellation.

The new completed resource is precise: a localized height penalty
supplies a near-full finite decision reserve; the original feasible
law then has a whole-copy, compact-score current with the unchanged
hinge decision. The extra retained source includes
(R delta_src/L)sum_i int a_i J_i dmu. No selected-law alteration or
unproved posterior-history identification is needed for this result.
