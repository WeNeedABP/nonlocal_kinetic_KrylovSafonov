# ATT37: actual-prior tail and signed Euler transfer

Date: 2026-11-23. Author: established-results agent.

Status: **PROVED auxiliary transfer for the active selected rough residual**.
The compact measure introduced below is only an analytic old-test
comparison. It is not a truncated physical process, an independent
cohort, or a replacement Gaussian posterior in the actual current.
The original global constant floor and literal observer copy are left
unchanged. A compact prior can still be critical for the observer;
this note does not prove the unrestricted regularity target.

## 1. Exact dependencies and setting

The full sources used here are:

* LFC37, `repair_low_feature_complete_colored_current.md`,
  blob `7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`;
* SPS37, `repair_selected_power_row_sign_and_material_slack.md`,
  blob `c6d482634d11c24cb5a14405c3d8d46a8c757583`;
* SCC37, `repair_complete_subcritical_projected_prior_current.md`,
  blob `6f8adb9e45648f5b16d739e1be32bd9a3c803856`;
* the native compact-cap construction GCP35,
  blob `37236ccd745edc8334a58a80269949704ba4821a`, and audit
  `04ac8f9f3e409dfe538f0b01737dd10fc2b86838`;
* the actual-law source construction DCC35,
  blob `5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`, and audit
  `971f57c4998fad5e06cdca9f182b39d5b36fb543`;
* the native pooled ledger PGC35,
  blob `d51f6af0382a6a33828fdc439d07c9addbe04fd8`.

Fix the actual finite source measure mu, of mass M, and the actual
bounded disjoint features u_0,u_1 in [0,1]. At least one feature is
zero at every phase point. Let

    S={u_0+u_1>0},       k=c/p,       c>=2,  0<p<=1/2.

Assume S is contained in a fixed compact set and mu(S)>=m_*>0.
The Gaussian observer is K_Gamma, with

    L^T Gamma^(-1)L=kappa^2 I.

The intrinsic floor e>=0 is fixed in the comparison. For e=0,
assume each nonzero colored slot is positive; a slot which vanishes
identically contributes zero and can be omitted. Write

    P=K*mu,       a_i=K*(u_i^k mu),       x_i=a_i/P,
    T_i=p(x_i+e)^(p-1),
    T_*=sum_i g_e(x_i),
    g_e(x)=(x+e)^p-e^p-px(x+e)^(p-1).                 (A1)

These are the old Euler tests of the actual objective. No test is
evaluated under a different realized law.

## 2. Restriction of the analytic prior leaves the colored slots exact

Choose a measurable compact set B containing S, and put

    nu=1_B mu,      mu_t=mu-nu,      epsilon=mu_t(1),
    P_c=K*nu,      P_t=K*mu_t,      P=P_c+P_t.          (A2)

Since u_i=0 outside S, the colored densities satisfy the exact identity

    K*(u_i^k nu)=a_i=K*(u_i^k mu).                     (A3)

Let T_i^c,T_*^c be the algebraic tests A1 with P_c replacing P and
the SAME a_i,e,p,k. Define

    delta T_i=T_i-T_i^c>=0,
    delta T_*=T_*^c-T_*>=0,
    delta phi_i=K^*delta T_i,
    delta phi_*=K^*delta T_*.                          (A4)

For the colored tests, differentiation with respect to the base
density, with a_i fixed, gives

    0 <= d/dP [p(a_i/P+e)^(p-1)]
       <=p(1-p)a_i^(p-1)P^(-p).

Consequently

    0<=delta T_i
      <=p a_i^(p-1)(P^(1-p)-P_c^(1-p))
      <=p P_t^(1-p)a_i^(p-1).                         (A5)

If a_i=0 identically and e>0, delta T_i=0 exactly. The right side
of A5 is then unnecessary; it is never used as an infinity times zero.

For the base test,

    0<=x g_e'(x)=p(1-p)x^2(x+e)^(p-2)<=p,   0<=x<=1.

Thus, uniformly in the intrinsic floor,

    0<=delta T_*<=min(2,2p log(P/P_c)).                (A6)

## 3. Full colored receiving correction with its actual tilted weight

At a source with active feature u, let phi=delta phi_i. The complete
colored correction for a paired physical mark is

    B_delta=u_+^k phi_+ +u_-^k phi_- -2u^k phi
                  -k u^(k-1)phi(u_++u_--2u).         (A7)

LFC37's scalar Gaussian calculation applies to any positive test
bounded as in A5. Its sourcewise bound and full stable integration are

    int [B_delta]_- nu_sigma(dw)/2
       <=C k^(1-beta) kappa^sigma
          u^(k-1)phi(1+|m_phi|^2/k)^beta,
    beta=sigma/2.                                    (A8)

Here m_phi is the Gaussian noise mean under the ACTUAL positive
weight K delta T_i at that source. To integrate A8, put

    B_lambda(y)=int K(y-z)exp(lambda|Gamma^(-1/2)(y-z)|^2)dmu(z),
    0<lambda<1/2.

The same source Holder inequality as LFC, followed by A5, gives

    int mu(dz) u_i(z)^(k-1) int K(y-z)delta T_i(y)
                   exp(lambda p|Gamma^(-1/2)(y-z)|^2)dy
       <=p int P_t^(1-p) B_lambda^p
       <=p epsilon^(1-p)M^p(1-2lambda)^(-np/2).        (A9)

Jensen under this same tilted source law pays the moment in A8.
For ANY measurable even row 0<=r<=Q, including a feasible
old-test comparator chosen below, one therefore has

    int mu int r B_delta dm
       >=-C Q c^(1-beta)p^beta kappa^sigma
                       epsilon^(1-p)M^p,             (A10)

where dm=nu_sigma(dw)/2. The estimate retains all receiving values,
both signs of height curvature, and the entire stable tail. There
is no unweighted-to-posterior replacement in A9.

## 4. Base correction near the actual active support

Here is a precise geometric version which can later be applied on a
fixed positive calendar-age band. Work in whitened coordinates and
assume, after a translation, that

    Gamma^(-1/2)S subset {|z|<=R/32},
    Gamma^(-1/2)(supp mu_t) subset {|z|>=R},
    R>=R_min>=1.                                      (A11)

The set B in A2 may contain additional mass; no upper bound on its
whitened diameter is needed for this estimate. For |y|<=R/4,
the contribution to P_c from S and the separation of mu_t imply

    P_t(y)/P_c(y)
       <=(epsilon/m_*) exp(-c_0 R^2).                 (A12)

The Gaussian normalizing factor cancels. For example the tail
distance is at least 3R/4 while every source in S is at distance
at most 9R/32, so c_0 may be chosen as a fixed positive number.

For every source receiver z' with |Gamma^(-1/2)z'|<=R/8,
split the Gaussian convolution of A6 at |y|=R/4. Inside use
A12 and log(1+s)<=s. Outside use delta T_*<=2 and the
Gaussian tail from z'. The same split with the first two Gaussian
derivatives yields, after reducing the exponent constant,

    |delta phi_*(z')|
       <=C(1+epsilon/m_*) exp(-cR^2),
    |D_L^2 delta phi_*(z')|
       <=C kappa^2(1+epsilon/m_*) exp(-cR^2).          (A13)

The polynomial Hermite factors are absorbed by the Gaussian tail.
For sources in S and marks kappa|w|<=R/32, the entire segment
between z-Lw and z+Lw stays in the preceding receiver region.
Combining the derivative and value bounds gives

    |delta_w^2 delta phi_*(z)|
       <=C(1+epsilon/m_*)exp(-cR^2)
                                  min(kappa^2|w|^2,1).

For larger marks, use only |delta phi_*|<=2. Hence the FULL
stable base correction obeys

    int_S mu int r |delta_w^2 delta phi_*|dm
       <=C Q M kappa^sigma
          [(1+epsilon/m_*)exp(-cR^2)+R^(-sigma)].      (A14)

The last term is the literal large-physical-mark tail. It is not
deleted or replaced by a local covariance estimate.

## 5. The signed selected source transfer

Fix an actual active source and its original finite control annulus E.
The source feasible set is the original one:

    0<=r<=Q,      int_E r d dm<=c_z,
    d=delta_w^2 f_i=-H delta_w^2 u_i.                 (A15)

Use all additional original source constraints if any are present.
Neither c_z nor d changes when the analytic old tests are compared.
Let A,A_c be the corresponding FULL raw paired tests, including the
base test and all colored receiving births, and let

    pi=(k/H)u^(k-1)phi_i,
    pi_c=(k/H)u^(k-1)phi_i^c,
    delta pi=pi-pi_c>=0.

Write V,V_c for the suprema of int_E r A and int_E r A_c over
the SAME feasible set. If r_c is a compact-test maximizer, then

    pi c_z+V(c_z)-(pi_c c_z+V_c(c_z))
       >=delta pi c_z+int_E r_c(A-A_c)dm
       >=int_E r_c[(A-A_c)+delta pi d]dm.             (A16)

The second inequality is exactly delta pi times the actual
feasibility slack. It remains valid when c_z<0. In particular no
unpaid signed material price has been discarded. An approximate
maximizer gives the same statement after its error tends to zero.

At the active source, the last integrand is the sum of A7 for
the active correction, nonnegative inactive receiving births,
and minus delta_w^2 delta phi_*. Integrating A10 and A14 gives

    int_S [pi c_z+V(c_z)]dmu
       >=int_S [pi_c c_z+V_c(c_z)]dnu - Err_tail,       (A17)

where

    Err_tail=CQ c^(1-beta)p^beta kappa^sigma
                           epsilon^(1-p)M^p
       +CQM kappa^sigma
          [(1+epsilon/m_*)exp(-cR^2)+R^(-sigma)].      (A18)

This statement is uniform in the control annulus because its
negative parts were estimated by full stable integrals. The original
full J, including marks outside E, remains in c_z throughout.
The usual finite-stage measurable optimization is sufficient for
the comparator; it is not a new SLO physical-law construction.

On the common H plateau, the original material price is zero,
the row constraint is vacuous, and the original selected rough
value is nonnegative. Thus the original rough residual can be
bounded below by its active part in A17. The compact expression
on the right is ALSO only its active part. Positive compact
plateau credits must not be silently added to that right side.

## 6. Native interpretation on a fixed positive age band

GCP35 makes S a fixed compact phase set once H and the native
cap/collar parameters are chosen, before the classical stage.
PGC35 gives mu(S)>=M-C/H on the common plateau because D=H
there, so m_* can be fixed positive for large H.

The actual bounded stable row has uniformly tight finite-horizon
phase laws. One direct proof uses a smooth velocity exit cutoff
chi_R, equal to zero near the initial compact velocity set and
one at |v|>=R. Stable scaling gives

    sup |L_q chi_R|<=C b R^(-sigma).

Dynkin's formula stopped at the first velocity exit gives
P(sup|V|>=R)<=Cb T R^(-sigma); the kinetic identity
X_t=X_0+int_0^t V_s ds gives the corresponding phase tail on a
fixed horizon. The cutoff includes jump overshoots. This does
not truncate the actual process or remove its stable marks.

For a deterministic observer Gamma(t)=p Sigma(t) on a fixed
positive-age band, Sigma and Sigma^(-1) are bounded. Choose a
physical compact ball of radius R_phys containing the fixed
active support well inside it, and restrict ONLY the analytic
prior outside that ball. The constants in A11 can then be
arranged with R comparable to R_phys/sqrt(p), uniformly on the
band. In particular A18 becomes, with band-dependent constants,

    Err_tail<=C p^beta kappa(t)^sigma epsilon_R^(1-p)
       +C kappa(t)^sigma exp(-c R_phys^2/p)
       +C R_phys^(-sigma).                            (A19)

First choose the physical truncation radius after the native
parameters and age band, and then choose p small. This makes
the tail-transfer error as small as desired in calendar integral.
The original constant joint floor can remain wholly untouched,
so a valid original-prior floor/copy theorem can still be used.

## 7. Exact remaining scope

A17 is not a replacement of the actual current by a compact
physical history. It is a signed old-Euler comparator inequality
at the SAME active sources and the SAME feasible capacities.
It does not differentiate nu, nor assume that its restricted
mass evolves conservatively.

Moreover the compact comparison can have projected diameter
D of order R_phys/sqrt(p). Therefore D sqrt(p) need not be
small. SCC37's subcritical-diameter theorem does not automatically
apply. Critical compact mixtures and their selected rough/material
residual are still an open payment problem.

The unrestricted target hash remains
`7cec0ec9965a2ec783f4c80b2af915ee29632f24`.
