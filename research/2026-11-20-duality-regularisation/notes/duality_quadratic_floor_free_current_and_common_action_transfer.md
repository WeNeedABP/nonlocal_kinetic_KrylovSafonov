# Floor-free quadratic transfer of signed currents and the common action

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **QMT34**.
Status: exact same-carrier signed-kernel lemma, quantitative native
common-action transfer, and a source-paid small-mark bridge estimate.
No sign of the rough passive residual operator is inferred.

Complete inputs read: QFC34 **3cd104fadbbe9df03e9075dbdc5bfafec5161b74**;
QFF34 **949ea65754b77b3dd9e5481fa1a77b6ed45585e1**;
BVT34 **6f0cae330332ad429858616e5c58915dd793af89**, independently
audited at **9d0a7face04320e9cd4ef1648811a74c72f68956**; VSB34 v2
**462a7f83638590d849d77dd1b12a590759237a51**; and the full SDP34
stable-kernel derivative statement. All original native laws and
the j-first finite-parameter limiting order remain unchanged.

## L1. A nonlinear signed functional is Lipschitz without colour floors

Let mu be any finite positive latent measure, K_j(y)>=0 a probability
observation density for each literal latent state j, and L_j(y) a
signed scalar or finite-dimensional kernel satisfying

    |L_j(y)|<=A K_j(y).                              (L1)

The coefficient A is uniform; the kernels may retain the complete
original phase, row, bridge path and physical mark. For nonnegative
features f_i and g_i on this SAME carrier put

    a_i=K[f_i mu],       b_i=K[g_i mu],
    C_i(f)=L[f_i mu],
    T_0(a)=(a_1/(a_0+a_1))^2,
    T_1(a)=(a_0/(a_0+a_1))^2,
    J_L(f)=sum_i int T_i(a) C_i(f).                 (L2)

At a zero total density choose any classifier; the corresponding
current vanishes. Then

    |J_L(f)-J_L(g)|
                  <=3A sum_i int |f_i-g_i|dmu.      (L3)

For clarity, if pi_a=a_1/(a_0+a_1) and pi_b=b_1/(b_0+b_1),

    (b_0+b_1)|pi_a-pi_b|
       <=|a_0-b_0|+|a_1-b_1|,
    sum_i b_i |T_i(a)-T_i(b)|
       <=2 sum_i |a_i-b_i|.                        (L4)

The first inequality follows by expanding
(b_0+b_1)pi_a-b_1=-pi_a(a_0-b_0)+(1-pi_a)(a_1-b_1).
The second uses the two squares' Lipschitz constant two. Split the
difference in L3 into the changed current and the changed tests;
L1, L4 and contraction of positive observation prove the result.
This is the COMPLETE nonlinear test change, not a frozen-test bound.

## L2. Application to stable-observer Gaussian heat gains

Let K_h be the common autonomous kinetic stable observer from SDP,
or another declared observer with the same full relative derivative
bound in the physical velocity direction D:

    |D_D^2 K_h|<=C h^(-2/sigma)K_h.                 (L5)

Let P_l be ordinary common Gaussian convolution of actual covariance
l DD^T. Positivity implies the same bound for P_l K_h, uniformly for
ALL l>=0. Thus L3 applies to L=(1/2)Delta_D(P_l K_h), with
A=C h^(-2/sigma).

For the actual inputs f_i mu and g_i mu define their ordinary common
Gaussian quadratic-overlap gains

    H_Q(f)=M(P_(c_-Q)K_h[f_0mu],P_(c_-Q)K_h[f_1mu])
                                      -M(K_h[f_0mu],K_h[f_1mu]),
    e(f,g)=sum_i int |f_i-g_i|dmu,                  (L6)

where M denotes the integrated quadratic overlap. Integrate the
complete signed heat-derivative functional in L3. Also use the
one-Lipschitz property of M at the two endpoints. Together they give

    |H_Q(f)-H_Q(g)|
         <=C min(1,c_-Q h^(-2/sigma)) e(f,g).       (L7)

For the ORIGINAL stable clock nu_a(dQ)=c_a Q^(-1-a)dQ,
a=sigma/2, the elementary split at Q=h^(2/sigma)/c_- gives

    int_0^infinity |H_Q(f)-H_Q(g)|nu_a(dQ)
                                    <=C h^(-1)e(f,g).        (L8)

Both small and large original marks are retained. The factor h^-1
has not been called uniformly integrable.

## L3. Native common action transfers to the actual passive observed pair

At a fixed original physical time use the native feature fields

    f_i=(1+tau rho_(M_cap)(H_i))^(-p)

on the actual history carrier mu_t, and the immutable original cohort
features g_i=1_{I=i}. By QFF/VSB, after the original classical j limit
at fixed finite parameters,

    e_t:=sum_i int |f_i-g_i|dmu_t
                          <=C_T[p+alpha^p+alpha]+o_j(1).     (L9)

Use the SAME deterministic common observer K_h and SAME incoming
mu_t in QFC. Its whole finite common-Gaussian height action obeys

    int A_(G_Q)^native nu_a(dQ)
      >=chi_(p,U) int H_Q(passive)nu_a(dQ)
                                      -C chi_(p,U)e_t/h.   (L10)

This is direct substitution of L8 into QFC17. Its passive pair is
the actual K_h-observation of the original live cohorts, rather
than an independently resampled or future-conditioned law.

The inequality is also available to the corresponding physical
population TANGENT action: concavity gives

    X_G^native-D_G>=A_G^native.

This last comparison is in the favourable direction and does not
identify finite entropy gain with its larger tangent. The physical
common-branch rate multiplies both sides of L10 once.

On the QFF diagonal, write

    L=log(1/alpha), m=log L,
    p=c_p log L/L, M_cap=alpha^(-K), K>1,
    ell=L^(-B), delta=c_w log m/m, c_w B<1,
    w(h)=(H/h)^delta.

For fixed H,T and bounded physical-time weight, the exact error
integral is bounded by

    C[p+alpha^p+alpha] int_ell^H w(h)dh/h
       =C[p+alpha^p+alpha][w(ell)-1]/delta ->0.       (L11)

Indeed w(ell)=m^(c_w B+o(1)), while p and alpha^p are respectively
O(log L/L) and L^(-c_p). Thus a critical age factor is paid by the
actual native total-variation rate, not deleted. There is no colour
floor or inverse-floor loss anywhere in L10--11.

## L4. The actual small-mark height bridge can be frozen at the same phase

The same kernel lemma improves the signed matrix comparison when a
genuine original height bridge is used. At one original Gaussian
variance mark theta and incoming history j, let

    U_i(s)=E[u_i,end | actual bridge information at s],
    f_i(s)=F_p(U_i(s)),       f_i^pre=F_p(u_i,pre),
    D_(j,theta)=sum_i E D_(F_p)(u_i,end,u_i,pre).     (L12)

Keep the full initial germ, true endpoint, original source row and
actual bridge centre. BVT's proved maximal inequality is

    E sup_s sum_i|f_i(s)-f_i^pre|^2<=36D_(j,theta).  (L13)

Suppose the actual matrix part of this bridge is
(theta/2)A_s:D_D^2, with |A_s|<=C structurally. At each fraction
the signed kernel in L2 has the pointwise bound

    |(theta/2)A_s:D_D^2 K_h(y-centre_s)|
                    <=C theta h^(-2/sigma)K_h(y-centre_s).   (L14)

Apply L3 on the ACTUAL latent path carrier. The reference feature
is changed but the phase, matrix, mark, observer and path law are
not. Cauchy and L13, followed by integration in s, bound the entire
optimal-test matrix-action difference by

    C theta h^(-2/sigma) sqrt(M_in D_theta),         (L15)

with the corresponding incoming and birth masses if theta-dependent
row normalizations are included.

To state the original Palm consequence precisely, use a Gaussian
mixture of the actual positive physical row with rate
m_j(theta)c_a theta^(-1-a)dtheta, where m_j lies between fixed
positive bounds. Let B(t) be the integral of D_(j,theta) against
this ORIGINAL incoming/rate measure, summed over colours. It is
bounded by the original once-paid transformed-height curvature;
positive Gaussian-mixture Fubini proves this identification. No
auxiliary bridge capacity is substituted for it.

Restrict only this estimate to theta<=R(h)^2. Cauchy with
int_0^(R^2)theta^2 nu_a(dtheta)=C R^(4-sigma) yields

    |error_small(t,h)|
       <=C h^(-2/sigma)R(h)^(2-sigma/2)sqrt(M_in B(t)).

For R(h)=varrho h^(1/sigma), this becomes

    |error_small(t,h)|
       <=C varrho^(2-sigma/2) h^(-1/2)sqrt(M_in B(t)). (L16)

For delta<1/2, int_0^H w(h)h^(-1/2)dh is finite uniformly in ell.
The full physical-time estimate therefore tends to zero with the
original total birth, which VSB bounds by O(p) on the native family.
All row/acceptance normalizations remain in the measure before the
displayed Cauchy step; their boundedness supplies only structural
constants.

Changing the frozen pre-feature further to the original immutable
label on this SAME path uses L3 and L9. Its separate price is

    C R(h)^(2-sigma)h^(-2/sigma)e_t
                     =C varrho^(2-sigma)h^(-1)e_t.  (L17)

It vanishes after the actual weighted native passage in L11. The
L16 and L17 prices are different and must not be combined by falsely
giving the pre-to-passive difference an h^-1/2 factor.

## L5. Exact scope and the remaining signed operator

The floor-free result relies on a full relative derivative bound
such as L5. A Gaussian observer alone does not have that pointwise
bound in all receiving tails, so its earlier BVT floor-dependent
argument is not silently upgraded here. The stable and triangular
versions require their own verified full-tail kernel estimates.

L16 concerns the literal small-mark matrix functional where its
current tests are the quadratic tests of that actual bridge
population. It does not identify this functional with a differently
conditioned physical tangent. Each application must retain its
declared observation experiment. L10, in contrast, is already at
the fixed deterministic physical-base observer and applies to the
unconditional original carrier as stated.

The remaining passive residual action, including its positive
finite tail, may have an adverse signed contribution after phase
observation. Neither bounded first variations nor the vanishing
native transfer errors prove its sign. A complete argument must
combine the correctly allocated common action with the original
transport, small-flux/profile terms and actual time/age faces.
The present result removes artificial colour-floor costs from these
specific matched transfers; it does not remove that final operator
obligation or resolve the target theorem.
