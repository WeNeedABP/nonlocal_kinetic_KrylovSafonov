# Independent audit: full natural determinant pressure with a positive covariance ridge

Date: 2026-11-17 UTC. Reviewer: /root/native_information.
Target: **NME26 v1**,
\`notes/fourier_full_natural_row_determinant_pressure_and_ridge_defect.md\`.
Frozen target Git blob: **75b33d8e8b1f2a0f8e560e155166d711ee565f85**.
Verdict: **NO_GAP_FOUND at the stated auxiliary scope.**

The target was fetched by its exact blob and read in full. The complete
MPE antecedent, blob 2cfd792ddee298a6fb368978e95f2f5f427ad6a4, was also
fetched and read in full. The reviewer read the complete NVR v1
9076534d2c74641282dcd294fae3d4d1a6f0c625 and BCV v2
8be4e3e3899e49b9e9d41c6d86144feef922d328 before this audit. NLA v2
a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 had already been read in the
same window. The calculations below were reconstructed, rather than
inferred from a summary or numerical test.

The reviewer did not author NME. The reviewer had independently
reconstructed the affine ground-ratio sector before learning that NVR
already contained it; this is disclosed provenance, not a claim of
independent novelty for that sector.

## 1. Exact scope and moments

NME keeps the ordinary conservative actual natural population, with
Q=q g'/g, the canonical natural drift, every receiving tail, and the
genuine constant eta reset already included once. It assumes
d+2sigma>3 and an actual moment p_0>3 below d+2sigma. BCV's full-tail
Lyapunov proof supplies that moment from the unchanged eta birth.

The Student spatial width epsilon_0 remains fixed and positive. Its
convolution with covariance-2a Gaussian noise obeys partial_a=Delta.
The covariance ridge zeta also remains positive in every complete
physical/heat identity. Only the explicitly identified compression
defect is later sent to zero. Neither phase density nor a conditional
covariance floor is presumed.

## 2. Natural drift and inverse-pressure production

Write l=L_Q V and Gv=Gamma_Q(V). The NVR directional bound
l l^T<=C_L Gv gives

    E_y|C^(-1/2)l|^2<=C_L D,
    E_y|C^(-1/2)(V-u)|^2=tr(C^(-1)Sigma)<=d.

Cauchy--Schwarz therefore bounds the mixed covariance drift by
sqrt(C_L d D). Including both symmetric cross terms gives exactly

    tr(C^(-1)B)>=D-2sqrt(C_L d D)
                         >=D/2-2C_L d.

The last inequality is the scalar completion of
D/2-2sqrt(C_L d D)>=-2C_L d. It requires no fourth moment.

The actual reset matrix is a_*[Sigma_eta+V V^T]. After conditional
expectation its inverse trace is the stated sum of
tr(C^(-1)Sigma), u^T C^(-1)u, and tr(C^(-1)Sigma_eta).
Retaining only the last positive term gives
D>=a_* c_eta tr(C^(-1)); expanding the other term as
d-zeta tr(C^(-1)) does not create a necessary negative loss.
Arithmetic-geometric mean then gives NME11 with coefficient
kappa a_* c_eta d/2. At q=1+1/d the inverse determinant exponent
is indeed kappa+1/d=3/(2d).

The complete tails in the directional sector and second-moment
bounds are those of NVR/BCV; no evenness of the natural Q is used.

## 3. Physical covariance and the ridge-compression sign

From the actual continuity, first-moment and second-moment equations,
with A=V-u, the centered covariance identity is

    D_t Sigma=B-m^(-1)div T-G Sigma-Sigma G^T,
    G_(i,k)=partial_k u_i.

For C=Sigma+zeta Id, C^(-1)Sigma=Id-zeta C^(-1). Consequently the
trace of the two mean-gradient terms is

    -2 div u+2zeta tr(C^(-1)G).

This verifies the extra positive term in D_t log det C. For
H=m^q(det C)^(-kappa), 2kappa=q-1, the coefficient of
H div u in partial_t H+div(uH) is exactly
-q+2kappa+1=0. The remaining ridge term is therefore

    -2kappa zeta H tr(C^(-1)G),

with the MINUS sign shown in NME8. It can be adverse under
compression and has not been discarded.

Integrating the tensor divergence gives

    F_zeta=-kappa sum_k int T_(k):
                               partial_k[(H/m)C^(-1)].

No hidden derivative of m or C is missing from this coefficient.
Moving the full B production to the left gives NME9, and the
sector lower bound gives NME10 with the displayed bounded clock.
The signed tensor flux F_zeta remains in that inequality.

## 4. Fixed-positive-parameter global legality

The Student relative score survives convolution with the positive
Gaussian. Centered differentiation gives

    partial_k Sigma
       =E_y[(A A^T-Sigma)score_k],

and

    partial_k u=E_y[A score_k].

The bounded relative score proves both inequalities in NME13:
the first in quadratic-form order, and the second by scalar
Cauchy--Schwarz tested in every vector direction. Since C>=zeta Id,
these imply bounded relative derivatives of C, H, and the coefficient
(H/m)C^(-1), at fixed epsilon_0,zeta.

The bound H<=zeta^(-kappa d) M_(epsilon_0)^(q-1)m is immediate from
det C>=zeta^d and the kernel maximum. Hence:

- uH has an integrable spatial flux using the first moment;
- T contracted with the displayed derivative coefficient is
  integrable using the third centered moment, bounded by the raw
  third moment after conditional Jensen;
- B and D have the required integrability using the full natural
  second-moment bounds, the fixed inverse zeta, and conditional
  Cauchy--Schwarz.

These are sufficient for spatial cutoff removal and the weak physical
time chain at the fixed parameters. The smoothed raw moments are
locally absolutely continuous in physical time under these flux
bounds; on a compact output region the positive kernel and ridge
make the finite-dimensional chain rule legitimate. No uniform
zeta bound for F_zeta follows from this argument, and none is claimed.

## 5. Exact heat calculation

All raw output moments solve the same heat equation. Quotient
differentiation therefore gives

    partial_a C=Delta C+2 grad log m dot grad C
                      +2 sum_l(partial_l u)(partial_l u)^T.

The constant ridge changes neither this formula nor its derivative
terms. For ell_l, B_l, b_l as defined in NME, direct differentiation
of log H followed by subtraction of |grad log H|^2 yields

    Q_l=tq ell_l^2-t^2 ell_l tr B_l
          +(t^2/4)(tr B_l)^2+(t/2)tr(B_l^2)+t|b_l|^2,
    t=q-1=2kappa.

Completing the scalar square in ell_l leaves
t^2(tr B_l)^2/(4q), exactly as written. Every remaining term is
nonnegative; simultaneous diagonalization of C and its derivatives
is unnecessary. The Gaussian normalization covariance 2a is
consistent with the absence of a factor 1/2.

The fixed-parameter score bounds and H domination justify the
global heat identity -partial_a E_zeta=int H Q. The constant
ridge's additional defect belongs to physical compression, not
to this heat identity.

## 6. Compression payment and the exact subcritical power

Matrix Cauchy--Schwarz gives

    |tr(C^(-1)G)|^2
       <=tr(C^(-1)) sum_l |C^(-1/2)partial_l u|^2.

As zeta^2 tr(C^(-1))<=d zeta and
Q>=2kappa sum_l|C^(-1/2)partial_l u|^2, one obtains

    |2kappa zeta H tr(C^(-1)G)|
       <=sqrt(2kappa d zeta) H sqrt(Q).

Young's inequality with coefficient eta gives exactly
eta H Q+(kappa d zeta/(2eta))H. Thus the numerical coefficient
in NME17 is correct.

For NME18, the relative score bound gives a uniform bound on the
whitened mean derivatives at fixed epsilon_0. The preceding
pointwise expression is then bounded by C sqrt(zeta)H.
Integrating H with NME12 gives zeta^(1/2-kappa d).

For NME19, use Cauchy--Schwarz over physical time, output and the
auxiliary heat band. The two integrals int H and int H Q are each
bounded by C zeta^(-kappa d); the second is the nonnegative heat
endpoint difference. Multiplying their square roots and sqrt(zeta)
again gives the identical exponent 1/2-kappa d.

Hence the compression defect alone vanishes for 1<q<1+1/d.
At q=1+1/d the stated proof yields only O(1); it does not produce
a vanishing endpoint term. The constants retain the fixed Student
width, and the note correctly refrains from interchanging that
width limit with the ridge limit.

## 7. Remaining obligations and verdict

No claim was found that the ridge estimate pays F_zeta, bounds the
inverse determinant production, controls the entropy's own ridge
limit, or yields spatial L^q occupation. The physical/heat direction
warning is essential and is retained: increasing auxiliary heat
width can pay a positive heat metric, but does not reach an
unsmoothed terminal face.

The natural drift extension, positive-ridge ledger, exact heat
square, and subcritical compression-defect estimate reconstruct
without a material gap. **NO_GAP_FOUND** at precisely that scope.
A current native chronology estimate or a signed correction for
the third-pressure flux remains the next mathematical obligation.

Storage: exact audit text frozen as a GitHub blob while the local
execution server is unavailable. No tree, commit, or ref was changed
by this reviewer; root owns publication.
