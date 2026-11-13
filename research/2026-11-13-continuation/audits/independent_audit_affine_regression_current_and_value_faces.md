# Independent audit: affine regression current and its native value faces

Date: 2026-11-13 UTC. Auditor: /root/current_bound.
Candidate: AFRP v1, notes/native_affine_regression_potential_and_common_flux_cancellation.md.
Exact source blob: f31a2356620d6f3e968296b109cfd0504fb1183f.
Verdict: **NO_GAP_FOUND for the stated finite-projection identities,
physical inequality, value limit, and affine coarse/fine faces.**
The quadratic transport term is still open. Section 6 below supplies an
additional all-predictor coarse-face calculation, derived by this auditor
and sent to /root for review; it is not presented as an independently
audited discovery merely by being included in this audit.

## 1. Fixed law, moments, and legal finite differentiation

I read AFRP completely. The exact shared inputs are NLA v2
(a0b78dd9cf86ae5c47327a3028c7754b878fd8e9), NML v2
(4e3c82f3e99140dcb5623cce6f500514d923e758), and NDP v1
(58b6c550cdbce48c05f300f89e9c978ccefb2af8). I previously audited NML
at 860cc0e6c2ec920fe27f9508092543a28ddb3759. The observation uses the
actual ordinary parent, independent fresh Y~eta, and a FIXED spatial
Gaussian error epsilon Z. It does not use a reversed Markov law or an
age-weighted replacement population.

Conditional on any actual (X,V), the joint (O,D) density is exactly

  eta(V-d) phi_epsilon(o-X-tau(V-d)).

The Jacobian of Y=V-D is one. Positivity makes every linearly independent
finite affine/trigonometric basis have a positive definite Gram matrix.
Its entries have locally absolutely continuous time dependence: the
quadratic Gram tests acquire at most a third power of V or Y under
transport, and their full natural collision terms have finite second
jump moments. The fixed p>4 assumption pays all of these and the later
quadratic projection. Continuity and positive definiteness on a compact
positive-tau interval give a bounded inverse for each individual finite
problem. No bound uniform in J or epsilon is inserted.

Differentiating the optimizer contributes a vector in its original finite
space, so orthogonality removes its coefficient derivatives. The birth
partition remains fixed during this finite calculation and no positive
birth fiber is divided by a small mass.

## 2. Exact signs and the physical square

Along increasing physical age c at fixed L, tau=L-c, and
O=X+tau Y+epsilon Z has drift V-Y=D. Physical jumps leave O unchanged
and change D by w. Consequently the reverse-age operator on a fixed
test is -D.grad_o minus the full velocity generator in d. Applied to
R_J^2=(I-g_J)^2, this gives

  2 R_J D.grad_o g_J+2R_J L_Qg_J-Gamma_Q g_J.

Since g_J=u_J+a_J.dot.D and its coefficients are unchanged by a physical
jump, L_Qg_J=a_J.dot.a_Q and Gamma_Qg_J=a_J^T M_2 a_J, with the FULL
natural drift and jump matrix. This reconstructs all signs in AFRP5.
There is no derivative of the fixed epsilon Z law, no product-source
term, and no omitted large physical mark.

Derivative closure gives partial_i u_J in H_J. Thus E[R_J D_i partial_i
u_J]=0 exactly by the degree-one normal equations. The surviving term
is precisely 2E[R_JD_iD_j partial_i(a_J)_j], not zero by the affine
normal equations.

The only NDP estimate needed for AFRP8 can also be checked directly.
The canonical small drift is bounded and M_2>=cI. The full large-mark
rate is bounded, so Cauchy--Schwarz gives

  (int_large wQnu) tensor (int_large wQnu)<=C M_2.

Together these imply a_Q tensor a_Q<=C M_2. Therefore
2R_J a_J.dot.a_Q <=(1/2)a_J^T M_2 a_J+C R_J^2.
The receiving-ball lower bound for M_2 supplies c(I+V tensor V), so the
negative term indeed controls E|a_J|^2 and E|a_J.dot.V|^2. This does not
control grad_o a_J or the missing third-moment transport pairing.

## 3. Value passage and the fine face

The finite coefficient spaces can be chosen to have the stated density:
for example take nested finite real sine/cosine spaces whose union uses
all rational frequencies, together with constants, and refine the birth
partition. The union is an algebra separating points on compacts and is
dense in each required finite weighted L2 space. Merely point separation
by an arbitrary frequency set would not alone supply the full density
claim; the explicit legal choice above resolves that construction detail.

For the optimal measurable affine coefficients, use a common increasing
cutoff where O and all coefficients are bounded. It multiplies the whole
predictor by one indicator, so L2 convergence follows from the predictor's
own finite L2 norm even if its coefficients separately exhibit large
cancellations. The bounded cutoffs can then be approximated in the
finite weighted coefficient norm using E(1+|D|^2)<infinity. This proves
the value limit AFRP9 without a uniform Gram-inverse estimate.

The scalar predictor class is contained in the affine one, giving
E_aff<=B_product^epsilon. On tau>=tau_min and epsilon<=tau_min, the
independent displacement tau Y+epsilon Z has the required fixed positive
moment bounded by Ctau^beta. Thus the SAME ordinary-parent sharp-decoder
classifier argument gives AFRP12. Its constants do not depend on J,
epsilon, or the individual classical phase derivatives. No pointwise
fine estimate for a fixed small J is asserted. Once a uniform finite-J
current gate exists, monotone/dominated convergence of the risks on each
fixed floor gives the required value passage.

## 4. The affine coarse floor

At the true first birth, V_0~eta is independent of (S,X_0,I,Y,Z), while
O depends only on S,X_0,Y,Z. Therefore, conditionally on (S,O),
Cov(D)=Cov(eta)+Cov(Y) and Cov(I,D)=-Cov(I,Y), exactly as AFRP13.
This independence is specific to the genuine initial product receiver.

On compact output and initial spatial sets, the density eta_L*phi_epsilon
has a positive lower bound uniform in L in [L0,2L0] and epsilon<=1.
Restricting the Gaussian variable to its unit ball proves it directly.
The second-moment numerator is bounded by L0^(-n) sup_y |y|^2 eta(y),
so Cov(Y|S,O)<=C_Y I there after division by that lower density. The
common birth-fiber mass cancels; no inverse small-fiber constant appears.

The positive block covariance of (I,Y) gives
Cov(I,Y)^T Cov(Y)^dagger Cov(I,Y)<=Var(I|S,O), with the vector vanishing
on the null space of Cov(Y). Since every eigenvalue of Cov(Y) is at most
C_Y, the subtraction in AFRP14 is at most
C_Y/(s_eta^2+C_Y) times that scalar variance. This proves the stated
positive affine coarse fraction. The inherited coarse hypothesis must
retain both colors on one common observed-birth set, as AFRP explicitly
requires; total color masses with disjoint birth supports would not be
a substitute.

## 5. Degree-two gain and remaining obligation

The same coefficient space makes
D_iD_j partial_i(a_J)_j a valid degree-two predictor. Orthogonality of
I-g_(2,J) to that space and Pythagoras give AFRP16--17 exactly. Its square
is integrable because E|D|^4<infinity and the finite coefficient
derivatives are bounded. Cauchy--Schwarz gives AFRP18. The second factor
has not been paid by the negative M_2 term or by moment bounds alone.
Thus the source correctly retains the quadratic transport term as the
missing current estimate; no false telescope in degree is used.

## 6. Additional calculation: a coarse floor uniform over ALL predictors

The positive coarse face actually survives revelation of the FULL pair
(O,D), not merely affine regression. This supplies a bound uniform in
polynomial degree or any finite predictor class.

At c=0, condition on a spatial birth point X_0=x, and retain the exact
independent parent velocity V_0~eta and fresh Y~eta. Their joint output
kernel at tau=L is

  K_L^epsilon(o-x,d)
    =int eta(y)eta(y+d)phi_epsilon(o-x-Ly)dy
    =L^(-n) E_Z[
       eta((o-x-epsilon Z)/L)
       eta(d+(o-x-epsilon Z)/L)].                 (AFC1)

The change of variables is exact. Choose fixed compact output balls for
o and d and the fixed compact spatial birth set. For L in [L0,2L0] and
0<epsilon<=1, restricting to |Z|<=1 places both eta arguments in a
fixed compact set. Since eta is strictly positive there,

  0<c_*<=K_L^epsilon(o-x,d)<=C_*                  (AFC2)

uniformly on those compact sets. The upper bound uses
L0^(-n)||eta||_infinity^2 and is valid for all x,o,d.

Let w_i(s) be the two initial compact spatial birth masses and w(s)
the full birth mass. On the compact output product, the two joint color
densities satisfy R_i(s,o,d)>=c_* w_i(s), while their sum is at most
C_* w(s). Therefore their full conditional Brier integral obeys

  E Var(I|S,O,D)
    >=c int [w_0(s)w_1(s)/w(s)]ds,                (AFC3)

where c includes the fixed output volume. Use the actual underlying
finite birth measure if ds is not the chosen reference; zero fibers are
omitted. The genuine coarse overlap hypotheses make the right side
structurally positive on the common birth set. Integrating L over its
fixed positive interval preserves a positive structural lower bound.

For every measurable predictor G(S,O,D), conditional least squares gives
E|I-G|^2>=E Var(I|S,O,D). Hence AFC3 bounds below every polynomial degree,
every finite coefficient space, and the full conditional-posterior limit,
uniformly in alpha and the allowed epsilon. This argument does not
remove or replace the independent parent velocity, and does not assert
any current inequality for the enlarged predictor class.

The full original Holder target remains open. The audited new interface
is an exact cancellation, a structural physical-current bound, and
legitimate value faces; the remaining regression transport still needs
a uniform signed estimate.
