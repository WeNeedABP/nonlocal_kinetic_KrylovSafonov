# Wide-row receiver ratios survive increasing multiaffine amplification

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **WMT28**, version 1.
Status: exact smooth-feature and multiaffine sender/large-receiver
transfer. The continuous block-axis threshold theorem is stated as
a separate premise, and no complete observed-current closure is claimed.

## 1. Smooth bounded features on the actual shifted selector

Fix alpha,j and the actual SBR28 v1 law, with its unchanged original bit,
original comparison interval [lambda,Lambda], and actual row interval

    0<q_lo<lambda, q_hi>Lambda.

Keep the exact SBR fields g_i, original comparison inequality
(T+L_k)g_i<=-sel_j, barrier, true box and selector. In particular g_i>=0,
g_0+g_1>=1, and q=q_lo whenever an active shifted field has
D_i=delta_w^2 g_i>=0.

For one small fixed positive zeta, choose a smooth nondecreasing rho
with rho=0 on (-infinity,0], rho=1 on [1,infinity), and 0<rho<1
on (0,1). Put

    psi_zeta(r)=int_0^r rho(s/zeta)ds for r>0,
    psi_zeta(r)=0 for r<=0,
    u_i=psi_zeta(delta-g_i)/delta.                    (WMT1)

Then psi_zeta is smooth and convex,

    0<=psi_zeta<=r_+, 0<=psi_zeta'<=1,
    |psi_zeta-r_+|<=zeta.

The actual features satisfy 0<=u_i<=1, u_0u_1=0 and u_0+u_1<=1.
They vanish at every true box receiver and remain zero after their
individual feature stop. The underlying common phase law continues.
Because the smooth function is flat at its zero boundary, there is
no hinge local-time approximation in the formulas below.

On an active sender write r=delta-g, r_+=delta-g(t,x,v+w),
r_-=delta-g(t,x,v-w), D=delta_w^2g and

    R_psi(w)=psi(r_+)+psi(r_-)-2psi(r)+psi'(r)D>=0.

Convexity gives the exact full-mark identity

    delta_w^2u=[-psi'(r)D+R_psi(w)]/delta.             (WMT2)

Using the original comparison first and then the unchanged SBR selector,
including its already paid selector error, yields the actual drift

    b_q u >=(1/(2delta)) int[
        psi'(r)(lambda-q_lo)(D)_+
       +psi'(r)(q_hi-Lambda)(D)_-
       +q R_psi]nu(dw)>=0.                            (WMT3)

At r<=0 the derivative psi' vanishes and the same formula consists
only of the nonnegative receiving term. All full stable marks,
including actual box exits, are retained.

The negative material part obeys

    (T u)_- <=Lambda psi'(r)/(2delta) int(D)_-nu
             <=r_c b_q u,
    r_c=Lambda/(q_hi-Lambda).                         (WMT4)

This holds globally, without a near-cap hypothesis. The original
comparison and the paid barrier source are used before estimating
the negative part; the auxiliary upper-row generator of the barrier
is not discarded.

The initial conditional deficit increases by at most zeta/delta
relative to the original positive-part hinge. One may choose, for
example, zeta=alpha^2 before taking j to infinity at fixed alpha.
The smooth features are then retained as the actual variables;
no convergence of first-passage times as zeta tends to zero is needed.
Their positive support remains exactly delta-g_i>0.

## 2. One original bit and block-axis dynamics

Conditional on one immutable I=i with fixed mass pi_i, take k independent
complete paths of this SAME common row, from its original conditional
initial law. Mix the two product laws with the original pi_i. All
coordinates continue their actual phase after their individual feature
stop, while that stopped coordinate feature stays zero.

Let G:[0,1]^k->[0,1] be increasing and affine in each coordinate.
For its correct-color feature vector write

    U_j=u_I^j, F=G(U_1,...,U_k), B_j=partial_jG>=0.

The coefficient B_j does not depend on U_j. Each physical mark affects
only one block, so for every actual mark in block j,

    Delta_jF=B_j Delta U_j,
    delta_w^2F=B_j delta_w^2U_j.                     (WMT5)

The independent driving noises have zero cross quadratic covariations.
The exact product formula therefore gives

    F=F_0+M_F+K_F,
    dK_F=sum_j B_j dK_j,                             (WMT6)
    T F=sum_j B_j T U_j.

Here each K_j is the actual continuous increasing compensator in WMT3,
stopped only at its own true feature stop. There is no product killing
at the first coordinate exit.

Combining WMT4 with nonnegative B_j proves

    (T F)_- <=r_c dK_F/dt.                           (WMT7)

There is NO factor k in this relative native ratio. The k block
Gaussian clocks, when used later, still add; WMT7 does not remove them.

## 3. Large relative actual drops also have no factor k

At a sender let d_F=1-F. Suppose the actual block-j receiving drop is

    ell_j=F-F(receiver)>0, ell_j>=2d_F.

The opposite receiver of F is at most one. Hence

    delta_w^2F<=d_F-ell_j<=-ell_j/2.

By WMT5, B_j>0 and delta_w^2U_j<0. WMT2 then implies

    psi'(r_j)D_j/delta
                  >=-delta_w^2U_j>0.

Thus D_j>0 and the actual SBR selector is q_lo on this mark.
Multiplying WMT3 by B_j and summing blocks gives

    q_lo sum_j int ell_j 1_(ell_j>=2d_F)nu(dw)
             <=r_j dK_F/dt,
    r_j=4q_lo/(lambda-q_lo).                         (WMT8)

The paired factor four is retained. This proof uses the cap of F,
not a cap-relative hypothesis on every individual coordinate.
Coordinate box receivers, with the actual U_j receiver equal to zero,
are included.

For a first actual passage d_F>=a, a in [eta,2eta], a large-relative
trigger has ell_j>=max(2d_F,a-d_F)>=2a/3. If epsilon_F=E(1-F_0),
then

    Pr(large-relative trigger at tau_a)
       <=(3r_j/(2a)) epsilon_F.                       (WMT9)

Initial bad points are separate. Conditional optional sampling before
tau_a gives remaining expected K_F at most d_F<a. The large marked
receiver remains an actual unit event; WMT9 does not replace its
receiving Gaussian weight by a sender weight. WRD9--12, including the
terminal entropy and critical-moment options, transfer unchanged.

## 4. Strict majority preserves the original support geometry

For k=2m+1 take the usual multilinear majority M_k. If the one-copy
correct conditional initial deficits are epsilon_i, WMT1 and conditional
product independence give

    E[1-G_i(0) | I=i]
       <=choose(k,m+1)(epsilon_i+zeta/delta)^(m+1).   (WMT10)

The two color majorities are disjoint: each positive majority needs
at least m+1 positive endpoint supports and the per-block supports
are disjoint. Thus G_0G_1=0 and G_0+G_1<=1.

The exact nonnegative reservoir 1-G_0^2-G_1^2 pays both full brackets,
as in BMA28, directly on this newly declared SBR law. In particular,

    E K_F(H)<=epsilon_F,
    E int Gamma(F)dt<=2epsilon_F,                    (WMT11)

for the original correct-color F, with all receiving marks retained.
Every use of the initial formula keeps the fixed conditional priors.

Positive low support still implies W_j<delta; positive high support
still implies W_j>1-delta. In a good product observation set on which
each block has raw-label diameter less than 1-2delta, two opposite
positive majorities cannot occur, by intersection of their majority
index sets. Smoothing has therefore introduced no root-threshold loss
and no enlarged fine-support condition.

## 5. Continuous first passages: a separate block-axis premise

WMT7 is a pointwise material-source inequality. Turning it into a
bound for actual continuous threshold receivers needs the corresponding
continuous-record/non-creeping theorem for THIS block-axis process.

For sigma<1 the assertion follows directly: the finite-variation
velocity has no continuous velocity part, so the continuous variation
of a smooth F is T F dt. The ordinary running-maximum argument gives
the true threshold average.

For sigma>=1, CER28's written negative-power proof cannot simply be
quoted with d replaced by kd. Its jump measure has a full velocity
density. Here the measure is supported on k coordinate blocks.
A level regular in the total gradient can have a degenerate level
slice in another block, so the receiving-singularity coarea argument
and the exclusion of exact-level arrivals require a new proof.
Smooth WMT1 removes a regularity problem but does not supply that
measure-theoretic extension.

If that block-axis continuous-record theorem is established, then for
one genuine nonnegative future submartingale X on the full continued
product filtration, m=E X_H and Ent=E[(X_H/m)log(X_H/m)], WMT7 and NTE give

    (1/eta) int_eta^(2eta)
       E[X_(tau_a) 1_(continuous first passage)]da
        <=4r_c m Ent+2r_c m epsilon_F/eta.            (WMT12)

The stopped K_F has conditional remaining budget at most 2eta. Thus
WMT12 has the same constants as the one-copy WRD formula, conditional
on that geometric theorem. It is unconditional for sigma<1.
Moving posterior gradients or removal-secant derivatives still need
to be one such future test before NTE can be used.

## 6. Scope and next obligation

The new exact gain is that increasing multiaffine amplification
preserves BOTH native wide-row ratios with no k loss. Initial errors
and brackets amplify, while fine support remains the original one.
All row, prior and true-receiver conventions are explicit.

This does not close the marked receiving test, the small-relative-jump
signed current, or the accumulated Gaussian clock. For sigma>=1 it
also leaves the stated block-axis continuous-record extension open.
No isotropic kd stable kernel or independently refitted prior is used.

Sources reconstructed at use points:
SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306;
WRD28 v2 ae05db6c8808e79b242e127732bca2763afa2188;
BMA28 v2 f7212a3e3057e89d7ae34a8fdab0a908ca942835;
CER28 v2 receiving_continuous_threshold_exit_domination.md;
NTE28 v1 2e852ea208ba6e584b5c29e85033314994668c4b.

Fixed research deadline: 2026-11-18 04:39:15 UTC.
