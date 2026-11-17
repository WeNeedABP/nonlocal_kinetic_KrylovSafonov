# Matrix coefficient bits and a positive-channel heat orientation

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **MCO27**, version 1.
Status: exact auxiliary candidate; independent audit requested.
No full score payment or native rectangle closure is claimed.

This extends BCC's scalar NO-SCORE identity to a fixed elliptic matrix
label. It also gives a legitimate way to compare directional heat with
a full covariance heat derivative. The comparison acts on positive
coefficient-channel risks, not on the nonmonotone coefficient potential.
Its positive coarse boundary and negative orientation remainders remain
explicit.

## 1. A finite positive directional decomposition

Fix D and 0<lambda<=Lambda. There are finitely many unit vectors
e_1,...,e_N and globally Lipschitz scalar functions a_j on

    E={A=A^T: lambda Id<=A<=Lambda Id}

such that

    sum_j e_j e_j^T=(N/D)Id,
    A=sum_j a_j(A)e_j e_j^T,
    lambda_*<=a_j(A)<=Lambda_*,
    lambda_*=lambda D/(2N), Lambda_*=D Lambda+lambda_*.
                                                        (MCO1)

All constants, including the finite Lipschitz constants, depend only
on D,lambda,Lambda. The number N is fixed before any native limit.
For D=1 take e_1=1 and a_1(A)=A, enlarging the harmless displayed
bounds if necessary.

Here is a finite-dimensional construction for D>=2. Put
delta=lambda/(2D Lambda) and take a sufficiently fine epsilon-net
of the unit sphere. Close it under all coordinate permutations and
sign changes, retaining a finite multiset if desired. This symmetry
gives the first identity in MCO1. Let P be the convex hull of its
rank-one matrices. Every trace-one positive matrix B with
B>=delta Id belongs to P, for epsilon sufficiently small.

To prove this last assertion, work in the trace-one affine hyperplane.
For a symmetric trace-zero separating matrix H,

    sup_(unit e) e^T H e=lambda_max(H),
    max_(net e_j) e_j^T H e_j
                   >=lambda_max(H)-2epsilon ||H||_op,
    tr(HB)<= (1-D delta)lambda_max(H).

Since ||H||_op<=(D-1)lambda_max(H) for nonzero trace-zero H,
epsilon<=D delta/[4(D-1)] makes the finite support function at
least the last displayed upper bound. Separation proves inclusion.

Triangulate this finite polytope using its vertices. Give each vertex
one fixed coefficient representation in the listed rank-one matrices,
then interpolate these coefficient vectors barycentrically on every
simplex. Shared faces have the same vertex data, so the resulting
functions w_j(B) are continuous piecewise affine, nonnegative,
sum to one, and satisfy B=sum_j w_j(B)e_j e_j^T. They are globally
Lipschitz on P because there are finitely many simplices.

For A in E put

    A_0=A-(lambda/2)Id,
    a_j(A)=lambda_*+tr(A_0) w_j(A_0/tr(A_0)).

The normalized matrix has eigenvalues at least delta, and its trace
is bounded above by D Lambda and below by D lambda/2. This proves
all of MCO1, including the Lipschitz assertion. The construction is
an actual bounded function of the latent matrix; it is not a
decomposition chosen separately after conditioning on the bit.

## 2. The exact matrix current splits into scalar currents

Let an arbitrary finite latent prior carry the original bit I and a
matrix A_lat in E. Observe it through one fixed positive Gaussian
kernel in an ambient phase space R^n. The latent matrix may contain
the actual row history. Put

    P_i=mu_i*p_Gamma, P=P_0+P_1,
    u=P_1/P, U=u(1-u),
    A=E[A_lat|Y], C=Cov(I,A_lat|Y).

Let L:R^D->R^n be the fixed physical increment map and let
D_i=(L e_i^standard).grad. The matrix physical diffusion flux is
P_i E[A_lat|Y,I=i]. A backward copy subtracts theta Id_D,
where 0<=theta<lambda/8. Define

    alpha_j=E[a_j(A_lat)|Y],
    C_j=Cov(I,a_j(A_lat)|Y),
    d_j=L e_j,   partial_j=d_j.grad,
    theta_j=theta D/N.

By the LATENT decomposition MCO1,

    A=sum_j alpha_j e_j e_j^T,
    C=sum_j C_j e_j e_j^T,
    theta Id=sum_j theta_j e_j e_j^T.             (MCO2)

Thus the complete Brier copy-minus-physical current is exactly

    J_B=sum_j {
       -2 int P(partial_j C_j+C_j partial_j log P)partial_j u
       -2 int P(alpha_j-theta_j)(partial_j u)^2 }.
                                                        (MCO3)

In particular the NO-SCORE part is the same sum with only
C_j partial_j log P omitted. This omits no coefficient-gradient
terms; the entire remaining score is displayed in MCO9 below.

## 3. Actual coefficient channels and their heat derivatives

Choose b>=3 Lambda_*. Conditional on the complete latent variables,
define a separate auxiliary bit J_j with probability
a_j(A_lat)/(2b) of being one. Its two positive observation channels
are

    P_(j,+)=P alpha_j/(2b),
    P_(j,-)=P(2b-alpha_j)/(2b).

Their original-color posterior probabilities are u_(j,+) and
u_(j,-), exactly as in BCV4. Define

    Psi_j=int P C_j^2/[alpha_j(2b-alpha_j)],
    G_j=B-Psi_j,
    B=int P U.                                      (MCO4)

G_j is the sum of the two channel Brier risks. Therefore

    (5/6)B<=G_j<=B,  0<=Psi_j<=B/6.                (MCO5)

For the lower bound, the negative channel's latent likelihood is
at least 1-Lambda_*/(2b)>=5/6. Monotonicity and homogeneity of
the variational Brier risk give the conclusion. There is no
assumption that the original bit and the coefficient are independent.

For any fixed positive semidefinite matrix K in phase space, write
partial_K for auxiliary heat with generator K:D^2, equivalently
Gaussian covariance Gamma+2sK differentiated at s=0. Its exact
channel-risk derivative is

    partial_K G_j
       =2 sum_(sign=+,-) int P_(j,sign)
             (grad u_(j,sign))^T K grad u_(j,sign)>=0.
                                                        (MCO6)

The same formula with P,u gives partial_K B. The matrix of
integrated channel gradients is positive semidefinite. In contrast,
partial_K Psi_j=partial_K B-partial_K G_j has no fixed sign.

The averaged risk G_bar=N^-1 sum_j G_j is also literal: reveal a
uniform independent index j and then its bit J_j. It remains between
(5/6)B and B. The index and auxiliary coin are observation features;
they do not replace I or alter the actual physical marks.

## 4. Scalar BCC summed, with a legal full-covariance comparison

Apply the exact BCC5 square to each scalar label a_j in its own
direction partial_j. Since alpha_j>=lambda_* and theta_j<lambda_*/4,
put c_*=lambda_*/2-2theta_j>0. At the SAME observation and prior,

    J_B^0 <=-b sum_j partial_(d_j d_j^T) Psi_j
                  -c_* sum_j int P(partial_j u)^2
             =b sum_j partial_(d_j d_j^T) G_j
                  -(2b+c_*)sum_j int P(partial_j u)^2.     (MCO7)

The last equality uses partial_(d_j d_j^T)B=2int P(partial_j u)^2.
Every coefficient-gradient term is included in the scalar squares.
The tight-frame identity gives
sum_j(partial_j u)^2=(N/D)|L^T grad u|^2.

Now let K be positive definite and set

    eta=max_j d_j^T K^-1 d_j,
    E_j=eta K-d_j d_j^T>=0.

By linearity in the heat direction and MCO6, the exact orientation
identity gives the stronger retained inequality

    J_B^0 <= b eta N partial_K G_bar
             -b sum_j partial_(E_j)G_j
             -(2b+c_*)sum_j int P(partial_j u)^2.          (MCO8)

The second term is nonpositive and is not silently dropped in the
identity. Discarding it gives a valid weaker upper bound. This is a
legitimate covariance comparison because it acts on G_j's positive
channel Fisher matrix. It is not a Loewner comparison for Psi_j.

The COMPLETE supported statement is

    J_B <= right side of MCO8
          -2 sum_j int P C_j(partial_j log P)(partial_j u).
                                                        (MCO9)

The final score term is exactly the matrix term
-2int P (C L^T grad log P).(L^T grad u). No favorable sign or
low-order bound for it has been asserted.

## 5. Boundary and variable-label accounting

MCO8 has a positive full-covariance derivative of G_bar. Its
integrated auxiliary boundary is a difference of actual channel
risks, each comparable to B; it is not automatically small at a
coarse face. The negative E_j-direction terms may matter to the
balance and cannot be renamed zero. In particular MCO8 alone is
not a closing replacement for BCC's original directional potential.

For GGF's fine face, G_j<=B and Psi_j<=B/6 are enough to retain
vanishing endpoints. For a positive coarse face G_j>=(5/6)B
retains positivity, with the exact prefactor b eta N in MCO8.
Whether that coarse contribution can be combined favorably with
the other rectangle faces remains unresolved.

If the normalized latent matrix A_R varies absolutely continuously
in log R at a FIXED physical prior, the Lipschitz construction in
Section 1 makes each a_j(A_R) absolutely continuous with derivative
bounded by its structural Lipschitz constant times |partial_logR A_R|.
Thus the pure LABEL derivative can be priced by the already audited
BGR radial-label mechanism, with the rational denominator retained.
Explicitly, if |dot a_j|<=L_j, then |dot alpha_j|<=L_j and
|dot C_j|<=2L_j U, while |C_j|<=(Lambda_*-lambda_*)U.
Differentiating C_j^2/[alpha_j(2b-alpha_j)] and using its positive
denominator floor gives |dot Psi_j|<=C_(lambda_*,Lambda_*,b)L_j B.
Any explicit prefactor used to normalize
A_R, a moving cutoff, physical-prior derivative, or focal-map change
is an additional derivative and must be retained separately. This
statement does not smooth the actual coefficient in physical phase.

## Sources and next action

- BCV27 v1, `alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
  blob `26a80737e803e717c29fc3b48f445d21c3d0dee7`.
- BCC27 v1, `root_binary_coefficient_centering_and_exit_payments.md`,
  blob `776bae19ef3c32d2e252f26ceb8b73463fc990df`, whose exact scalar
  square BCC5 is used explicitly above.
- BGR27 v2, `alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  blob `bd492bf2be595774ac9e6634a668012f8a67462c`.

The next concrete action is the COMPLETE score-and-boundary ledger
for MCO9. A failure of a proposed score payment or a bad coarse
boundary is compatible with every identity proved here. Neither
this matrix extension nor its valid heat orientation resolves the
unrestricted target.
