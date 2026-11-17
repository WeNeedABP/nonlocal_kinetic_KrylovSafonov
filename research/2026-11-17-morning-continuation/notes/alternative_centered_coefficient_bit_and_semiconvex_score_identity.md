# A coefficient-bit potential and exact Gaussian score identities

Date: 2026-11-17 UTC. Author: `/root/alternative_route`, with the
positive-mixture refinement proposed independently by `/root`.
Identifier: **BCV27**, version 1.
Status: exact auxiliary identities; independent audit requested.
No all-direction current estimate or unrestricted theorem is claimed.

## 1. One fixed physical prior and a positive scalar coefficient

Let an arbitrary finite actual prior, of mass at most one, carry the
original bit I, latent phase Z, and a scalar label a_lat in
[lambda,Lambda]. Add one independent Gaussian observation Y=Z+xi_Gamma.
The coefficient may contain the actual latent history. All identities
below hold at one FIXED physical prior; differentiating an auxiliary
observation is not differentiating the physical coefficient in time.

Write

    P_i=mu_i*p_Gamma,       P=P_0+P_1,
    u=P_1/P,       U=u(1-u),
    A=E[a_lat|Y],       C=Cov(I,a_lat|Y).                   (BCV1)

In particular C=U(A_1-A_0), with A_i=E[a_lat|Y,I=i]. Use a fixed
physical derivative direction D; primes denote D below. Auxiliary
unit heat means partial_tau= D^2 on every fixed latent numerator.
The posterior fields u,A and C then obey

    partial_tau u=u''+2g u',
    partial_tau A=A''+2g A',
    partial_tau C=C''+2g C'+2u'A',
    g=D log P.                                            (BCV2)

The last source is indispensable: C is a conditional covariance,
not a linear posterior label.

## 2. A literal randomized coefficient bit

Fix b>Lambda/2. On this fixed latent prior introduce a Bernoulli J
using an independent coin, with

    P(J=1|all latent information)=a_lat/(2b).                (BCV3)

This is only an auxiliary observation feature. It is not a new physical
jump, a new original tag, or a coefficient sampled independently of
the actual state. Its two observed channel densities are positive
Gaussian mixtures:

    P_+=PA/(2b),       P_-=P(2b-A)/(2b),
    u_+=u+C/A,         u_-=u-C/(2b-A).                     (BCV4)

Set a=A-b and D_0=b^2-a^2=A(2b-A). Then conditional regression on a
binary feature is exact Bayes prediction, so

    Psi_b=int P C^2/D_0,
    B-Psi_b=int[P_+u_+(1-u_+)+P_-u_-(1-u_-)],
    B=int P U.                                            (BCV5)

Both sides are homogeneous finite-measure quantities. In particular
0<=Psi_b<=B. A useful uniform refinement follows from

    C^2<=U Var(a_lat|Y)<=U(A-lambda)(Lambda-A).

For b>=Lambda one obtains Psi_b<=(Lambda/b)B, and therefore

    (1-Lambda/b)B<=B-Psi_b<=B.                             (BCV6)

The estimate is intentionally coarse. In particular, for b>=3Lambda,
the coefficient bit retains at least two thirds of the Brier risk.
It does not erase the original coarse face by revealing an arbitrary
coefficient value.

## 3. Exact heat squares

Define z=C A'/D_0. The chain rule for P C^2/D_0, using BCV2, gives

    -partial_tau Psi_b
       =int P { (2/D_0)[C'+2a z]^2
                       +2[z-u']^2-2(u')^2 }.             (BCV7)

For verification, for F(C,A)=C^2/[b^2-(A-b)^2] its gradient quadratic
is

    F_CC(C')^2+2F_CA C'A'+F_AA(A')^2
       =(2/D_0)[C'+2a C A'/D_0]^2
                           +2 C^2(A')^2/D_0^2.

The covariance source in BCV2 contributes -4C u'A'/D_0. Completing
that square gives BCV7. No density-score term is dropped.

Equivalently, applying the ordinary Brier heat identity separately
to the two positive channels in BCV4 gives

    -partial_tau Psi_b
       =2int[P_+(u_+')^2+P_-(u_-')^2-P(u')^2].            (BCV8)

Equations BCV7 and BCV8 are the same identity in two coordinates.
The potential is nonnegative, but its negative heat derivative need
not be nonnegative. It is incorrect to infer Loewner monotonicity of
Psi_b from positivity of the two individual channel mixtures.

The far-above-Lambda centering and physical no-score square completion
using b(-partial_tau Psi_b) are being recorded in a separate root-owned
note. BCV7 is the fixed-prior heat identity used in that calculation.

## 4. The exact physical Brier covariance current

For a scalar observed physical diffusion flux P_i A_i and a backward
copy subtracting theta P_i, the complete copy-minus-physical Brier
current is

    J_B=-2int P(C'+C g)u'
                       -2int P(A-theta)(u')^2.            (BCV9)

To reconstruct it from the BGR/BPF notation put Delta=A_1-A_0 and
D_mix=uA_0+(1-u)A_1. Since C=U Delta and U'=(1-2u)u',

    U(Delta'+Delta g)=C'+Cg-Delta(1-2u)u',
    D_mix-Delta(1-2u)=A.

Substituting in BGR16 gives BCV9 exactly. The total coefficient A,
not the reverse-weighted D_mix, occurs after this cancellation.

The fixed directional Gaussian semiconvexity is

    D^2 log P>=-kappa,
    kappa=L^T Gamma^(-1)L                              (BCV10)

when D=L^T grad. One integration by parts gives the EXACT identity

    int P(C'+Cg)^2
        =int P(C')^2-int P C^2 g'
        <=int P(C')^2+kappa int P C^2.                    (BCV11)

Thus the score can be removed in this particular quadratic without
the absolute B log(e/B) bound. The price is a coefficient-covariance
gradient, whose heat derivative includes the common A' correlation
in BCV2/7. For example the simpler potential Psi_0=int P C^2 obeys

    -partial_tau Psi_0=2int P(C')^2-4int P C u'A'.         (BCV12)

Treating the last term as zero would not be a valid score payment.

All these integrations are legitimate at positive Gaussian covariance
without latent second moments: derivatives of bounded posterior labels
are bounded in the necessary integrated norms by Gaussian noise moments.
One may first use finite spatial cutoffs and then remove them by those
same integrated Gaussian bounds.

## 5. Vector divergence identity

For commuting constant physical directions D_1,...,D_d and a matrix
conditional covariance C=(C_ij), put g_j=D_j log P. For each row i,
the weighted divergence is sum_j(D_j C_ij+C_ij g_j). Summation and
two integrations by parts give

    int P |div_D C+C g|^2
      =sum_(i,j,k) int P (D_k C_ij)(D_j C_ik)
        -sum_(i,j,k) int P C_ij C_ik D_jD_k log P.          (BCV13)

If the restricted Gaussian leverage matrix is at most kappa Id,
semiconvexity and the elementary permutation Cauchy bound imply

    int P |div_D C+C g|^2
                   <=int P |D C|^2+kappa int P |C|^2.      (BCV14)

This identity does not require a matrix logarithm of P. It is an
ordinary scalar Gaussian-mixture semiconvexity estimate with every
matrix index retained. A scalar coefficient bit does not by itself
provide a matrix-valued replacement for all of BCV7; that separate
extension is not claimed here.

## 6. Positive-mixture refinement and its exact residual score

The numerator n=PA is itself the Gaussian mixture of a_lat dmu, hence
it too satisfies D^2 log n>=-kappa. Define

    r=u+C/A=E[I a_lat|Y]/A,
    d=C/A=r-u,
    Psi_A=int P C^2/A=int n d^2.                         (BCV15)

The exact unit-heat derivative is

    -partial_tau Psi_A=2int n(d')^2-4int P d u'A'.         (BCV16)

The physical current has the equivalent form

    J_B=-2int n(d'+d Dlog n)u'
                              -2int P(A-theta)(u')^2.     (BCV17)

Expanding BCV16 and using Dlog n=g+A'/A gives the exact completion

    J_B=(-partial_tau Psi_A)/2
        -int n(r')^2-int P(A-2theta)(u')^2
        -2int P C g u'.                                  (BCV18)

Thus the common coefficient-gradient term cancels in the no-score
part at ALL contrast when theta<lambda/2. The remaining term in BCV18
is the TOTAL-density score, with its sign. The positive-mixture Hardy
identity also holds:

    int n(d'+d Dlog n)^2
                         <=int n(d')^2+kappa Psi_A.        (BCV19)

Using BCV19 and then forgetting BCV16's cross term is invalid.
The two positive channel mixtures in BCV4 contain additional structure,
and can be used in a future joint score completion. None is proved here.

## 7. Orientation and exact remaining obligation

BCV7--19 refer to auxiliary heat in a declared PHYSICAL derivative
direction, or to the explicitly displayed vector directions. The
kinetic covariance used in HZS/GSP is full rank in phase. Its heat
derivative contains additional spatial directions. Because Psi_b is
not a convex monotone potential, the usual positive-matrix leverage
comparison does not permit replacing its directional derivative by
the full covariance derivative. Those additional signed terms must
be estimated separately.

Fine values of these bounded-coefficient potentials are paid by GGF's
same original-bit Gaussian face. That endpoint fact does not remove
BCV18's score term, the additional covariance directions, or the exact
killed/source chronology. A completed current estimate must address
these three interfaces rather than identifying them with the verified
no-score algebra.

## Sources

- BGR27 v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  blob `bd492bf2be595774ac9e6634a668012f8a67462c`.
- GGF27 v2, `alternative_expanded_gray_gaussian_fine_faces_and_exit_current.md`,
  blob `1586efce4a48fbcfa1844ca5ee67918e88cb2065`.
- BPF, `../../2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  blob `36bbd00ea2d52419a69c013eb4575ab9efbee323`.

The coefficient-bit construction and nonlinear square were derived here
and independently by `/root`. The positive PA mixture and BCV16--18
were proposed by `/root` and reconstructed here. These exact identities
are recorded to make the next score/orientation calculation reviewable.
