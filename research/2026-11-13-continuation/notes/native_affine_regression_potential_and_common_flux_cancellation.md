# A native affine regression potential cancels the leading common flux

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **AFRP**, version 1.
Status: proved finite-projection identities, value faces, and physical
current bound; independent audit requested. The remaining quadratic
transport term is OPEN.

The product Brier risk in HSF leaves a common-velocity covariance
against the gradient of the scalar posterior. An affine predictor of
the immutable bit, using the additional latent velocity difference,
removes that leading term exactly by regression orthogonality.
The physical current is then controlled by NDP's full natural
moment production. The surviving transport term is a third-moment
pairing, explicitly identified below. This is an auxiliary interface,
not a resolution of the original target.

## 1. Same actual parent law; a fixed spatial observation error

Use NLA's actual full natural ordinary population mu_c, immutable
bit I, and original observed birth S. Its initial product receiver
is eta(v)=c< v >^(-2(n+sigma)). All true physical jumps are retained.
Use NML's exact fixed dimension lift if needed so that
n+2sigma>4. Thus all moments needed below are uniform on the fixed
physical strip. The lift dimension is not changed with alpha.

Fix one horizon L and put c=L-tau. Independently of the entire
actual parent trajectory draw Y~eta and Z~N(0,Id), and set
\[
 O=X_c+\tau Y+\epsilon Z,\qquad D=V_c-Y,\qquad \epsilon>0.
 \tag{AFRP1}
\]
The same epsilon and the same laws of Y,Z are used along the
whole tau characteristic. In particular epsilon Z is a FIXED
spatial observation error, not a noise with a tau-dependent
generator. It contributes no copy-generator term to the
differentiation below.

The relation between the deterministic observation drift and
the latent velocity difference is exact: reverse physical age
and explicit differentiation of tau Y together give -D.
This statement is used at the level of the forward generator
and its negative derivative in tau; no reversed physical
Markov law is constructed.

## 2. Finite predictor spaces make the complete identity legal

Choose a finite space H_J of bounded real trigonometric functions
of o, containing constants and closed under every spatial
derivative. Include a finite partition of the observed birth
coordinate S and allow separate coefficients on each partition
element. Zero-mass elements are omitted. The predictor space is
\[
 {\cal A}_J=\{g(s,o,d)=u(s,o)+a(s,o)\cdot d:
                         u,a_1,\ldots,a_n\in H_J\}.
 \tag{AFRP2}
\]
Let g_J=u_J+a_J.dot.D be the least-squares projection of I onto
this finite space under the SAME law in AFRP1, and let
\[
 R_J=I-g_J(S,O,D),\qquad {\cal E}_J=E R_J^2 .
 \tag{AFRP3}
\]
The finite birth measure is never divided by a fiber mass in
this definition.

At every positive epsilon, the joint (O,D) distribution in a
positive birth-partition element has a strictly positive density:
conditional on any actual (X,V), its density is
\[
 \eta(V-d)\,\varphi_\epsilon(o-X-\tau(V-d)).
\]
Consequently the Gram matrix of a linearly independent finite
basis of AFRP2 is positive definite. On a compact positive-tau
interval its inverse is bounded for each individual finite
problem. No uniform bound on that inverse is required for the
identity or physical inequality below.

The natural moment equations and the bounded trigonometric
derivatives make every Gram entry locally absolutely continuous
in tau. Differentiating the normal equations is therefore
legitimate almost everywhere. Orthogonality gives
\[
 E[R_J\phi(S,O)]=0,\qquad
 E[R_JD_i\phi(S,O)]=0,\qquad \phi\in H_J.
 \tag{AFRP4}
\]
It also removes the derivatives of the optimizing coefficients
in the envelope derivative of E_J.

## 3. Exact full-law current

Write a_Q(t,X,V) for the FULL natural velocity drift and
M_2(t,X,V) for its full jump covariance from NDP. Distinguish
this actual drift from the regression coefficient a_J.

At fixed coefficients of g_J, the combined transport operator
on R_J^2 is -D.dot.grad_o. The negative physical velocity
generator acts on d through d->d+w while holding o fixed.
Since g_J is affine in d,
\[
 L_Q g_J=a_J(S,O)\cdot a_Q,\qquad
 \Gamma_Q g_J=a_J(S,O)^TM_2a_J(S,O).
\]
Thus the exact envelope identity is
\[
 \begin{split}
 {d{\cal E}_J\over d\tau}
 ={}&2E[R_JD_i\,\partial_i u_J(S,O)]\\
    &+2E[R_JD_iD_j\,\partial_i(a_J)_j(S,O)]\\
    &+2E[R_Ja_J(S,O)\cdot a_Q]
       -E[a_J(S,O)^TM_2a_J(S,O)].
 \end{split}
 \tag{AFRP5}
\]
There is no omitted spatial-noise generator, source-age term,
or full-tail remainder. The field being fitted is the immutable
I, so it has no generator or jump cross term.

Because H_J is derivative closed, the first line is EXACTLY
zero by AFRP4. Define the remaining transport term
\[
 {\cal T}_J
 =2E[R_JD_iD_j\,\partial_i(a_J)_j(S,O)].
 \tag{AFRP6}
\]
Then
\[
 \boxed{\quad
 {\cal E}_J'
 ={\cal T}_J+
       2E[R_Ja_J\cdot a_Q]-E[a_J^TM_2a_J].
 \quad}
 \tag{AFRP7}
\]
This is the precise cancellation of the leading common flux.
It does not set the next conditional third moment to zero.

NDP gives a_Q tensor a_Q<=C M_2 pointwise on the actual full
natural row. Scalar Young's inequality therefore yields
\[
 2R_Ja_J\cdot a_Q
 \le {1\over2}a_J^TM_2a_J+C R_J^2,
\]
and hence
\[
 \boxed{\quad
 {\cal E}_J'\le C{\cal E}_J+{\cal T}_J
                         -{1\over2}E[a_J^TM_2a_J].
 \quad}
 \tag{AFRP8}
\]
The constant is structural and independent of J, epsilon, and
the individual phase derivatives of the original row.
In particular the negative term controls both
E|a_J|^2 and E|a_J.dot.V_parent|^2 by NDP10.

Legality uses at most the third natural velocity moment for
AFRP5--8: g_J is affine in D, the transport adds one factor
of V or Y to a quadratic test, and the full physical quadratic
jump integral is finite. Polynomial cutoffs and spatial
cutoffs pass using those moments. The finite-dimensional
coefficient functions and their spatial derivatives are
bounded on each fixed problem, so no unproved posterior
regularity is needed here.

## 4. Value limit and the native fine face

Take nested derivative-closed trigonometric spaces, with
frequencies separating points on every spatial compact, and
refine the birth partition. Their union is dense in the
appropriate finite weighted L2 spaces. The risks decrease to
the pointwise conditional affine-regression risk
\[
 {\cal E}_{aff}
 =\inf_{u(s,o),a(s,o)}
       E|I-u(S,O)-a(S,O)\cdot D|^2 .
 \tag{AFRP9}
\]
One way to justify density for unbounded optimal coefficients
is to truncate them jointly on a set where they and O are
bounded; the resulting predictor is the original predictor
times an increasing indicator. Its L2 error tends to zero.
Then approximate the bounded coefficients using the finite
spaces and the finite second moment of D.

The constant-in-D choice a=0 gives
\[
 0\le{\cal E}_{aff}
      \le B_{\rm prod}^{\epsilon}
 :=E\,\operatorname{Var}(I\mid S,O).
 \tag{AFRP10}
\]
The ordinary native decoder has the exact sharp spatial
modulus and linear fidelity used by LFB/RPI. If a deterministic
floor tau_min is fixed and epsilon<=tau_min, then for tau>=tau_min
\[
 E|\tau Y+\epsilon Z|^\beta\le C\tau^\beta
 \tag{AFRP11}
\]
for a fixed positive beta. This is the only displacement input
needed by the LFB classifier proof.

Consequently, for Z_alpha<=c_*/alpha and
epsilon<=exp(-Z_alpha),
\[
 \int_{z_0}^{Z_\alpha}
       \int_{L_0}^{2L_0}
          {\cal E}_{aff,\alpha,L}(e^{-z})\,dL\,dz\le C.
 \tag{AFRP12}
\]
This uses the SAME ordinary parent family at every scale and
the common physical strip after c=L-tau. It neither changes
the parent law nor assumes a sharp modulus for a new field.

No corresponding pointwise fine bound for a fixed small
finite space J is asserted. Its value limit is taken only
after any uniform finite-space current estimate has been
proved. The finite-space risks are bounded by the mass, and
monotone convergence supplies their value passage.

## 5. A strictly positive coarse face survives affine prediction

At c=0, the actual parent velocity V_0~eta is independent of
(S,X_0,I), and independent of Y,Z. Let Cov(eta)=s_eta^2 Id,
where 0<s_eta^2<infinity. Conditional on S,O at tau=L,
\[
 \operatorname{Cov}(D)=s_\eta^2 Id+\operatorname{Cov}(Y),\qquad
 \operatorname{Cov}(I,D)=-\operatorname{Cov}(I,Y).
 \tag{AFRP13}
\]
Thus the conditional optimal affine risk is
\[
 B-\operatorname{Cov}(I,Y)^T
       [s_\eta^2Id+\operatorname{Cov}(Y)]^{-1}
           \operatorname{Cov}(I,Y),
 \quad B=\operatorname{Var}(I\mid S,O).
 \tag{AFRP14}
\]

Use the existing genuine-product coarse-face hypotheses:
both initial colors have structural positive masses on the
same birth set, and their initial spatial positions lie in
one structural compact set. For L in [L0,2L0], epsilon<=1,
and O in a fixed compact output set, the density
eta_L*varphi_epsilon is bounded below structurally. Also
\[
 \int |y|^2\eta(y)\varphi_\epsilon(o-x-Ly)\,dy\le C
\]
uniformly on that set. For example change variables through
epsilon Z and use sup_y |y|^2 eta(y)<infinity. Dividing by
the lower density shows Cov(Y|S,O)<=C_Y Id there, uniformly
in the allowed epsilon.

Conditional Cauchy--Schwarz now bounds the subtracted term
in AFRP14 by
\[
 {C_Y\over s_\eta^2+C_Y}\,B.
\]
Hence E_aff is at least a structural positive multiple of
the ordinary product Brier density on this compact output.
The already established coarse product overlap gives
\[
 \int_{L_0}^{2L_0}{\cal E}_{aff,\alpha,L}(L)\,dL\ge c_0>0.
 \tag{AFRP15}
\]
Every finite-space risk E_J is at least E_aff, so this lower
bound also holds before taking its value limit.

The independent parent velocity in AFRP13 is essential.
The argument uses NLA's first receiver r0=r, whose natural
tilt is exactly eta. It is not a claim about an arbitrary
incoming parent prior.

## 6. Exact regression gain in the remaining transport

Let g_(2,J) be the optimal degree-at-most-two polynomial in D
with the SAME output coefficient space H_J. Its risk is
E_(2,J)<=E_J, and nested orthogonal projection gives
\[
 E|g_{(2,J)}-g_J|^2=E_J-E_{(2,J)}.
 \tag{AFRP16}
\]
The function D_iD_j partial_i(a_J)_j belongs to that degree-two
space. Therefore
\[
 \boxed{\quad
 {\cal T}_J
 =2E[(g_{(2,J)}-g_J)
              D_iD_j\partial_i(a_J)_j].
 \quad}
 \tag{AFRP17}
\]
The moment assumption n+2sigma>4 suffices for this identity
and the degree-two projection gain; no derivative of the
degree-two optimizer is used here.

In particular
\[
 |{\cal T}_J|
 \le2(E_J-E_{(2,J)})^{1/2}
       \left(E|D_iD_j\partial_i(a_J)_j|^2\right)^{1/2}.
 \tag{AFRP18}
\]
This identifies a bounded positive projection gain, but the
second factor is not paid by NML or by the negative quadratic
source in AFRP8 alone. An unproved estimate of that factor,
or a fictitious telescope in degree, must not be inserted.

## 7. Precise remaining task and provenance

A current estimate for AFRP6, uniform in the finite predictor
space, with a GAC-admissible tight clock and paid error would
combine with AFRP8, AFRP12, and AFRP15. For example one could
absorb a strict fraction of the actual negative M_2 term
while bounding the rest by (A+Gamma)E_J and a vanishing
fully amplified error. This is OPEN.

The physical row is the original actual natural row throughout.
Only the statistical predictor and the independent observation
are chosen. No row is frozen, no physical endpoint law is
replaced, and the additional D information has its own
explicit positive coarse face.

Exact sources:
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9, for the same
  actual parent, product start, and linear native spatial fidelity.
- NML v2 4e3c82f3e99140dcb5623cce6f500514d923e758, audited by
  860cc0e6c2ec920fe27f9508092543a28ddb3759, for full moments
  and the exact fixed dimension lift.
- NDP 58b6c550cdbce48c05f300f89e9c978ccefb2af8, for a_Q,
  M_2 and a_Q tensor a_Q<=C M_2; its independent audit is pending.
- HSF b8ba41dbaba041e45205784d955c6bd6b9aab4ea, for the
  leading common-velocity flux that motivates the new predictor.
- LFB c70dd6a3dca90da8b3718f11048982872a779bbe and RPI
  c97e547dc218923932421673fae4909986dfd7c8, for the unchanged
  classifier/coarse-face inputs.

The author derived the affine potential and its current. Parent /root
independently suggested the fixed-degree polynomial extension and
the projection-gain interpretation, recorded here at degree two.
That extension is to be stated separately with its complete moment
order and physical polynomial estimate.
