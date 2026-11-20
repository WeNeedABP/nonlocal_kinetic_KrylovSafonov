# A true residual endpoint tag transfers through the retained outgoing test gap

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **SET34**.
Status: exact finite-channel endpoint theorem and its original-clock
weighted consequence. The operational-fraction-to-endpoint comparison
is a separate, unresolved statement.

Inputs read completely: SFC34,
`mollification_strict_future_clock_marginal_rectangle.md`, exact blob
**b622efc540fd05f7e3aac9dc29f23d4f1f0104e3**; JGA34,
`challenge_finite_gaussian_action_joint_kl.md`,
**e4c29e57a373941672e6b0dc2a5643961f89d06d**; and FCH34 v2,
**1ca0462642aaafe0772c3341afc44a5672f9162f**. The native residual
row and common Gaussian branch are those of SFC34's NEW, strictly
future-clock experiment, not populations borrowed from another clock
conditioning.

## 1. Fixed base and the three honest endpoint measures

Fix one actual physical time, observation age and strictly remaining
future covariance C>0. The incoming mu is the true past-averaged
physical parent law. It can carry a full incoming history j; write z_j
for its current phase. Suppress the deterministic forecast shear in
the notation, retaining its actual velocity increment direction D.
Let 1<=u_i<=U, F(u)=u^(-p), p>0, and

    n_i(y)=int F(u_i(z_j))K_C(y-z_j)mu(dj),
    e=sqrt(n_0n_1), E=int e, T_i=e/(2n_i).          (E1)

The genuine residual endpoint row R_(j,Q) has a structural upper
Gaussian comparison

    R_(j,Q)(dw)<=C_R gamma_(A Q)(w)dw.             (E2)

Here A,C_R are independent of the incoming history and Q. This follows
from the bounded positive residual Gaussian tilt and its transported
variance interval; it is only used as a positive comparison below.
The actual residual law is not replaced.

Let G_Q'=gamma_(c_- Q') be the actual common physical Gaussian branch.
Set k=A/c_- and Q'=kQ, so the right-hand probability kernel in E2 is
G_Q'. For a bounded nonnegative FROZEN incoming tag

    0<=h_Q(j)<=H,

let M_R,opt(h_Q) be the tested tag mass at the true residual endpoint,
using its actual post-optimal Hellinger test T_i^(R,+). Let
M_R,base(h_Q) use the physical-base test T_i from E1, evaluated at
the RECEIVING output. Explicitly,

    M_R,base(h)=sum_i int mu(dj)R_(j,Q)(dw)dy
          h(j)F(u_i(z_j+Dw))K_C(y-z_j-Dw)T_i(y).    (E3)

Define M_G,base(h) by the same expression with G_Q' in place of R.
The physical-pre tested mass is

    M_pre(h)=sum_i int h(j)F(u_i(z_j))
                                  K_C(y-z_j)T_i(y)mu(dj)dy. (E4)

In particular E3 and E4 have different receiver/feature carriers.
Their tests have the same functional form, but that fact alone does
not identify the two masses.

## 2. First transfer: the actual retained residual concavity gap

Let n_i^(R,+) be the true residual post populations. SFC34 retains

    D_R=sum_i int T_i n_i^(R,+)-int sqrt(n_0^(R,+)n_1^(R,+))>=0.

Its F14 gives the exact unnormalized relative entropy between the
post-optimal tested measure and the base-tested measure on the SAME
joint (colour,incoming history,receiver,output) carrier. Consequently

    M_R,opt(h)<=(1+delta)M_R,base(h)
                              +(1+1/delta)H D_R              (E5)

for every delta>0. This reserve is present in the strictly-future
averaged-generator experiment. It is not available for free in the
fully clock-conditioned finite-population-jump experiment.

The middle quantity is linear and nonnegative in the endpoint row.
Thus the genuine row comparison E2 now applies without moving a
posterior test:

    M_R,base(h)<=C_R M_G,base(h).                   (E6)

The incoming history, its tag, the receiving height and base test
all remain the literal ones in E3.

## 3. Second transfer: the complete common-Gaussian tangent action

Let X_G be the pre-test tangent of the common-G population increment,
and let L_G be its complete signed native height mean, both as in
SFC F3/F11 at Q'. Define

    Ahat_G=X_G-L_G=A_G+D_G>=0.                     (E7)

This is exactly the same-population ULR/LHG tangent action N_G+R_G.
It is ONE reserve, not two alternative decompositions to be added.

There is a direct joint-KL proof of the relevant tagged transfer.
Lift the Gaussian pre source and its base-tested post source to
(i,j,y,w), with y the PRE-observation coordinate:

    dL_pre=T_i(y)F(u_i(z_j))K_C(y-z_j)mu(dj)dy G_Q'(dw),
    dL_G,base=T_i(y+Dw)F(u_i(z_j+Dw))
                                  K_C(y-z_j)mu(dj)dy G_Q'(dw).

Their masses are E and the pre-test pairing with n^(G,+). Because
G_Q' is state independent, integrating j in L_pre leaves equal
colour masses e(y)G_Q'(dw)/2 at each (y,w). The logarithms of the
two test ratios cancel since both products T_0T_1 are 1/4. With
r_i=u_i(z_j+Dw)/u_i(z_j), the exact identity is therefore

    Ahat_G=KL(L_pre||L_G,base)
                 +p sum_i int [r_i-1-log r_i]dL_pre.          (E8)

This is JGA's calculation with the admissible base test at the
receiver in place of the post-optimal test. It directly gives

    M_G,base(h)<=(1+eta)M_pre(h)
                           +(1+1/eta)H Ahat_G(Q',C).         (E9)

No parent-reweighted Gaussian action is introduced. In particular
the generic bounded-parent action stability disproved in BPR34 is
not used.

## 4. Exact endpoint theorem and variance rescaling

Combining E5, E6 and E9 proves

    M_R,opt(h_Q)
       <=C_R(1+delta)(1+eta)M_pre(h_Q)
         +C_R(1+delta)(1+1/eta)H Ahat_G(kQ,C)
         +(1+1/delta)H D_R(Q,C).                  (E10)

For delta=eta=1 this is

    M_R,opt(h_Q)<=4C_R M_pre(h_Q)
                        +4C_R H Ahat_G(kQ,C)+2H D_R(Q,C).    (E11)

Every quantity belongs to the same physical base population and the
same strictly remaining future observer. The tag on the Gaussian
comparison branch remains h_Q of the ORIGINAL residual mark; it
is not relabeled h_(kQ).

Let nu_a(dQ)=c_a Q^(-1-a)dQ and let 0<=w(Q,C)<=1 be any nonnegative
weight independent of the incoming parent. Since Q'=kQ,

    int w(Q,C) Ahat_G(kQ,C)nu_a(dQ)
       =k^a int w(Q'/k,C)Ahat_G(Q',C)nu_a(dQ')
       <=k^a int Ahat_G(Q',C)nu_a(dQ').             (E12)

Thus E11 integrates against the original residual Palm rate without
creating a new divergent action multiplicity. Its Gaussian action
constant is explicit: after the physical rates are inserted it is
`4C_R H (1-c)k^a/c` times the once-paid common-branch reserve.
The residual D_R is spent with its own original rate (1-c). A small
prefactor multiplying the desired endpoint tag must also multiply
all these source costs; none is silently declared absorbable.

The exact E10--12 can also be integrated against physical time and
age weights. The strictly-future base parent and observer in SFC are
independent of a current inserted Q, which is the required Palm
matching point. If a proposed operational estimate produces a larger
weight, such as `Q/[Q(1-s)+c0]`, E12 no longer applies merely by
positivity: its resulting fraction/variance multiplicity must be
proved separately.

## 5. What this does and does not settle

For the actual initial coefficient tag
`h_Q=||J_(R,0)(Q)-I||^2`, the first term of E11 is the physical-base
tag controlled by ICT+JKT and accessible to NWR's native scale
resolvent. E11 provides an exact physical-ENDPOINT route to that
base, with genuine source costs and the true receiving row.

An arbitrary operational PMG fraction has its own arithmetic feature,
current centre, Gaussian mirror and first variation. Neither E11
nor RGT's untagged entropy upper bound identifies that tested measure
with the endpoint one. Establishing such a transfer, and allocating
its full original Q/fraction weight, remains necessary before this
endpoint result can pay the operational scalar coefficient residual.
