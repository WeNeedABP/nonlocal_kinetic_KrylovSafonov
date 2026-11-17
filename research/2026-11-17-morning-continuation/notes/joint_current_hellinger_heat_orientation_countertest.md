# A full-mark countertest to replacing physical Hellinger heat by full covariance heat

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **HOC27**, version 1.
Status: exact static orientation countertest; independent audit requested.
It is not a positive-age native law or a target counterexample.

HSC27's scalar full-score identity and MCO27's positive-channel
orientation are compatible. The following calculation identifies why
one cannot replace HSC's negative physical-direction derivatives by
negative full-covariance derivatives, even with an additional bounded
leverage-times-affinity term. All original physical marks can be kept
in this test; no Taylor truncation is needed.

## 1. Fixed kinetic Gaussian geometry and two actual latent states

Work in phase dimension n=2D with physical jump map L:R^D->R^n of
rank D. Fix a positive Gaussian covariance Gamma and another positive
matrix K. For the kinetic application one may take L=L_s and Gamma
equal to the actual GEC/GSP kinetic covariance at one fixed positive
lag; K is its positive amplitude direction.

Choose a nonzero vector e orthogonal to range(L), and put a=Gamma e.
For an arbitrary separation parameter M>0 use the SAME finite latent
prior

    mu_0=(1/2)delta_0,  mu_1=(1/2)delta_(M a).

Assign positive scalar coefficient labels a_0 and a_1 to the two
distinct latent states, with lambda<=a_i<=Lambda and a_0!=a_1.
They can be extended to a common smooth bounded coefficient function
of phase, independent of the original tag. Let the full original row
at those states be q(z,w)=a(z), even in every physical mark.

At the fixed Gaussian observation,

    P_0(y)=(1/2)p_Gamma(y),
    P_1(y)=(1/2)p_Gamma(y-Ma),
    log(P_1/P_0)=M e.y-(M^2/2)e^T Gamma e.         (HOC1)

Every derivative of this log-ratio in a physical direction Lw is
zero. In kinetic free coordinates Z=(X-sV,V), one may choose e in
the reconstructed position directions; L_s^T e=0 holds exactly.

## 2. The complete physical and copy current is zero

The original Hellinger first-variation coefficients are
(1/2)sqrt(P_1/P_0) for color zero and the reciprocal expression
for color one. By HOC1 they are invariant under every translation
by Lw. Therefore their pairing with the COMPLETE physical jump
source is zero, mark by mark after the usual paired integration.
This includes all original medium and large receiving marks.

Equivalently, after whitening, the Gaussian separates into the
discriminating coordinate e.y and the physical jump subspace. The
first variations depend only on the former, while each physical
source has zero integral in the latter. This also justifies the
pairing despite the unbounded pointwise Hellinger first variation.

The shrinking physical copy direction L L^T likewise has zero
Hellinger first variation. Hence the full copy-minus-physical
current at this prior is exactly

    J_H=0.                                         (HOC2)

This statement holds both for the local scalar fluxes considered
in HSC and for the full original increment-even jump row just
described. It is not an identification of an evolved law.

## 3. Full covariance heat has an arbitrarily large relative derivative

The observed affinity is explicitly

    H=(1/2)exp[-M^2 e^T Gamma e/8].                 (HOC3)

For auxiliary heat with generator K:D^2, i.e. covariance Gamma+2tK,
differentiating this exact Gaussian formula at t=0 gives

    partial_K H=(M^2/4)e^T K e H.                 (HOC4)

Let D_a=(a_0+a_1)/2 and G_a=sqrt(a_0 a_1). Since each color has one
fixed coefficient value,

    Q=(D_a-G_a)H,
    H_a=G_a H,
    Q+H_a=D_a H.                                  (HOC5)

Every physical-direction heat derivative in HOC5 is zero, whereas
the full K derivative of each positive multiple is given by HOC4.
In particular D_a-G_a>0.

Fix ANY finite constant C_* and ANY fixed finite Gaussian leverage
quantity depending only on Gamma,K,L and the coefficient interval,
for example tr(Gamma^-1 K) or ||L^T Gamma^-1 L||. Then, for sufficiently
large M,

    0=J_H > -(1/2)partial_K Q+C_* leverage H.       (HOC6)

The right side divided by H tends to minus infinity. The failure
also holds with Q replaced by Q+H_a or with additional negative
full-K H/H_a heat terms. Thus no such lower-order remainder repairs
that direct orientation substitution. It already fails for one
fixed genuine kinetic Gaussian covariance and a common even row.

The constants a_i and the covariance geometry are fixed as M grows.
This is a static unrestricted-prior test; its latent positions and
velocities need not satisfy a uniform compact-core hypothesis as M
increases. Any proposed theorem adding such a hypothesis must retain
its constants and is a different statement. No claim is made that
this family satisfies the full original-color positive-age chronology.

## 4. Exact relation to the positive-channel orientation

MCO does not make the false substitution in HOC6. It writes a
directional coefficient potential as a DIFFERENCE between the
ordinary risk and a positive coefficient-channel risk G_j. The
channel Fisher matrix is positive, so its legal comparison is

    partial_(d_j d_j^T)G_j
       =eta partial_K G_j-partial_(eta K-d_jd_j^T)G_j,
    eta K-d_jd_j^T>=0.                              (HOC7)

In the present example the left side vanishes. The two right-side
terms cancel exactly; discarding the nonnegative second derivative
would create a positive upper bound, not a negative derivative
capable of paying the HSC current. Its integrated full-K term is a
coarse coefficient-channel boundary of the same order as the risk.

Therefore HSC's scalar score payment and SFF's improved fine matrix
face do not by themselves close the orientation step. A complete
rectangle must retain the extra-direction heat terms or prove a new
joint estimate for them and their coarse boundaries. A Loewner
comparison of a sign-indefinite potential, or a reversed comparison
of negative positive-channel heat, is insufficient.

## Sources and next action

- HSC27 v1, `root_hellinger_geometric_score_and_coefficient_potential.md`,
  blob `74dc261aae2f3241feed7219812d251b64e96b85`.
- MCO27 v1, `joint_current_matrix_coefficient_bits_and_positive_heat_orientation.md`,
  blob `784b21eaa8c3a0a1192b186dc2c28b0ed0d7609a`.
- SFF27 v1, `alternative_unkilled_selected_gaussian_power_fine_face.md`,
  blob `320742338a112dfbad318460c9729acc6d46aacc`.

The next executable action is a full covariance-parameter divergence
identity or another jointly signed observable whose additional heat
directions are explicitly controlled. HOC does not rule out such an
argument, and the unrestricted research target remains open.
