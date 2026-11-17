# Exact Student scale production and the projected affine pressure

Date: 2026-11-17 UTC. Author: /root/joint_current.
Identifier: **SSC27**, version 1.
Status: complete auxiliary derivation; separate written audit requested.
The native signed-pressure/coarse-face gate and the original target remain open.

This note retains the exact changing-observation term in ZAF/ARS. The
logarithmic scale clock is the Student **tail margin**, and a nonnegative
localized residual term is retained. The pressure term can be paired with
that localized production through its conditional affine projection;
the resulting pressure energy is no larger than the weighted residual
moment used in ARS. Neither term is declared paid by the physical damping.

## 1. Fixed actual law, observation, and notation

Use the same actual ordinary full natural law, immutable original bit I
or bounded actual harmonic field U, original birth records, and positive
elapsed-time buffer as ZAF26 v2. All true receiving marks and the
canonical natural drift remain. At a fixed positive observation width,
the actual covariance floor and moment assumptions of ZAF make the
affine predictor and all physical currents legal.

The spatial observation has dimension d. Fix a Student exponent

    b>d,       beta=b-d>0,
    k_epsilon(r)=c_(d,b) epsilon^beta
                          (epsilon^2+|r|^2)^(-b/2).

The profile and b are fixed during physical differentiation. Put
Y=X+epsilon Z, z=-log epsilon, and

    A=V-E[V|Y],      Sigma=E[A tensor A|Y],
    F_G(Y,V)=a_G(Y)+b_G(Y) dot V,
    e_G=G-F_G,       R_G=E e_G^2.

Here b_G is the regression slope and must not be confused with the
Student exponent b. All expectations below use the same current law
and this observation. The conditional normal equations are
E[e_G|Y]=E[e_G A|Y]=0. Suppress G in formulas when there is no ambiguity.

Define the actual noise-core factor and its residual masses by

    chi=epsilon^2/(epsilon^2+|Y-X|^2),
    L=E[e^2 chi],              L2=E[e^2 chi^2].             (SSC1)

These are not moments under an incoming source or a refitted prior.

## 2. Exact logarithmic observation-scale envelope

At a fixed actual physical law,

    partial_z log k_epsilon(Y-X) = -beta+b chi.

Consequently the optimized affine risk satisfies the exact identity

    BOX:
    partial_z R = -beta R+b L.                            (SSC2)

In particular

    partial_z(exp(beta z)R)=b exp(beta z)L >=0,            (SSC3)
    R(z_2)>=exp[-beta(z_2-z_1)]R(z_1),    z_2>=z_1.       (SSC4)

There is no derivative of a frozen predictor hidden here. For completeness,
the envelope can be justified directly even though the coefficient functions
depend on the output. On a compact z interval the observation densities
are uniformly equivalent, with

    k_(z+h)/k_z=1+h(-beta+b chi)+O(h^2)

uniformly in every latent and output coordinate. The derivative and
second derivative of the logarithmic density are bounded structurally.
The affine predictor spaces are therefore the same closed subspace in
equivalent L2 norms. If F_h and F_0 are the two optimizers, their normal
equations, tested with F_h-F_0, give

    ||F_h-F_0||_(L2(k_z)) <= C|h| ||e_0||_(L2(k_z)).

Indeed the old inner product of e_0 with any affine difference is zero;
the density perturbation is O(h), and its quadratic error is absorbed
for small h. Expanding the new minimum then gives its derivative as
the integral of e_0^2 times the density score. This proves SSC2.
Alternatively ZAF's fixed-scale covariance and moment bounds justify
the same differentiation of its finite conditional moment formula.

The calculation also applies to a fixed homogeneous finite law; no
normalization by a rare color is introduced. It is independent of the
physical generator and is not a propagation theorem by itself.

## 3. Noise-core score production

ARS's exact score projection can use the UNcentered spatial score here.
The centering constants vanish by both normal equations. In detail,

    partial_j F(y,v)=Pi_aff,y[e partial_j log k_epsilon(y-X)](v).

Hence the conditional projection contraction and summation in j give

    E|grad_y F(Y,V)|^2
       <=E[e^2 |grad_y log k_epsilon(Y-X)|^2]
       =(b^2/epsilon^2)E[e^2 chi(1-chi)]
       =(b^2/epsilon^2)(L-L2).                         (SSC5)

This retains the exact radial score square. Replacing chi(1-chi) by
one would lose the localized production in SSC2.

Only the fixed current posterior is used. In particular SSC5 does not
assume a derivative of the physical coefficient or of G in x.

## 4. The exact projected pressure energy

Write

    H_(j,i)(y)=E[e A_j A_i|Y=y],
    P= int m(y) tr[H(y) Sigma(y)^(-1) H(y)^T]dy.          (SSC6)

Each row H_(j,.) is the covariance of e A_j with A. Since
E[e A_j|Y]=0, the squared conditional affine-projection norm of
e A_j is exactly H_(j,.) Sigma^(-1) H_(j,.)^T. Bessel's inequality
therefore gives

    0<=P<=E[e^2 |A|^2]=M_e.                              (SSC7)

The inequality can be very strict. P retains only the part of eA
visible in the current linear velocity features; M_e also contains
the orthogonal part. An obstruction to paying M_e does not, without
another argument, establish an obstruction to paying P.

ZAF's exact ordinary pressure current is

    T=2 int m sum_(j,i) H_(j,i) partial_j b_(G,i).

Let G_b=int m sum_j (partial_j b_G)^T Sigma partial_j b_G.
The affine normal equations give G_b<=E|grad_y F|^2. Thus

    BOX:
    |T|<=2 sqrt(P G_b)
        <=(2b/epsilon)sqrt[P(L-L2)].                    (SSC8)

All quantities belong to the SAME law and current optimizer. SSC8
is a direct conditional-matrix Cauchy estimate, followed by SSC5;
it does not insert a separate fresh-velocity energy trace.

For finiteness through SSC7, the stronger actual fourth moment used
by ARS suffices. The exact current itself still needs only ZAF's
third-moment legality. If P is known finite by another actual-law
argument, the larger M_e need not be used.

## 5. Complete moving-noise ledger, with both negative terms

Now allow epsilon=epsilon(t), with z'(t)>=0, while the actual physical
law and fixed Student exponent remain unchanged. The ordinary chain
rule is exact:

    -dR/dt = T+C + beta z' R-b z' L.                     (SSC9)

Here C is the complete ZAF physical collision. For an original
immutable bit and the actual full feature work

    J=E[b_I(Y)^T Gamma_Q(V)b_I(Y)],

ZAF gives C<=2 C_L R-J/2. Therefore

    -dR_I/dt <=(2 C_L+beta z')R_I
                           +T_I-J/2-b z'L.             (SSC10)

For the actual live harmonic field, the corresponding right side
uses 4 C_L R_U+W_U-J_U/4 in place of 2 C_L R_I-J_I/2.
No live/immutable substitution is made in this formula.

At points where z'>0, apply scalar Young to SSC8:

    T-b z'L
       <= (b/(epsilon^2 z'))P-b z'L2.                  (SSC11)

Indeed 2(b/epsilon)sqrt[P(L-L2)] is at most
b z'(L-L2)+bP/(epsilon^2 z'). Combining gives the fully retained
immutable inequality

    BOX:
    -dR_I/dt <=(2 C_L+beta z')R_I
          +(b/(epsilon^2 z'))P_I-J_I/2-b z'L2_I.       (SSC12)

SSC10, not division by z', is used where z'=0. For arbitrary signs
of z', SSC9 remains the identity; the particular upper estimate
SSC11 is only for positive z'.

This is a joint pressure/observation reduction. It has NOT paid
P_I by R_I or by J_I, and the positive noise clock integrates to
beta log(epsilon_initial/epsilon_final). The retained negative
noise-core residual and physical feature work cannot simply be
discarded and then described as having controlled P_I.

For a genuine renewal law with legal current and incoming optimizers,
the additional reverse source remains EXACTLY

    h^(-1)[R_nu-R_B-E_B(F_nu-F_B)^2].                    (SSC13)

The observation-scale identity adds no sign to that literal source.
It also does not make an ordinary-cohort covariance floor into a
statement about an arbitrary recent population.

## 6. Sharpness of the bare observation clock at a genuine product edge

Take two equiprobable spatial atoms at x_0 and x_1, with x_0!=x_1,
and let I be their original color. Take any independent common
centered velocity receiver with positive covariance and finite second
moment. This is a genuine product-birth calibration. The conditional
affine velocity slope is zero, so R_epsilon is the raw-position Brier
risk. It has the EXACT formula

    R_epsilon/epsilon^beta
      =(c_(d,b)/2) int_R^d
       [(epsilon^2+|y-x_0|^2)^(b/2)
        +(epsilon^2+|y-x_1|^2)^(b/2)]^(-1)dy.            (SSC14)

The integrand is bounded near either atom because the other atom is
a fixed positive distance away. At infinity it is at most C<y>^(-b),
which is integrable since b>d. Dominated convergence proves

    R_epsilon ~ C_(x_0,x_1,d,b) epsilon^beta,
    0<C_(x_0,x_1,d,b)<infinity.                          (SSC15)

Consequently no observation-only comparison with a uniformly smaller
exponent beta'<beta can replace SSC4 for all such priors: its lower
bound would contradict SSC15. This calibrates only the observation
channel. It is neither an evolved-law signed-current counterexample
nor a counterexample to the original Hölder target.

In particular a positive coarse face at a fixed width, followed only
by SSC4, supplies a fine face of polynomial size epsilon^beta. It
does not produce nonvanishing raw-position ambiguity as epsilon goes
to zero. The PFF logarithmic fine upper bound cannot automatically
defeat this polynomial lower bound.

## 7. Why shrinking the tail margin alone does not close the classifier

There is a further exact parameter limitation, stated only for the
existing bounds. For b=d+beta with 0<beta<=beta_0 and R>=2, radial
integration and the normalization give

    c R^(-beta)<=P(|Z|>R)<=C R^(-beta),                 (SSC16)

with constants uniform in that beta range. One way to check the
normalization is to split its radial integral at one: the tail
integral is comparable to 1/beta, so c_(d,d+beta) is comparable
to beta. The same comparison after radius R gives SSC16.

PFF's separated-level classifier at z has a required displacement
threshold of order exp(-gamma z), with 0<gamma<1. For raw width
epsilon=exp(-z), its Student tail bound therefore has the scale

    exp[-beta(1-gamma)z].                               (SSC17)

Vanishing of this particular noise term requires beta z to tend
to infinity. Meanwhile the observation-only propagation cost from
SSC4 is exp(beta z). Multiplying the two supplied estimates leaves
exp(gamma beta z), which does not tend to zero. Likewise the
logarithmic-scale integral of the noise term is of order 1/beta;
it cannot be treated as a constant uniform in a vanishing tail margin.

This proves a limitation of combining THESE estimates. It does not
prove that every fine risk attains its classifier upper bound, nor
exclude a signed cancellation using SSC10--12 or another observation.
If b itself varies in physical time, its separate density-score
derivative must also be retained; the fixed-b calculation above does
not pay that additional term.

## 8. Exact remaining action and source versions

The new actionable question is whether the joint SAME-law quantity

    T_I-J_I/2-b z'L_I

has a useful upper bound that exploits the original immutable birth
chronology, or whether P_I in SSC12 can be paid while preserving the
noise-core negative term and a compatible coarse face. The larger
ARS weighted moment M_e is not a necessary intermediate quantity.
Bare observation-scale comparison is already sharp at product birth.

Supporting sources read in full, with exact Git blobs:

- ZAF26 v2: native_zero_ridge_affine_risk_and_actual_coarse_coercivity.md,
  d2c5c15fb8a85feff665ae64adb598835bb55ad9.
- ARS26 v2: native_affine_regression_scores_and_weighted_pressure_remainder.md,
  1d6a1b228045c2575974a15936762c43e79e1c7d.
- ZPT26 v1: native_same_prior_zero_ridge_pressure_current_transfer.md,
  d7b01cbb23d3d2be6f34e36cc6ac8a5c58ab4a4f.
- PFF26 v1: fourier_raw_position_fine_window_and_coarse_face_obligation.md,
  de00abb3341dcbd4479ec8f2f1173e73bf87e4e5.

All four are in research/2026-11-16-evening-continuation/notes/.
ARS supplies the general residual score projection, and its HPG
antecedent already supplies the generic heat/pressure Cauchy geometry.
The scoped addition here is the EXACT Student logarithmic-scale
production, its matching localized score square, the explicitly
projected pressure energy, and the combined retained ledger SSC12.
No novelty is claimed for a generic envelope or Cauchy inequality.

The fixed project window is 2026-11-17 08:04:46--18:04:46 UTC.
