# Raw-position fine windows: exact reset fidelity, inherited classifier, and the coarse-face obligation

Date: 2026-11-17 UTC. Author: /root/fourier_contrast.
Identifier: **PFF26**, version 1, frozen for independent audit.
Status: exact scoped fine-window specialization and source/face
reconciliation. Immutable pressure and compatible coarse propagation
remain OPEN.

This note corrects an overly broad possible conclusion from the
zero-ridge discussion: inherited STB DOES provide a polynomial
raw-position noise WINDOW with a vanishing averaged/selected fine
risk, when its exact same-decoder hypotheses are retained.
It does not give a nonvanishing coarse face at that shrinking width,
nor a polynomial-in-defect fine-risk rate.

## 1. Actual reset fidelity and unblurred spatial ambiguity

Use one genuine ordinary natural cohort with original birth-measurable
bit I, common bounded future harmonic field U, and the same full row

    Q=q g(v+w)/g(v) relative to |w|^(-d-sigma)dw.

Keep the actual constant-rate eta reset a_*(Pi_eta-Id) as part of
this row. Write mu_t for the complete colored phase law and
B_t=Pi_eta mu_t for the literal product-receiver law: it retains
the actual (I,X) distribution and replaces V by independent eta.

Put d(t)=E_mu|U-I|^2 and W(t)=E_mu Gamma_Q U. The elementary
square inequality at an actual reset receiver gives

    E_B|U-I|^2
       <=2d(t)+(2/a_*)E_mu Gamma_reset U
       <=2d(t)+(2/a_*)W(t).                          (PFF1)

All receiver velocities are integrated. No fresh Gamma(U) energy is
assumed: the work is at the actual ordinary sender and the true
reset is an existing positive component of Q.

Let p_t(x)=P_mu(I=1|X=x), defined by Radon--Nikodym disintegration
even if the spatial law is singular. Since V is independent of I
given X under B_t,

    E_B|U-I|^2
      =int p_t(1-p_t)dmu_t^X
          +E_B|U-p_t(X)|^2.                         (PFF2)

Therefore the unblurred raw-position Brier risk B_X(t) obeys

    int_J B_X(t)dt
       <=2 int_J d(t)dt+(2/a_*)int_J W(t)dt.         (PFF3)

The same statement holds with the genuine retained original-birth
weights and bounded deterministic physical-time weights.

This receiver-fidelity mechanism is INHERITED. The complete HVR
source, blob 39f5d7e13dbbb32466bbae912a7c1c5a05834c14, already
proves literal product-receiver L1 fidelity by Campbell and the
harmonic reset identity in HVR6. PFF1 is a direct work/fidelity
reconstruction, not a newly claimed native regime.

## 2. What this says about a noisy position, without a decoder modulus

For Y_epsilon=X+epsilon Z, with independent Student noise, let
B_epsilon=E Var(I|Y_epsilon). The Markov chain I--X--Y gives exactly

    B_epsilon=B_X
                   +E Var(p_t(X)|Y_epsilon).         (PFF4)

For each fixed actual finite law, the second term tends to zero
as epsilon decreases to zero. To prove this without a density,
approximate p_t in L2(mu_t^X) by a bounded continuous compactly
supported function f. The candidate estimator f(Y_epsilon) then
has error at most twice that approximation error plus
2E|f(X)-f(X+epsilon Z)|^2. The latter tends to zero by uniform
continuity and bounded convergence. The conditional mean minimizes
the error.

This is a qualitative approximation statement, not a uniform rate
over the native sequence. PFF1--4 and uncolored moment/covariance
bounds alone do not specify such a rate. In particular MAL's
conditional velocity floor does not itself bound the spatial
modulus of p_t or of the harmonic receiver average int eta U.

One must nevertheless distinguish this limitation from the
additional structured decoder information already available in STB.

## 3. Exact inherited hypotheses for the raw-position fine window

Keep a prescribed finite family of NORMALIZED original cohorts.
The original birth S, current physical time t, and their actual
positive weights are retained. Write dOmega(S,t) for those weights
on a fixed pre-reward, elapsed-time-buffered domain. Its total mass
is uniformly finite. No reset time, future event or refitted prior
is revealed. For an individual cohort simply use dt.

Assume the SAME original decoder theta_alpha from STB/NLA satisfies

    0<=theta_alpha<=1,
    int E_mu|theta_alpha(t,X)-I| dOmega<=C alpha,     (PFF5)

and the sharp same-time modulus

    |theta_alpha(t,x)-theta_alpha(t,x')|
       <=(1+C alpha)|x-x'|^(alpha/(1+sigma)),
                         |x-x'|<=1.                 (PFF6)

These are STB1 and the same-time specialization of STB6. The full
STB note was read, not inferred from a search excerpt. At a classical
stage its fidelity may be C(alpha+e_j); e_j must be removed at FIXED
alpha and a fixed positive-floor parameter family, as STB specifies.
PFF5 is not manufactured from an unrelated harmonic-field error.

Let the SAME actual harmonic field obey

    Delta_alpha=int E_mu|U-I| dOmega
                       <=C alpha log(e/alpha)        (PFF7)

when that quantitative native input is invoked. A different available
rate must be retained literally. No spatial modulus of U is assumed.

Choose fixed 0<gamma<1, then a sufficiently small b_0>0. For
z>=z_0, alpha z<=c_f, the two same-time level sets

    A_(0,z)(t)={x:theta_alpha(t,x)<=b_0 alpha z},
    A_(1,z)(t)={x:theta_alpha(t,x)>=1-b_0 alpha z}

are separated by at least exp(-gamma z). Indeed PFF6 would bound
their value gap by (1+C alpha)exp[-gamma alpha z/(1+sigma)];
the linear expansion on the fixed small range alpha z<=c_f,
with z_0 large and b_0 small, contradicts their required gap.

Observe raw position only:

    Y_z=X+exp(-z)Z,

with a fixed Student profile of tail exponent b>d. Let J_z(t,y)
be the nearer-level-set classifier, with a fixed tie rule and the
usual consistent empty-set convention. If

    |theta_alpha(t,X)-I|<=b_0 alpha z,
    |exp(-z)Z|<exp(-gamma z)/4,

then J_z(t,Y_z)=I. This is precisely STB's classifier geometry
without its additional source-age or ballistic-copy displacement.

## 4. Retained-weight layer cake and an explicit polynomial window

Fix 0<beta<min(1,b-d). Markov's inequality for the independent
Student noise gives the displacement error
C exp[-(1-gamma)beta z]. Therefore the actual binary risk satisfies

    int B_z^I dOmega
      <=int E_mu 1_{|theta_alpha(t,X)-I|>b_0 alpha z}dOmega
                        +C exp[-(1-gamma)beta z].

Integrate z BEFORE discarding the original weights. Nonnegative
layer cake and PFF5 yield

    BOX:
    int_(z_0)^M int B_z^I dOmega dz <=C,
             z_0<=M<=c_f/alpha.                      (PFF8)

This is the raw-position specialization of STB7--15. It does not
require an observation of a latent source time or a comparison of
different laws.

For the same U, conditional least squares and bounded-field
comparison give

    R_U(z)<=Var(U|Y_z) integrated
                        <=B_z^I+2E_mu|U-I|.

Thus the same bound has the additional 2M Delta_alpha for the
live affine risk. Here R_U is the zero-ridge value on the unchanged
prior, as in NRC/ZAF.

Fix a positive constant b_win and set

    Z_alpha=b_win log(1/alpha).

For small alpha, the predetermined window [Z_alpha,2Z_alpha]
lies inside [z_0,c_f/alpha]. PFF8 gives

    BOX:
    (1/Z_alpha)int_(Z_alpha)^(2Z_alpha)
                          int R_U(z)dOmega dz
                  <=C/Z_alpha+2Delta_alpha ->0.      (PFF9)

Every width in this window is polynomial:

    alpha^(2b_win)<=epsilon_z<=alpha^b_win.           (PFF10)

There is consequently a deterministic width in the window with
no larger integrated fine risk. One may instead retain the
independently REVEALED log-uniform z and use the averaged value
in PFF9. That formulation avoids any stage-dependent selection:
the entire finite positive-floor family is declared at fixed alpha
before the classical/exit passage, exactly as in STB.

The conclusion is a logarithmic fine-risk rate on a polynomial
noise window. It is NOT an O(alpha^theta) fine-risk rate at a
specified individual width.

## 5. Simultaneous compatibility with the ZPT current-transfer error

Suppose the SAME dOmega domain also has the buffered MAL floor
and uniform actual p>4 moment required by ZPT. Put

    a_p=(1-4/p)/2,
    beta_sigma=min(1,2/(1+sigma)),
    L_sigma=1+beta_sigma/2.

ZPT gives uniformly on the polynomial window

    int |T_U(z)-T_I(z)| dOmega
       <=C alpha^(-2b_win L_sigma) Delta_alpha^a_p.  (PFF11)

Using PFF7, this tends to zero whenever

    0<b_win<a_p/(2L_sigma).                          (PFF12)

The extra sigma=1 logarithm only improves this estimate.
Therefore the same averaged family, or a width selected from it,
has BOTH a vanishing fine risk from PFF9 and a vanishing same-prior
pressure-transfer error. There is no conflict between these two
particular bounds.

The exact quantitative relation PFF7 matters. If only Delta_alpha
tends to zero without a rate, the right side of PFF11 is retained
as written and need not vanish. Count-weighted or recent laws need
their own verified premises; this argument does not replace them
by an ordinary cohort.

## 6. The coarse face is still a separate, concrete obstruction

At a genuine eta product birth, the immutable affine risk equals
the raw-position Brier risk, because its velocity correlation is
zero. This equality does not make that Brier risk uniformly positive
when epsilon decreases.

For example take two genuine compactly supported initial spatial
populations a fixed positive distance apart, with their original
colors, and independent common eta receivers. A nearest-support
classifier makes an error only when the Student displacement exceeds
a fixed distance. Hence

    R_I(birth,epsilon)=B_X,epsilon(birth)
                                  <=C epsilon^(b-d). (PFF13)

This is a genuine product-birth example, not a claim about an
evolved native reward. In the two-point spatial example at +/-1,
a fixed separator interval also gives a matching lower power,
so the collapse is not merely an upper-bound artifact.

Thus PFF9 cannot be paired automatically with a nonvanishing raw-X
coarse face at the same shrinking width. Its fine upper bound
C/log(1/alpha) also need not be small relative to a coarse quantity
of polynomial size in alpha.

Using a larger raw spatial noise at an earlier time would create
a changing-observation current. The exact heat/score derivative
and its sign must then be included; PFF does not pay it. Keeping
the original TBC/joint-copy coarse observation instead would require
a proved connection to this raw-position family, not a relabeling
of observables.

The remaining gate is therefore NOT the blanket absence of any
polynomial fine scale. It is a compatible coarse/observation
propagation together with the SAME immutable pressure current
and, for recent populations, the literal old-parent source.

## 7. Exact antecedents and scope

Complete sources read for this note:

- HVR:
  `research/2026-11-13-continuation/notes/harmonic_variance_reduction_and_product_reset_commutator.md`,
  `39f5d7e13dbbb32466bbae912a7c1c5a05834c14`.
  HVR6 already gives literal product-receiver fidelity; HVR9
  gives the same-prior bounded-field/binary variance comparison.
- STB v2:
  `research/2026-11-13-continuation/notes/spacetime_birth_classifier_and_constant_moving_recent_fine_budget.md`,
  `8a30f8d9d82ae97508e65ba65730ba696582dc91`.
  STB1,6--15 supply the exact same-decoder hypotheses, sharp
  coefficient, retained-weight classifier and native order.
  Its more general theorem concerns the TBC/moving-recent family;
  PFF uses only the explicit classifier argument at raw position.
- BPF:
  `research/2026-11-09-signed-current/notes/binary_polarization_matrix_potential_fine_face_gate.md`,
  `36bbd00ea2d52419a69c013eb4575ab9efbee323`.
  Section 3 already records the exponentially small scale required
  by the stronger direct error target D+C tau^(c alpha).
  That statement is compatible with PFF9's weaker logarithmic
  averaged/selected fine risk; it does not rule it out.
- NRC26 v1, `985fd15e9f4a02040eba2fe1c1e194ef4d24a899`,
  and ZPT26 v1, `d7b01cbb23d3d2be6f34e36cc6ac8a5c58ab4a4f`:
  the exact zero-ridge current/source and same-prior transfer.
- MAL26 v2, `339fb2fb8f461747a991a78c011f0af2b1660066`:
  only its verified buffered covariance input is used in Section 5.

The reset identity and level-set idea are inherited. The present
purpose is the exact raw-position specialization, simultaneous
polynomial-window comparison with ZPT, and identification of the
coarse-face obligation without falsely denying the existing fine
classifier. No complete native propagation or target theorem
has been established.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
