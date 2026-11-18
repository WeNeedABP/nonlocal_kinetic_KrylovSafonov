# Exponential native weights with a positive mass term in the shared Brier current

Date: 18 November 2026 UTC. Author: `/root`.
Identifier: **EMB31**, version 1.
Status: proposed complete auxiliary current and conditional reduction;
independent audit requested. The signed spatial coefficient covariance
and the unrestricted target remain unresolved.

Adding a fixed multiple of the actual weighted mass changes the source
first variations, while leaving the physical observer's Brier square
and coefficient covariance unchanged. The positive floor in those
first variations pays the exponential product cross at the shared
output. It leaves a fixed fraction of the physical square, all native
curvature, and half of the exponential convexity source. The initial
mass deficit is small enough to compare the coarse face with the
nonzero mass offset at the fine face.

## 1. The unchanged actual law and the full exponential source

Use CPB v2, NFC31 and NPR31 v2 on their same common original law,
original immutable bit I, declared classical stages j, fixed strip
`[0,H]`, and literal expanding-box exit. These exact sources have
respectively the blobs

    9c264371414cff9e6206dfe9c9abb6c36147c00d,
    56d129073524b79e267918b34ce2af341689fe97,
    6701e4b48e0e6bda299adf99c30bd9d35faebad4.

They were read at this derivation. Write

    B=partial_t+v.grad_x+L_q,   q_0<=q(t,z,w)=q(t,z,-w)<=q_1,
    F=H_fold+B_range>=0,
    B F<=-c N,
    N=A_W+integral R_w nu(dw)+A_(B_range)>=A_F.          (EMB1)

The notation B for the generator is distinct from the backprojected
tests below. The deterministic barrier absorbs the original forcing
and approximation slack and includes all large receiving marks.
At the original compact entrance,

    E F_0<=C alpha+o_j(1).

The full receiver has `F>=B_range/2`, and F tends uniformly to infinity
at true box receivers at fixed alpha. The native bit fidelity is

    sum_i integral |clip_[0,1] W-i| dmu_(i,t)
                                    <=C alpha+o_j(1),          (EMB2)

uniformly in the strip. There is no additional cap or branch stop.

Fix a small theta>0, to be chosen at the coarse face, and put

    k=theta/alpha,   h=exp(-kF),   0<h<=1,
    s_w=h(t,z+(0,w))/h(t,z),
    Phi(s)=s-1-log s.

The complete convex chain rule gives

    B h >= c k h N + h integral q Phi(s_w) nu(dw).       (EMB3)

Every actual receiving h occurs here. This is precisely the original
common folded exponential; it is not an own-color exponential on a
different row. Small marks are paired before removing the cutoff.
The large-mark expression grows only linearly in F at the receiver,
and is integrable under the inherited `2 alpha<sigma` range bound.
Fold-corner measures are favorable and retained. At fixed j all
identities can first be made with the inherited smooth fold and
finite symmetric mark annuli.

## 2. A positive mass term changes only the first variations

Take TKH29 v2's genuine observer in the free chart
`Xi_r(x,v)=(x+rv,v)`, with

    partial_r G_r=L_(a_r,D_r)G_r,
    a_r(w)=a exp(-|w|/r^(1/sigma)),
    D_r w=(rw,w),   0<a<=q_0/8.                        (EMB4)

Its exact source is blob `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`.
All parameters are fixed before alpha tends to zero. No change to the
observer's actual shape equation is made.

Let `mu_(i,t)` be the original true-box-live tagged measure and define

    P_i(y)=integral G_r(y-Xi_r z)h(z)dmu_i(z),
    P=P_0+P_1,   u=P_1/P,   M=integral P,
    E=integral P_0 P_1/P,
    E_A=A M+E,   A=16.                                 (EMB5)

The total original entrance mass is denoted `m_*`; it can be normalized
to one, but the formulas keep it explicit. Always `M<=m_*`.
The functional is concave and homogeneous of degree one. Its current
first variations and their backprojections are

    b_0(y)=A+u(y)^2,   b_1(y)=A+(1-u(y))^2,
    B_i(z)=integral G_r(y-Xi_r z)b_i(y)dy,
    A<=b_i,B_i<=A+1.                                   (EMB6)

Euler homogeneity gives `sum_i integral h B_i dmu_i=E_A`.
The posterior derivative cancels in the usual envelope formula.
In the observer part, the added constant contributes zero because
both physical translation and the shape generator preserve the
integral of G. Thus its frozen-feature physical current is exactly
the same J_q as for E in NPR10.

## 3. Spend only half the exponential convexity source

Put `tau=1/2`. For a source test B, its true translated receiver B',
and any s>0, write `d=B'-B` and `ell=tau B+d`. On our range
`B,B' in [A,A+1]`, one has `ell>=tau A-1=7`. Direct minimization in s
gives

    tau B Phi(s)+(s-1)(B'-B) >= -D_tau(B,B'),
    D_tau(B,B')=d-tau B log(1+d/(tau B))
               =KL(tau B || tau B+B'-B),               (EMB7)

where `KL(a||b)=a log(a/b)-a+b`. The minimizer is
`s=tau B/ell`. Minimizing over all positive s is legitimate even
though actual receivers occupy a smaller set.

The function D_tau is jointly convex and homogeneous on `ell>0`,
as KL composed with two linear maps. Consequently, under the same
probability density G at the original sender,

    D_tau(B_i(z),B_i(z+(0,w)))
       <= integral G_r(y-Xi_r z)
                 D_tau(b_i(y),b_i(y+D_r w))dy.          (EMB8)

This is the same-output Jensen step. There is no receiving-dependent
posterior refit. Source, cross, and observer remain on the same law.

For positive a,b the integral Taylor formula for KL gives

    KL(a||b)<=(a-b)^2/(2 min(a,b)).

Here `|b_i'-b_i|<=1` and `|b_i'-b_i|<=2|u'-u|`. Hence

    D_tau(b_i,b_i') <= (b_i'-b_i)^2/[2(tau A-1)]
                       <=(2/7)(u'-u)^2.              (EMB9)

This bound holds at every mark size, at every height F, and even
arbitrarily close to a pure posterior. No relative endpoint ratio,
near-cap hypothesis, or source-height exclusion is needed.

## 4. The complete physical square, covariance, and actual observer

For each w use the original coefficient at its physical sender:

    N_i^w(y)=integral G_r(y-Xi_r z)q(t,z,w)h(z)dmu_i(z),
    N^w=N_0^w+N_1^w,
    W^w=N_1^w-u N^w.

Let delta denote output translation by D_r w. The exact PBS/NPR
paired identity is

    J_q=D_q+X_q,
    D_q=integral integral N^w(delta u)^2 dy nu(dw),
    X_q=integral integral delta W^w delta u dy nu(dw).   (EMB10)

Increment evenness at the original sender suffices. Source--receiver
symmetry is not assumed. The added mass in EMB5 has zero frozen-
feature contribution to both J_q and the copy generator.

The feature product cross is
`sum_i integral q h(s_w-1)(B_i'-B_i)dmu_i nu`.
Apply EMB7--9 to exactly half the source `h B_i q Phi(s_w)` in
EMB3. The remaining physical square is at least `(5/7)D_q`.
The true shape debit in EMB4 is

    D_copy=integral integral a_r(w)P(y)(delta u)^2dy nu(dw)
                                      <=(a/q_0)D_q<=D_q/8.     (EMB11)

This is the same full mark integral. In particular there is no
second spending of a separate reference Dirichlet form. The net
coefficient `5/7-1/8=33/56` exceeds one half.

At every positive floor, the complete current therefore satisfies

    dE_A >= [X_q+(1/2)D_q+S_N+(1/2)S_Phi]dt-dR_box^A,

    S_N=c k sum_i integral h B_i N dmu_i,
    S_Phi=sum_i integral h B_i
                         integral q Phi(s_w)nu(dw)dmu_i.       (EMB12)

Both displayed sources are nonnegative on their actual original
population. The exact Fenchel and output-Jensen surpluses could also
be retained; EMB12 merely drops them. No age-dependent integrating
factor is used.

All mark/output limits are justified by the already verified TKH
relative derivatives at a fixed positive floor and the classical
full receiving bounds. In particular D_q and X_q are finite there;
one does not subtract favorable infinity from an uncontrolled
infinity. The concave finite-removal secant obeys

    0<=R_box^A<=(A+1) times the true removed h mass.       (EMB13)

At fixed alpha and floor this tends to zero as j tends to infinity,
including velocity overshoots and continuous spatial exits. There
is no artificial mass padding in the physical law: A M is an actual
linear observable of its existing h-weighted mass.

## 5. The mass offset leaves a strictly positive coarse-to-fine gap

Fix a compact positive horizon interval `[T_1,T_2]` contained in the
declared strip. Under the unweighted original compact entrance, TKH
positivity gives a Brier overlap bounded below by `e_0>0`, uniformly
over this interval. The elementary bound `1-exp(-kF)<=kF` gives

    m_*-M(0)<=C theta+o_j(1).

Since Brier first variations lie in `[0,1]`, removing the initial
weight changes its overlap by at most this missing mass. Therefore

    E_A(0,T)>=A m_*+e_0-C(A+1)theta-o_j(1).            (EMB14)

Choose theta>0 fixed so that `C(A+1)theta<=e_0/4`. This choice occurs
after the fixed observer and before the alpha limit. The source is
not required to have an arbitrarily large exponential parameter.

For the fine face use the exact NPR/SFC sharp separation argument,
with no new stopping. Fix K>0, set

    r_f=alpha^(sigma K),
    L_alpha=(K/16)log(1/alpha).

The wrong original-bit branch has actual mass `O(alpha)+o_j(1)` by
EMB2. Correct-branch sources with `F>=alpha L_alpha` have weighted
mass at most `exp(-theta L_alpha)=alpha^(theta K/16)`.
Every remaining source has raw distance at most `alpha L_alpha`
from its own bit, because the barrier dominates twice the overshoot.
NPR's same-time sharp modulus then separates the two good phase
supports by at least `c alpha^(K/4)`. The identical TKH central-noise
choice `R_noise=alpha^(-K/2)` has a tail at most
`C exp(-c alpha^(-K/2))`, and its fine observed good supports are
disjoint. Bounded Brier first variations give

    E(T-r_f,r_f)
       <=C[alpha+alpha^(theta K/16)
                         +exp(-c alpha^(-K/2))]+o_j(1).        (EMB15)

This is a polynomial fine bound for every fixed K and the small fixed
theta chosen above. Since `M<=m_*` at every time,

    limsup_(alpha->0) limsup_j E_A(T-r_f,r_f)<=A m_*.

The nonzero mass offset is thus explicitly paid: the coarse face
exceeds the fine upper bound by at least `e_0/2` after the stated
limits. It is not incorrectly called a vanishing fine face for E_A.

## 6. Exact remaining sufficient condition

Define the actual original-law signed current

    C_EMB=X_q+(1/2)D_q+S_N+(1/2)S_Phi.

The following is sufficient for the original sharp-profile
contradiction, and is not established here:

    liminf_(alpha->0) liminf_j
       integral_(T_1)^(T_2) integral_0^(T-r_f)
                                 C_EMB(t,T)dt dT >=0.          (EMB16)

Indeed integrate EMB12, pay EMB13 in the classical limit at fixed
alpha/floor, and compare EMB14 with EMB15. This would force a
strictly positive quantity to be at most zero. A lower error smaller
than the fixed coarse gap would also suffice.

NVD's bit-to-actual-field and full receiving-velocity replacements
continue to apply to this h because they use only `0<h<=1`, the
same actual clipped-field budget, and the TKH observation. Thus the
unresolved covariance can again be taken to be spatial, with the
original q at the sender, at vanishing polynomial-floor error.

This note strengthens the conditional reduction: the feature is
exponential, the physical square has a uniform retained fraction,
half the convexity source remains, and the fine Brier estimate is
polynomial. It does not establish EMB16, does not make a generic
coefficient covariance positive, and does not transfer a source
budget to a changed law.

## 7. Full stable observer: possible extension, not used above

EMB9 has no endpoint-ratio loss, and EMB11 uses only `a_r<=q_0/8`.
Algebraically it therefore also pays a full stable copy intensity.
To replace TKH by that observer in a complete theorem one must
separately verify its full current integrability and all faces with
the true stable tails. That extension is not needed for EMB12--16
and is not silently imported here.

## Provenance and what changed

CFR31 already constructs the bounded exponential on the common law;
NFC31 strengthens its drift. NPR31 supplies the exact shared-output
source/product ledger and the unchanged-law face argument. The new
step is the actual linear mass term in EMB5 and the positive-floor
KL bound EMB7--9. This is distinct from adding fictitious output
densities, a fixed spatial reference multiplier, a changed law, or
a new stopping event. The new coarse comparison explicitly retains
and pays the same mass term at both faces.
