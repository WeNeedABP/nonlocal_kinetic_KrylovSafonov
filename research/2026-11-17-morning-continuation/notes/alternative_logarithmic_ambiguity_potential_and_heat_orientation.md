# Logarithmic ambiguity potentials: fine values, exact heat, and orientation

Date: 2026-11-17 UTC. Author: `/root/alternative_route`.
Identifier: **LAP27**, version 1.
Status: exact auxiliary identities and a same-law selected-fine-face theorem;
independent audit requested. The unrestricted target remains open.

Root proposed testing a logarithmic density potential after SFF removed the
unscaled matrix fine-face obstruction. This note supplies that fine estimate
with only an original weak phase moment. It also identifies one exact score
payment by the entropy of the Brier ambiguity density. Its heat orientation,
moving density cap, coarse value, and moving coefficient label are all kept.
They prevent treating the payment as an already closed heat rectangle.

## 1. One Gaussian prior and a weak-moment logarithmic bound

Let a finite colored prior of total mass at most one carry the original bit
I and latent phase Z in R^n. Suppose, for some p0>0,

    int (1+|Z|^p0) dmu <= M0.                              (LAP1)

Convolve both original colors with the SAME centered Gaussian of positive
covariance C. Write P_i, P=P_0+P_1, u=P_1/P, U=u(1-u),

    b=P U,                 B=int b.                       (LAP2)

Zero-color cases have b=0 and are omitted. Suppose the covariances have a
fixed upper bound, but their smallest eigenvalues need not have a common
positive lower bound. For every measurable 0<=f<=C0 U,

    int P f |log P|
      <= C [ B(1+log^+ ||P||_infinity)
                         +B log(e/B) ].                  (LAP3)

The constant depends only on n,p0,M0,C0 and the covariance upper bound.
It does NOT require a latent second moment or any regularity of the prior.
The expression is zero when B=0.

Proof. The positive part of log P is bounded by its supremum. For its
negative part restrict to E={P<1}, and put h=(P f/C0) 1_E. Then
0<=h<=P, its mass m is at most B, and its p0 moment is bounded structurally.
On E, `h log(1/P)<=h log(1/h)` because h<=P<1. The usual entropy bound
with a finite p0 moment can be proved directly using the probability
density k(y)=c(1+|y|)^(-n-p0/2): nonnegativity of relative entropy gives

    int h log(1/h)
       <= m log(1/m) + int h log(1/k)
       <= C m log(e/m).                                  (LAP4)

For the last step use Jensen on log(1+|y|^p0), with
`int h |y|^p0<=C`; this contributes at most
`C m log(e+C/m)`. Truncation proves the entropy bound without assuming
entropy integrability beforehand. The function m log(e/m) is increasing
on [0,1], so m<=B<=1/4 proves LAP3.

The same bound applies to `int P f |log P_i|`: use
`log P_i=log P+log u_i` and

    int P U log(1/u_i)
       <= int P U log(1/U) <= B log(e/B).                  (LAP5)

It also applies when P or P_i inside the logarithm is replaced by any
positive coefficient numerator N or N_i whose latent label lies in one
fixed interval [lambda0,Lambda0], lambda0>0. Indeed its ratio to P or
P_i stays in that same interval. No new prior or independently sampled
coefficient is introduced by this observation.

## 2. The actual SFF fine face

Use the full continued original q_s population of SFF27, with its own
original tag and full-phase sharp classifier. The original stable path
has a uniform weak p0 moment, for any fixed p0 in (0,min(1,sigma)); this
is precisely enough for LAP1. The full kinetic Gaussian observation at
velocity width R=e^(-z) has

    ||P_z||_infinity <= C exp(Q z), Q=d(2+sigma).           (LAP6)

The declared compact physical-time and amplitude strips only change C.
For a bounded SAME-prior coefficient-color weight 0<=f_z<=C0 U_z,
LAP3 therefore gives

    int P_z f_z |log P_z|
       <= C [ z B_z+B_z log(e/B_z) ].                    (LAP7)

In particular this applies to U Delta^2 for bounded scalar coefficients,
to U||Delta||^2 for bounded matrix coefficients, and to bounded positive
coefficient-bit variance weights such as
`C_I^2/[A(2b0-A)]`, since `C_I=U Delta` and the denominator is bounded
away from zero for a fixed legal coefficient-bit construction.

Keep the whole SFF family and its order of limits. With

    L=log(1/alpha), Z_min=L^2, Z_max=alpha^(-1/2),
    ell_alpha=log(Z_max/Z_min),
    dPi_alpha=dz/(z ell_alpha),

SFF gives `E_Pi[z B_z]<=C/ell_alpha` and
`E_Pi[B_z log(e/B_z)]<=C log(Z_min)/Z_min`. Thus

    E_Pi int P_z f_z |log P_z| --> 0.                     (LAP8)

All statements include the original time/birth weights already present
in SFF. A terminal face at physical time T-r_z is handled by the SAME
change of variables to the enlarged physical strip used there. No tag
is changed, and no extra gray killing or posterior reweighting occurs.

LAP8 also controls the fine entropy of the ambiguity density:

    int b_z |log b_z|
       <= int b_z |log P_z|+int b_z log(1/U_z)
       <= C [ z B_z+B_z log(e/B_z) ].                    (LAP9)

If a fixed density cap M_z for a declared branch has
`|log M_z|<=C(1+z)`, the same bound holds for
`T_z=int b_z log(M_z/b_z)` in absolute value. The cap is held fixed
while differentiating a branch unless its derivative is written.

## 3. The exact logarithmic common-heat identity

Fix a physical derivative direction D=L^T grad and a positive Gaussian
floor. Unit auxiliary heat means C_tau= C_0+2tau LL^T. All linear
numerators solve `partial_tau n=D^2 n`. Let z_j be arbitrary posterior
means of fixed bounded latent labels, and let f be a twice differentiable
function of those posterior means. Put g=D log P. Then

    partial_tau z_j=D^2 z_j+2g D z_j,
    partial_tau int P f(z)=-int P Hess f[Dz,Dz],

    partial_tau int P f(z) log P
       =-int P { f g^2+2g Df
                         +(log P) Hess f[Dz,Dz] }.        (LAP10)

These are signed equalities, not estimates on separately differentiated
positive and negative powers. For the logarithmic identity, integrate
the P'' term and the `f_j z_j''` terms once each; the coefficient of
`g Df` is exactly two. There is no semiconvexity argument hidden in it.
For general f the last two terms have no prescribed sign. In particular
LAP3 does not by itself pay the interior expression in LAP10.

The formula is first asserted for compact latent priors and smooth f on
the attained posterior range. It extends whenever the displayed terms
are integrable by Gaussian cutoff approximation. The positive special
case below has a stronger integrated formulation that requires only
LAP1 and does not assume the nonnegative dissipation finite in advance.

## 4. Entropy of the Brier ambiguity is a genuine score payment

For b=P U, the linear heat equations give the pointwise identity

    partial_tau b=D^2 b+2P(Du)^2.                         (LAP11)

Choose one CONSTANT cap M with `M>=e sup_(tau,y) b_tau(y)` on the
declared auxiliary interval, and define

    T_B(tau)=int b_tau log(M/b_tau),
    G_b(tau)=int b_tau |D log b_tau|^2.                    (LAP12)

Then exactly, in its integrated nonnegative form,

    partial_tau T_B
       =G_b+2 int P(Du)^2 [log(M/b)-1] >= G_b.            (LAP13)

For example, a cap taken from the Gaussian supremum at the smallest
covariance in the branch is valid on every larger covariance. LAP13
follows by inserting LAP11 into the entropy first variation. To remove
cutoffs, first truncate the entropy derivative and the output region;
LAP3/LAP9 and the weak moment control the boundary terms. The Gaussian
posterior first derivative gives locally finite `int P(Du)^2` on a
positive covariance interval. Since both terms on the right of LAP13
are nonnegative, the integrated identity then supplies their joint
integrability from the finite endpoint values of T_B. No unproved
finite Fisher assumption is required before this limiting procedure.

This pays an actual ambiguity-density score, rather than replacing it
by a pointwise `kappa B log(1/B)` estimate. It does not have the sign
of a nonnegative decreasing heat potential.

For comparison, if the cap follows the Gaussian covariance,

    M(tau)=e ||p_(C_tau)||_infinity,
    kappa(tau)=L^T C_tau^(-1)L,

then `(log M)'=-kappa` and the exact formula is instead

    partial_tau T_B
       =G_b+2 int P(Du)^2 [log(M/b)-1] - kappa B.          (LAP14)

Thus allowing the cap to remain of coarse size restores an explicit
critical leverage clock. It is not permissible to combine the coarse
value of this moving cap with the cap-free derivative in LAP13.

## 5. The exact physical score in ambiguity coordinates

Now let the original observed scalar diffusion fluxes be N_i=P_i A_i,
with lambda<=A_i<=Lambda, and let the backward copy subtract theta P_i,
0<=theta<lambda. Write

    A=(1-u)A_0+u A_1, Delta=A_1-A_0,
    D_rev=u A_0+(1-u)A_1,
    g_b=D log b=g+(1-2u)Du/U.

For Shannon conditional entropy, the exact copy-minus-physical current
from BPF17 can be rewritten as

    J_Sh=-int P [D Delta+Delta g_b] Du
                       -int P(A-theta)(Du)^2/U.          (LAP15)

Indeed `D_rev=A+(1-2u)Delta`, so substituting the expression for g_b
cancels the reverse coefficient correction exactly. For the Brier risk,
BCV gives the equally exact form

    J_B=-2 int b [D Delta+Delta g_b] Du
                         -2 int P(A-theta)(Du)^2.        (LAP16)

Let lambda_g=lambda-theta and Delta_* = Lambda-lambda. Young's inequality
therefore gives, with a negative physical square retained,

    J_Sh <= -(lambda_g/2) int P(Du)^2/U
             +(1/lambda_g) int b |D Delta|^2
             +(Delta_*^2/lambda_g) G_b,                 (LAP17)

    J_B <= -lambda_g int P(Du)^2
             +(1/(2lambda_g)) int b |D Delta|^2
             +(Delta_*^2/(2lambda_g)) G_b.              (LAP18)

The factors in LAP18 use U<=1/4. Inserting LAP13 supplies a positive
`+C partial_tau T_B`. The coefficient-gradient term is still present;
the conditional-variance heat formula BPF19 has its own common-gradient
cross term and cannot be silently substituted as a positive upper bound.

## 6. Orientation, coarse values, and moving labels

The score payment has the following exact limitations.

1. **Heat orientation.** LAP13 bounds the score by `+partial_tau T_B`.
   Writing it as `-partial_tau Q` sets Q=-T_B<=0. Although the selected
   fine value of T_B vanishes by LAP9, a covariance difference produces
   `T_B(C_large)-T_B(C_small)`. Its logarithmic scale telescope retains
   the POSITIVE coarse boundary. It does not have HPR's nonnegative
   decreasing potential with a sole positive fine boundary.

2. **A fixed cap costs at the coarse face.** If a branch uses
   `log M_z` of order z so that its cap covers the entire fine-to-coarse
   rectangle, then at a fixed coarse covariance

       T_B^coarse = (log M_z) B_coarse-int b_coarse log b_coarse.

   The first term is of order z when a positive coarse Brier floor is
   present. It must not be erased by quoting the vanishing fine bound.
   The moving-cap alternative is precisely LAP14, with its clock.

3. **Moving coefficient labels.** For f=U Delta^2, changing a bounded
   latent coefficient label at fixed observation gives
   `partial_label f=2U Delta partial_label Delta`. If the original label
   and its declared scale derivative are bounded by M0 and M1, the
   absolute logarithmic label term is at most

       C M0 M1 [ z B_z+B_z log(e/B_z) ].                  (LAP19)

   SFF pays this at the selected fine face. Its interior integral over
   dz is NOT supplied by the native budget `int B_z dz<=C`:
   that budget alone does not bound `int z B_z dz`. For example a
   nonincreasing constant profile B_z=1/Z on [1,Z] satisfies both the
   integral budget and B_z<=1/z, while `int_1^Z z B_z dz` grows like Z/2.
   This is only a diagnostic of the estimates, not an actual-law example.

4. **Positive coefficient channels.** Every genuine positive channel
   N_i has its own ambiguity density `b_N=N_0N_1/(N_0+N_1)` and obeys
   `partial_tau b_N=D^2b_N+2N(D(N_1/N))^2`. Its capped entropy therefore
   has the SAME increasing orientation as LAP13. Differences of these
   channel entropies may be useful, but their sign, physical current,
   and all coarse terms need a separate proof. Positivity of the
   channel measures does not prove positivity of such a difference.

There is a parallel identity for the HSC geometric density
`h=sqrt(P_0P_1)`: `partial_tau h=D^2h+(h/4)(D log(P_1/P_0))^2`.
Its capped entropy pays `int h|D log h|^2` with the same orientation,
and a moving Gaussian cap contributes `-kappa H`. Its naive fine bound
contains `z sqrt(B_z)`, which SFF's `E[z B_z]->0` does not control.
Thus this observation does not remove HSC's critical clock.

## 7. Provenance and next precise obligation

- SFF27 v1, `alternative_unkilled_selected_gaussian_power_fine_face.md`,
  `320742338a112dfbad318460c9729acc6d46aacc`, for the full continued
  original-law phase classifier, log-uniform family, and terminal shifts.
- BGR27 v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  `bd492bf2be595774ac9e6634a668012f8a67462c`, for the same-prior Gaussian
  conventions and the distinction between a pure label derivative and
  a changing observation covariance.
- BPF, `binary_polarization_matrix_potential_fine_face_gate.md`,
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`, for the exact scalar
  Shannon current and conditional coefficient variance heat identity.
- BCV27 v1, `alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
  `26a80737e803e717c29fc3b48f445d21c3d0dee7`, for the full Brier current.
- HSC27 v1, `root_hellinger_geometric_score_and_coefficient_potential.md`,
  `74dc261aae2f3241feed7219812d251b64e96b85`, for the scalar geometric
  density score payment and its still critical leverage clock.

The executable remaining task is an exact signed combination of these
ambiguity and positive-channel entropy currents that preserves the
physical coercivity while paying its coarse boundary and changing label.
LAP13 alone does not provide that combination or a target theorem.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
