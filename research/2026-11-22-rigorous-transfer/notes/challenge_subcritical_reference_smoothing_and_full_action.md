# Subcritical reference smoothing preserves full native action

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **SRA35**.
Status: **complete auxiliary-law and test-transfer theorem; audit requested**.

For `0<sigma<1`, the first-increment balanced law permits a single
reference-smoothed native feature with O(h alpha) L1 fidelity, all fixed
intrinsic L1 derivative bounds, and O(alpha) FULL material and jump
variation on the same actual operational carrier. The large receiving
marks are paid by an exact held-resolvent tail domination. This also
transfers NVO's signed matrix remainder from the original feature to
this specified smoothed feature without an alpha/h loss.

No posterior identification, new adjoint law, uniform mesh choice, or
unrestricted target conclusion is asserted.

## 1. Inputs, provenance, and the first-increment IPB law

The actual clock arrangement is IPB35,
`communication_independent_poisson_balanced_full_native_law.md`, exact
**8de427d5326bea10958946dce12d203798c73ef0**, audited at
**29520e2030ec3b64091fafabbf7681af60e7ffd1**. Its physical pieces are
constant-c kinetic reference intervals of fresh Exp(mean h) duration.
Each surviving physical observation is followed by one independent
Exp(mean h) pure-velocity residual interval, with its row selected at
the preceding physical birth and held constant throughout that interval.
Every true exit stops the entire experiment with its actual receiver.

Use the first-increment substitutions of SBV35,
`challenge_subcritical_noneven_auxiliaries_pay_full_height_variation.md`,
exact **d84ab060fdaeb9c5f73197133430e0e19fbf6ac3**, audited at
**41f1c9cdd5593b6d90d6064dff5df97342a2d245**. Here and throughout this
note sigma<1. The residual rows need not be even; their convention is
LITERAL UNCOMPENSATED integration, with no added continuous drift:

    L_b F(v)=int [F(v+w)-F(v)] b(w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,      eta0<=b<=M.            (S1)

The original PDE row remains even. To make the IPB substitution
explicit, put P1=int(Delta_w F)_+ nu, N1=int(Delta_w F)_- nu and choose

    0<c<lambda,  0<eta0<lambda-c,  M>Lambda-c,
    eta=min(lambda-c-eta0,c+M-Lambda)>0.

The original pointwise source gives
`YF+lambda P1-Lambda N1<=C`. For K=(Y+L_c)F and residual extremum
R=eta0 P1-M N1,

    K+R<=C-eta(P1+N1).                               (S2)

A finite unpaired annular library, retaining its full eta0 stable floor,
approximates R from above with arbitrary fixed-stage error. SBV's
truncated-total-jump maximal bound supplies exactly the same conditional
modulus estimate used in IPB. All other IPB arguments use predictable
births, independent exponential means, and one incomplete terminal
cycle; they do not use evenness. Thus its height/source proof with S2
pays

    E F_terminal+eta_* int(P1+N1) dm<=C_*(H0+T)+error,
    int |YF|dm<=C_*(H0+T)+error,                       (S3)

where n,a are actual physical and auxiliary occupations and m=n+a.
The constants are structural, and h is selected after the classical
stage and library exactly as in IPB. Compensation of absolute height
jumps gives SBV's full path variation and maximal-height first moment.
For the original feature G=exp(-alpha F/2), 0<=G<=1, consequently

    V_G:=int [|YG|+J1_G]dm=O(alpha),
    J1_G(z)=int |G(z+(0,0,w))-G(z)|nu(dw).             (S4)

This supplies the precise resource needed below. More generally, the
analytic assertions hold for any such actual balanced law and original
bounded G for which V_G is finite, with V_G retained on the right.

KVO35, exact **355789096cb05e26b90bc07ee54fcee6a3c48a05**, audited at
**615b4950d8e0332aa8979532d573a08905084d38**, supplies the stopped
physical-birth argument. BVO35, exact
**72ae0e9d9b54803536b6d2fecfb458e43e7f9c50**, supplies the actual versus
virtual auxiliary resolvent identity. Those COUNTING identities apply
to S1 without change; the required constant-row kernel bounds are
proved in Section 4 below.

The relative kinetic kernel derivatives used in Section 3 were already
verified in SKR28 v2,
`../../2026-11-17-evening-continuation/notes/product_stable_kernel_relative_derivatives_and_cell_current.md`,
exact **d6d1362764f835a282ded962c6af64925e17fe31**. That entire source was
read, and the primary theorem was reopened. No novelty is claimed for
the kernel estimates themselves.

## 2. O(h) times the actual variation: both physical and auxiliary carriers

Fix a calendar margin tau>0 and 2h<tau. Write

    n_tau=n|{t<=T-tau},  a_tau=a|{t<=T-tau},
    m_tau=n_tau+a_tau.

These restrictions are by BASE calendar, not by a random future event.
Let p_p and p_a denote, respectively, the probabilities of true
noncalendar physical termination and true auxiliary termination.
Set

    E_*=V_G+p_p+p_a.                                  (S5)

Choose a bounded test extension H with 0<=H<=1 agreeing with G on the
actual live source box. It may be a compact smooth cutoff of the fixed
classical field on a larger finite box; enough regularity is C1 in t,x
and C2 in v with bounded extended generator. No source equation is
assigned to H outside the live region, and it need not agree with G at
all exterior receivers. The latter values are handled by the true exit
debit, while original G at the true receiver remains in the stopped
variation formula.

Let P_s be the constant-c kinetic reference on full spacetime,

    P_s H(t,x,v)=E H(t+s,x+s v+I_s,v+J_s),
    I_s=int_0^s(s-u)dJ_u,                             (S6)

with full isotropic stable J. For every h<=s<=2h,

    int E_z|H(Z_s)-G(z)| dm_tau(z)<=C h E_*.            (S7)

For a_tau this is KVO's stopped calculation with the pathwise total
variation inequality instead of the stopped square identity. Its
physical-birth intensity is a_tau/h. Until any elapsed u<=2h the
independent physical observation survives with probability at least
e^(-2). Actual physical variation and the single physical terminal
exit therefore bound the left side by `C h(V_G+p_p)`.

Here is the additional physical-occupation version. At a physical
source sampled inside one physical interval, compare the next s units
of full reference motion, stopped at its first true guard exit, with
the remaining portion of that SAME actual physical interval. Conditional
on the current source, exponential memorylessness supplies survival
factor e^(-u/h)>=e^(-2) for each u<=s. After summing over starting
occupation times and using Fubini, any actual variation event in a
physical interval is counted for a set of preceding starting times of
length at most s. Thus its total contribution is at most
`e^2 s int[|YG|+c J1_G]dn`.

For the guard-exit contribution, only starting times within s before
the one actual physical termination can contribute after the same
survival comparison. Their total length is at most s. Hence

    int n_tau(dz) P_z(true guard exit before s)
                              <=e^2 s p_p.

The calendar margin excludes terminal T from these future segments.
Bounded H contributes at most one on a virtual-exit event. This proves
S7 for n_tau as well. In particular it does not assume a density for n
or replace its future segment by a new actual law.

## 3. The checked relative kernel theorem and all intrinsic L1 derivatives

The primary source is H. Hou and X. Zhang, *Heat kernel estimates for
nonlocal kinetic operators*, arXiv:2410.18614v2, Theorem 1.1,
equations (1.13)--(1.14), and Remark 1.3:

https://arxiv.org/html/2410.18614v2

Its coefficient kappa(w) depends only on the mark and satisfies fixed
bounds and annular cancellation. We apply it ONLY to the constant
isotropic c reference in S6, where these hypotheses hold. The paper's
Remark 1.2 explicitly distinguishes this autonomous setting from future
inhomogeneous extensions. It supplies no theorem for our original
measurable kinetic row.

Matching lower and fixed-order upper profiles gives, for every fixed
pair of derivative orders j_x,j_v,

    |D_x^(j_x)D_v^(j_v)p_s(x,v)|
       <=C_j s^[-j_x(1+1/sigma)-j_v/sigma] p_s(x,v).    (S8)

Starting-velocity derivatives act as `s D_x+D_v` on the noise kernel
and have the same velocity scale. The first derivative ratio also gives
local translation comparison by integrating the logarithmic derivative;
in particular shifting the starting velocity by |w|<=r=h^(1/sigma)
changes the kernel by at most a structural factor for h<=s<=2h.
This is the same fixed-order kernel fact as SKR28, used on the direct
reference rather than its FRA convolution.

For a nonzero mixed derivative, subtract the numerical constant G(z)
inside its zero-mass differentiated kernel. S8 and S7 give

    int |D_x^(j_x)D_v^(j_v) P_sH|dm_tau
       <=C_j h E_* (h r)^(-j_x) r^(-j_v),
       r=h^(1/sigma).                                (S9)

No derivative of the subtracted constant is taken. The source point is
fixed when making the estimate, as in KVO's Fisher argument.

For second derivatives this says

    int [r^(sigma+2)|D_x^2 P_sH|
          +r^2|D_xD_v P_sH|
          +r^(2-sigma)|D_v^2 P_sH|]dm_tau<=C E_*.       (S10)

These are ABSOLUTE L1 Hessian bounds. For first derivatives, the weights
are r in x and r^(1-sigma) in v. All statements keep their intrinsic
weights; no unweighted derivative bound is claimed as h decreases.

Choose a fixed nonnegative smooth theta supported in (1,2), with integral
one, and define the SINGLE feature

    g_h(z)=int_1^2 theta(u) P_(hu)H(z)du.              (S11)

Then 0<=g_h<=1, S9--S10 hold for g_h, and

    int |g_h-G|dm_tau<=C h E_*.                       (S12)

The extended reference generator A_c=Y+L_c commutes with its semigroup.
Integration by parts in the smooth age variable gives the exact identity

    A_c g_h=-(1/h)int_1^2 theta'(u)P_(hu)H du.

Because integral theta'=0, subtract G(z) again and use S7 to obtain

    int |A_c g_h|dm_tau<=C E_*.                       (S13)

One may first use the declared regular test extension and then bounded
approximation. No derivative or source value of H outside the live box
is used to bound the right side; only its bounded terminal discrepancy
and the original actual variation enter S7.

## 4. Constant residual resolvents dominate their large receiving tails

The following elementary kernel fact includes the possibly non-even
constant rows S1. Let p_t^b be their velocity density. Uniformly in b,

    p_t^b(y) asymp t/(t^(1/sigma)+|y|)^(d+sigma).       (S14)

Here is a direct proof sufficient for this note. Split off an isotropic
eta0/2 stable process. For the remaining row split marks at
r_t=t^(1/sigma). The small-mark process is uncompensated and has finite
variation. Its total jump length divided by r_t has a bounded exponential
moment of every FIXED positive order, since

    t int_(|w|<=r_t) [exp(theta|w|/r_t)-1] b(w)nu(dw)

is bounded structurally for fixed theta when sigma<1. The remaining
large marks form a compound Poisson law with parameter bounded above
and below structurally and one-jump density bounded by a structural
multiple of

    q_(r_t)(y)=C r_t^(-d)(1+|y|/r_t)^(-d-sigma).

The isotropic floor density is comparable with q_(r_t). Translation by
the small-mark process preserves the upper comparison, using its bounded
polynomial moments and the elementary polynomial translation ratio of q.
The convolution inequality `q_r*q_r<=C q_r`, followed by the Poisson
series, preserves it under the large marks. For the lower comparison,
the remaining full process stays within L r_t with probability at least
one half for a structural L, by SBV's truncated-total-jump maximal
estimate. Convolving the isotropic floor on that event gives the lower
bound. Every full tail is retained. No annular centering of b was used.

Let the probability resolvent density be

    R_h^b(y)=(1/h)int_0^infinity exp(-t/h)p_t^b(y)dt.

By S14 it is comparable to `r^(-d)R_1^0(y/r)`, where r=h^(1/sigma).
Since d>=1>sigma, direct integration gives

    R_1^0(y) asymp |y|^(sigma-d),  0<|y|<=1,
    R_1^0(y) asymp |y|^(-d-sigma), |y|>=1.             (S15)

At the origin its integrable singularity is understood as a density.
Put `nu_r(dw)=1_(|w|>r)nu(dw)`. Then

    nu_r(y)<=C h^(-1)R_h^b(y),
    (R_h^b*nu_r)(y)<=C h^(-1)R_h^b(y).                (S16)

For the second assertion scale r=1. On |y|<=2, convolution with
`1_(|w|>1)|w|^(-d-sigma)` is bounded because that latter kernel is at
most one and R_1 has integral one; R_1 is bounded below on this ball.
For |y|>2 split |w|<=|y|/2 and its complement. In the first region
R_1(y-w)<=C|y|^(-d-sigma); in the second the jump density is at most
C|y|^(-d-sigma). Their total integrals are finite. Uniform comparison
S15 proves S16 for every held row.

Write n_I for physical occupation carrying the selected next residual
index. The BVO counting identity and full virtual continuation give

    a_tilde=sum_I (R_h^I)^* n_I=a+e_a,
    ||e_a||=h p_a.                                    (S17)

All restrictions by {t<=T-tau} commute with these velocity operators.
Since each held row is constant, S16 can therefore be applied before
summing I, giving the crucial SAME-CARRIER receiving estimate

    (m_tau*nu_r)<= (C/h)(a_tau+e_(a,tau)).              (S18)

For n_tau use the first inequality of S16 separately on each n_I.
For a_tau use a_tau<=a_tilde_tau and the second inequality. The error
retains its true base and has mass at most h p_a. This is an inequality
of positive phase measures, not an asserted PDE at virtual receivers.

## 5. Full native action of the same smoothed feature

Define `e(z)=|g_h(z)-G(z)|` at live bases and all receiving velocities;
it is at most one. For |w|<=r, S8 and its local translation comparison
show directly, with the SAME numerical constant G(z), that

    |g_h(z+(0,0,w))-g_h(z)|
       <=C (|w|/r) int_1^2 theta(u)
                         E_z|H(Z_(hu))-G(z)|du.       (S19)

Indeed integrate the starting-velocity derivative along the segment of
length |w|. Each shifted kernel is comparable with the original kernel;
no modulus or derivative of G at a shifted source is invoked. Since
sigma<1, integrating |w|/r on |w|<=r against nu gives C r^(-sigma)=C/h.
S7 consequently pays the small-mark first variation of g_h by C E_*.

For |w|>r use the literal receiving decomposition

    |Delta_w g_h(z)|<=|Delta_w G(z)|+e(z+w)+e(z).

The original first term is paid by V_G. The sender error is paid by
`nu(|w|>r)<=C/h` and S12. For the receiver error apply S18:

    int m_tau(dz) int_(|w|>r)e(z+w)nu(dw)
       <=(C/h)int e d(a_tau+e_(a,tau))
       <=C E_*+C p_a.                                (S20)

The last step uses S12 on a_tau and the bounded true virtual-error mass.
Thus the ENTIRE first-increment action, without a small-mark omission,
satisfies

    int J1_(g_h) dm_tau<=C E_*.                       (S21)

Combining S13 and `|L_c g_h|<=c J1_(g_h)` proves

    int [|Yg_h|+J1_(g_h)]dm_tau<=C E_*.               (S22)

For any original or auxiliary row bounded above, even or not in the
literal sigma<1 convention, this also pays |L_b g_h|, paired absolute
curvature, and Gamma_b(g_h), because g_h stays in [0,1]. These are the
full original-coordinate actions of the SPECIFIED g_h under the SAME
actual operational carrier. It is not an observed posterior.

With the legal KVO-type native exhaustion, the height guard is of order
1/alpha below half the two-height separation and the velocity guard is
of order alpha^(-1/sigma). SBV's maximal estimate remains valid for S1.
Choose the source boxes, stage, library and h in the established order.
Then V_G,p_p,p_a are O(alpha), so S9--S10 and S22 are O(alpha), while
S12 is O(h alpha). No structural relation h versus alpha is assumed.

## 6. A signed matrix remainder can now be tested against g_h

NVO35, exact **d4666281c91eec44d24b557481f79e5e53fc7c11**, audited at
**4f8ef1e22d02e17812499337e773a1117ddccb6b**, gives for its source
restriction before T-tau an absolute small-mark remainder bound

    |R_delta|<=C delta^(4-sigma) h^(-1) J_h^*(n|K0),

where J_h is a fixed intrinsic velocity Gaussian (its width constant
may differ from BVO's original choice). S14 implies uniformly for all
held residual rows that this Gaussian is bounded by C R_h^I. Hence

    |R_delta|<=(C delta^(4-sigma)/h)(a_tau+e_(a,tau)).

S12 and the bounded virtual error now yield

    |<R_delta,g_h-G>|<=C delta^(4-sigma) E_*.           (S23)

Together with NVO's already paid ORIGINAL-feature signed pairing, this
proves an O(alpha) signed pairing against g_h itself in the native
regime. The transfer uses its O(h alpha) L1 discrepancy, not a generic
O(alpha) label error. It supplies no such estimate against an unrelated
binary posterior or entropy derivative.

## 7. Exact limits

This is a sigma<1 consequence of first-variation resources, not an
all-order assertion based on quadratic energy alone. Its row kernels
are constant only during the declared residual pieces; the original
PDE can remain arbitrarily measurable. Every large receiver, true exit,
and small jump is accounted for.

The smoothing scale is still the actual implementation h. The actual
carrier has not become a local diffusion law, and its two-mode current
has not been replaced by a fictitious adjoint equation. The new scope
is one common smooth native test with full paid action and an explicit
same-carrier signed-remainder transfer. The unrestricted target and
fine spatial communication remain open.
