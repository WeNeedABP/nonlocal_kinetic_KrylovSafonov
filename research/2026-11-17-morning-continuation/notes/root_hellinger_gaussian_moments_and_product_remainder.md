# Hellinger Gaussian moments and a three-copy remainder budget

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **HGR27**, version 1.
Status: proposed exact Gaussian moment lemma and actual small-mark remainder
bound; independent audit requested. The complete nonlocal current is open.

The independent-copy device was proposed by `/root/alternative_route`.
This note pays its Gaussian fourth-order remainder on the SAME latent
priors and original Gaussian noise. It does not replace that noise by a
broader kernel, change an original bit, or discard the remaining marks.
The tensorized full current and source chronology are treated separately.

## 1. A Gaussian posterior moment with its Hellinger factor retained

Let positive colored measures mu_0,mu_1 have total mass at most one. Add
the SAME independent nondegenerate Gaussian noise with actual covariance
Gamma in R^n, and write

    P_i=mu_i*p_Gamma, h=sqrt(P_0P_1), H=int h.

Under color i, let E_(i,y) denote the actual Gaussian posterior, and let
Z=Gamma^(-1/2)(y-latent) be its original standardized noise. If one color
has zero mass, all the conclusions below are zero and require no ratio.
Otherwise H>0. For every t>=0,

    int h E_(i,y)[1_(|Z|>t)]dy
                 <=min(H, C_n exp(-c_n t^2)).              (HGR1)

The first bound is immediate. For the second, conditional Jensen and
Cauchy--Schwarz give exactly

    int sqrt(P_i P_(1-i)) a_i
      <=sqrt[(int P_(1-i))(int P_i a_i^2)]
      <=sqrt[mu_(1-i)(1) mu_i(1) P(|G|>t)],
    a_i=E_(i,y)1_(|Z|>t), G~N(0,Id_n).                    (HGR2)

The ordinary Gaussian tail gives HGR1. This uses only finite prior mass,
not a latent position or velocity moment.

For every fixed integer m>=0 and 0<=a<=a0<infinity, split the layer-cake
integral at t_*=C sqrt(log(e/H)), with C large enough in terms of n.
HGR1 then implies

    int h E_(i,y)[(1+|Z|^m)exp(a|Z|)]dy
       <=C_(n,m,a0) H [log(e/H)]^(m/2)
                         exp(C_(n,m) a sqrt(log(e/H))).    (HGR3)

For completeness, below t_* use the H bound in HGR1 and the value of the
increasing weight at t_*. Above t_* use the Gaussian-tail bound, integrate
the derivative of (1+t^m)exp(at), and complete its square. Choosing C
larger if necessary bounds that tail by the same right side, uniformly
for a<=a0. For m=0 the logarithmic power is one. The exact constants and
the harmless replacement of log(e/H) by log(C/H) do not affect the claim.

In particular the fourth Gaussian remainder retains H times a squared
logarithm, with the displayed exponential-in-square-root factor. A bound
by a broader colored density is not used.

## 2. Actual even small marks and their original Gaussian remainder

At one physical time use the actual original even row
lambda<=q(w)=q(-w)<=Lambda with nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2.
The row may retain latent history. In the free phase variable the jump
map is L_s w. Let r=T-s, R=r^(1/sigma), a_kin=(2-sigma)/sigma, and use

    Gamma=2theta int_s^T (T-u)^a_kin L_u L_u^T du,
    L_s^T Gamma^(-1)L_s=(a_kin+2)theta^(-1)R^(-2)Id.         (HGR4)

Fix 0<b<=1 and split at |w|<=bR. The exact paired Taylor identity gives

    S_Gamma(L_(small)^* mu_i)
       =sum_jk D_j D_k N_i,jk +F_i,
    N_i=S_Gamma(A_lat mu_i),
    A_lat=(1/2)int_(|w|<=bR)ww^T q(w)nu(dw),               (HGR5)

where D_j=L_(s,j) dot grad. The SAME actual row at its original sender
is used inside N_i and F_i. Gaussian fourth derivatives and the integral
Taylor remainder imply

    |F_i(y)|<=K_(b,theta,R) P_i(y)
                         E_(i,y)[(1+|Z|^4)exp(a_b|Z|)],
    K_(b,theta,R)=C Lambda b^(4-sigma)theta^(-2)R^(-sigma),
    a_b=C_(d,sigma)b/sqrt(theta).                         (HGR6)

Take a_b<=a0 for the uniform constants below. To check HGR6 directly,
the normalized shift is at most C b/sqrt(theta); each fourth derivative
contributes its fourth power, a degree-four Gaussian polynomial, and the
shift likelihood exp(a_b|Z|) times a bounded factor. Integrating |w|^4
against the full small-ball stable measure gives b^(4-sigma)R^(4-sigma).
The leverage contributes theta^(-2)R^(-4). Every compensation and paired
second difference is kept; the residual has zero mass in the observed
variable. Its sign need not be positive.

The Hellinger first variations are (1/2)h/P_i. Thus the EXACT remainder
contribution satisfies

    |E_H,F|=|(1/2)sum_i int (h/P_i)F_i|
      <=C K_(b,theta,R) H [log(e/H)]^2
                         exp(C a_b sqrt(log(e/H))).        (HGR7)

This is a local-in-physical-time, full-observation statement. It concerns
only the displayed small-mark Taylor remainder, not the untouched original
medium or large mark current.

Under the usual structural choice theta=c_theta b^(2-sigma),

    K_(b,theta,R)=C b^sigma/r,
    a_b=C b^(sigma/2).                                    (HGR8)

Here c_theta>0 is fixed, with its dependence retained in C. No derivative
of b, theta or the cutoff label is included in HGR7. If those parameters
are varied, their actual derivatives are additional terms.

## 3. Independent copies, separate covariance coordinates

Take k independent copies CONDITIONAL ON THE ORIGINAL COMMON COLOR.
The two unnormalized product populations have masses mu_0(1)^k and
mu_1(1)^k. In block j use a declared Gaussian covariance Gamma_j, with
colored observed densities P_(i,j), affinity h_j and integral H_j.
The joint colored densities and affinity are

    P_i^prod=product_j P_(i,j),
    h_prod=product_j h_j, F=int h_prod=product_j H_j.       (HGR9)

The physical and covariance parameters in different blocks are kept
independent while differentiating. A small-mark remainder in block j
contributes exactly

    E_(prod,F,j)=(product_(ell!=j) H_ell) E_(H_j,F_j).      (HGR10)

This follows by the linear product equation and the joint Hellinger
first variation. It is not obtained by differentiating H^k in one shared
covariance variable. The latter operation would introduce product-rule
terms into a coefficient-potential derivative.

Assume all blocks are observations of the SAME one-copy colored prior
and Gamma_j<=Gamma_max in Loewner order. Let H_max and B_max be that
prior's ordinary Hellinger and Brier risks under Gamma_max. Adding the
positive Gaussian covariance Gamma_max-Gamma_j is a common observation
channel; its Hellinger affinity increases by Cauchy--Schwarz. Therefore

    H_j<=H_max,       H_max^2<=B_max.                     (HGR11)

The second bound uses total mass at most one. No physical law is changed
by this comparison, and the SAME original bit is retained in each block.

For every fixed a0,m and k>=3, elementary boundedness of

    x [log(e/x)]^m exp(C a sqrt(log(e/x))), 0<x<=1/2,

uniformly for a<=a0, proves

    (product_j H_j) [log(e/H_j)]^m
                          exp(C a sqrt(log(e/H_j)))
       <=C_(k,m,a0) H_max^(k-1)
       <=C_(k,m,a0) B_max.                              (HGR12)

At k=3, keep the two other affinity factors and bound the single decorated
factor by its finite supremum. Thus the third copy pays ALL fixed powers
of the logarithm and the displayed subpower exponential using the original
LINEAR Brier budget. The constant depends on the declared copy count and
weight, not on the small affinity or observation width.

Combining HGR7, HGR10 and HGR12 gives the actual tensorized remainder bound

    sum_j |E_(prod,F,j)|
          <=C_(k) max_j K_j B_max,           k>=3.         (HGR13)

All k blocks' original physical mark currents remain in their equations.
Only their fourth remainders have been estimated here.

## 4. A concrete logarithmic-width payment and its limitations

Suppose the common upper covariance Gamma_max,z is one of the SAME-law
Gaussian families whose full-phase width budget is established in SFF:

    int B_max,z dz <= C.                                  (HGR14)

Keep its physical/birth weights and predeclared finite positive floors.
At each block use comparable copies so that HGR4--8 hold uniformly and
Gamma_j<=Gamma_max,z. The critical conversion dr/r=sigma dz, up to
orientation, then gives the corresponding absolute small-remainder cost

    int r sum_j |E_(prod,F,j)| dz
                                  <=C_k b^sigma.          (HGR15)

Equivalently integrate the physical remainder against its actual lag
measure |dr|, retaining all other weights. If a different covariance
surface or physical-time measure is used, its Jacobian must be inserted;
HGR15 is not an assertion that every covariance-domain integration has
this measure.

This is a real gain over taking one Hellinger affinity and estimating
its width integral by the square root of the width length. It does not
close the target. In particular:

- The k-copy physical current has k full mark blocks. A risk-proportional
  leverage clock sums over them; tensor powers do not defeat the scalar
  critical-clock Gronwall factor by themselves.
- The covariance-divergence potential must still be integrated in its
  actual independent coordinates. The kinetic covariance family, its
  aperture sides, moving domain and coarse/fine surfaces remain.
- Differentiating a normalized cutoff label adds its real label term;
  HGR7 contains no unpriced physical derivative of a measurable row.
- Medium and large physical marks have not been replaced by the fourth
  remainder. Their complete signed current remains compulsory.
- Sending b to zero can change coarse-copy scales and constants. HGR15's
  small factor alone is not a proof that all other faces stay uniform.

## Provenance

The Gaussian derivative construction follows the independently checked
same-prior argument in BGR27 v2,
`alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
blob `bd492bf2be595774ac9e6634a668012f8a67462c`, but uses the Hellinger
first variation and HGR1--3 rather than the bounded Brier defect.

SFF27, `alternative_unkilled_selected_gaussian_power_fine_face.md`,
blob `320742338a112dfbad318460c9729acc6d46aacc`, provides HGR14 at its
actual full-phase scope. MHD27,
`joint_current_matrix_hellinger_covariance_divergence.md`,
blob `c2e0d07b80642e25a6ac6931f9572e9bb28002da`, supplies the separate
matrix current whose tensorization motivated this calculation. The
independent-copy construction itself is being recorded by
`/root/alternative_route`; this note proves only the moment/remainder
interface stated above.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
