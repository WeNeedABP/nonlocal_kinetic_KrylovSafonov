# Independent audit of the conditional-covariance adjoint overlap bridge

Date: 28 October 2026. Reviewer:
`/root/entropy_approximation/square_dini_audit`, an actual separate worker.

CANDIDATE_VERSION: `conditional_covariance_adjoint_overlap.md` (CAO1--CAO7),
Git blob `8239f5ca07a37993f6f6de34bf1954e6c64848a8`.
This final version includes the explicit doubled-ball interior condition
and the actual free kinetic strengthening of the degeneracy example.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent primary-source inspection and
direct reconstruction of the drift lift, current-preserving mollification,
measure limit, positivity propagation, kinetic current identity and both
degeneracy examples. Direct mathematical discussion with the author resulted
in the doubled-ball wording clarification and checked the appended example.
No formal verifier or outside peer review is claimed.

SCOPE_CHECKED_AND_NOT_CHECKED: a conditional overlap theorem under local
uniform positive definiteness of the conditional moment matrix on a connected
OPEN region. The audit does not establish that premise for the original
stable law. The countermodels only refute replacing it by a.e. positive
determinant at the current-system or free-kinetic-law level.

VERDICT: NO_GAP_FOUND in this scope.

ISSUES: the initial CAO4 wording referred to arbitrary compactly contained
balls when the quoted estimate needs their doubles inside. The final source
now explicitly imposes `2D compactly contained` and takes epsilon small
enough; the reviewer checked that repair. No remaining material issue found.

MOST_FRAGILE_STEP_RECONSTRUCTED: the reverse Holder estimate has the SAME
ball on both sides and constants independent of coefficient derivatives;
the mollified CURRENT, rather than the coefficient alone, solves the exact
equation. These facts permit both absolute continuity of the limiting
measure and propagation of its zero set.

SOURCE_AND_HYPOTHESIS_CHECKS: independently opened Jung--Woo,
arXiv:2408.16522v2, Section 1.1 (1.3) and Section 4.1 (4.16), and Astala--
Jaaskelainen, printed page 612, Theorem 2.1 and the following positivity
argument. The former is the all-dimensional input; the latter is only a
two-dimensional corroboration. The original Fabes--Stroock paper itself
was not read. LSP was read in full during this audit session's preceding
OJS task. The bounded-test current interface is rederived in Section 5,
so no unchecked PSH/PWI theorem is needed for CAO1 or that interface.

Primary source links:

- https://arxiv.org/html/2408.16522v2
- https://www.acadsci.fi/mathematica/Vol34/vol34pp607-613.pdf

## 1. The exact external estimate is sufficient and has the required scale

Jung--Woo (1.3) states the reverse Holder inequality for nonnegative
driftless adjoint solutions, with exponent N/(N-1), the same ball on both
sides, and constants depending only on dimension and ellipticity. The
concentric double must lie in the equation's domain. Their (4.16) defines
the adjoint equation by testing against the nondivergence operator.
CAO applies only its smooth-coefficient, smooth-density case. The separate
drift proposition in that paper, involving an enlarged right-hand ball,
is not what is being invoked.

Astala--Jaaskelainen Theorem 2.1 gives the planar version, and the paragraph
after it explicitly uses a density point and enlargement of a zero ball
to obtain the zero-or-positive-a.e. dichotomy. It is not used to infer a
theorem in higher dimensions. This audit reconstructs that elementary
propagation for arbitrary N in Section 4.

## 2. The lifted matrix removes the drift exactly

Taking divergence of `Div(A eta)=G eta` gives the scalar adjoint equation

    Div Div(A eta)-div(G eta)=0.

For a smooth positive density u, put v=e^y u on the slab -1<y<1 and

    B_zz=A,       B_zy=B_yz^T=-G/2,
    B_yy=c exp(-y).

Choose, for example, `c=e[1+B_0^2/(2 kappa)]`, rather than leaving it an
unbounded independent parameter. The quadratic form satisfies

    xi.A.xi-s G.xi+c exp(-y)s^2
      >=(kappa/2)|xi|^2+[c/e-B_0^2/(2 kappa)]s^2.

It therefore has a positive lower bound and a finite upper bound depending
only on the original structural bounds. The two off-diagonal entries give

    2 sum_j partial_(z_j) partial_y [-(G_j/2)e^y u]
       =-e^y div(Gu).

The last diagonal product is `B_yy v=cu`, independent of y, so its second
y derivative vanishes. The other diagonal terms give `e^y Div Div(Au)`.
Thus `Div Div(Bv)=0` exactly, with the correct sign and factor one half.
No bounded-drift adjoint theorem is imported. If a global coefficient
extension is desired for a source convention, first restrict to a doubled
interior ball and extend smoothly by a convex interpolation to a fixed
positive matrix outside a larger interior neighborhood; ellipticity is
preserved and derivative bounds do not enter the estimate.

## 3. Mollifying the currents gives an exact smooth equation up to the boundary

Let eta be one of the two nonnegative measures. Work on
`Omega_epsilon={z:dist(z,boundary Omega)>epsilon}` for an approximate identity
supported in the epsilon ball. The products A eta and G eta are locally
finite measures. Their convolutions satisfy

    Div[(A eta)*phi_epsilon]=(G eta)*phi_epsilon

on that interior. Adding epsilon I to the matrix current does not change
its divergence. With `u_epsilon=eta*phi_epsilon+epsilon`, division by this
strictly positive smooth density yields the exact CAO4.2 system.

Convolution of the eta-relative quadratic-form bounds, followed by addition
of epsilon I, gives

    min(kappa,1) u_epsilon I <= M_epsilon
        <=max(L,1)u_epsilon I.

Also `|H_epsilon|<=B_0 eta*phi_epsilon<=B_0 u_epsilon`.
Thus the smooth coefficients have epsilon-independent bounds even where
eta itself vanishes. No relation between `(A*phi)u_epsilon` and A eta is
assumed or needed.

Fix a lifted ball D with its double compactly inside `Omega times (-1,1)`.
For all sufficiently small epsilon the whole double lies in the convolved
equation domain. The preceding lift and primary estimate imply a uniform
L^p(D) bound, p=N/(N-1)>1, since the local L1 masses of eta*phi_epsilon are
bounded by eta on one fixed larger compact subset. Weak L^p compactness
and convergence against compactly supported continuous tests identify the
limit measure as `e^y eta(dz)dy` with an L^p local density.

It follows that eta is absolutely continuous: integrate over a nontrivial
y interval, or test against product functions, to obtain `eta=u(z)dz`.
Covering by countably many such interior balls gives this globally on Omega.
Now ordinary local L1 convergence of `u*phi_epsilon+epsilon` is available.
In particular the integral on D on the right of the reverse Holder estimate
converges. Weak lower semicontinuity on its left passes the SAME-ball
inequality to `v=e^y u`.

The order of this argument matters: convergence of an arbitrary measure on
ball boundaries is not used before absolute continuity is established.

## 4. Same-ball reverse Holder forces the positivity dichotomy

Let E={v=0}. If E has positive Lebesgue measure, choose a density point and
an interior ball D at which `|D minus E|/|D|<C^(-N)`. Holder followed by the
same-ball estimate gives

    integral_D v
      <=C (|D minus E|/|D|)^(1/N) integral_D v.

Its finite nonnegative integral must vanish. Choose a fixed small delta>0
such that `1-(1+delta)^(-N)<C^(-N)`. If v vanishes on a ball, apply the
same argument to the concentric ball enlarged by 1+delta: any possible
positive values occupy only that small relative shell. Whenever its
double lies inside the domain, the enlarged ball is also a zero ball.

This propagates along every compact path. More explicitly, the path has
positive distance from the boundary; first enlarge the original zero ball
to a fixed radius below a quarter of that distance, then shift centers by
a sufficiently small fixed fraction of that radius. Consecutive equal
balls have a complement-of-overlap fraction below C^(-N), so the same
argument carries zero from one to the next. A finite chain reaches the
other endpoint. Thus the zero set is the whole connected lifted domain,
up to null sets. Otherwise v, and hence u, is positive almost everywhere.

For locally bounded coefficients and local positive lower bounds, a finite
cover of each compact connecting path supplies common constants for this
argument. Therefore every nonzero eta in CAO1 has a positive density a.e.
Two such measures cannot be mutually singular, proving the claimed lemma.

## 5. The tagged kinetic current uses the actual generator and initial label

For `g_j(v)=exp(-|v|^2)a_j(v)`, both g_j and its first two derivatives are
bounded, and so is `v_k g_j(v)`. The stable even generator bound follows
directly by pairing increments: the second difference is O(|w|^2) for
small w and bounded for large w. Integrating against the stable upper
kernel gives a uniform bound on the actual predictable `L_t g_j(V_t)`.
Finite receiving generators of bounded rate preserve that bound.

Apply the actual kinetic martingale identity to `psi(t,X_t)g_j(V_t)` with
psi compactly supported in the open physical-time interior. Its transport
term produces the row `E[w(V)a_j(V)a_k(V)|t,X]`, and its velocity generator
produces G_j. Multiplication by the initial filtration-measurable label
indicator is legitimate. Since that label equals chi(t,X) on occupation,
conditional expectation factors it out of both terms, giving the SAME
coefficient A and source G for the two tagged measures.

No regularity or derivative of chi is used. The compact support in physical
time eliminates initial/terminal measures; no killed-population endpoint
term or singular-carrier restriction is discarded. The covariance lower
bound is then an additional hypothesis needed to apply Section 4. With an
upper eigenvalue bound L, `det A>=delta` gives
`lambda_min(A)>=delta/L^(n-1)`; conversely `A>=kappa I` gives
`det A>=kappa^n`. These are uniform-region statements, not a.e. positivity
statements.

## 6. Both degeneracy examples are exact within their stated scope

For CAO6.1, `A=diag(1,x^2)`, `G=(0,2x)`, and Lebesgue densities restricted
to x>0 or x<0, the only normal-interface term is `x^2 delta_0=0`.
Thus both nonzero mutually singular colors satisfy the same vector current
equation while det A>0 almost everywhere. The conditional two-point velocity
interpretation alone is not an actual-law realization of this first example.

The appended example DOES have an actual free kinetic realization. Its
stationary mass is `integral_(-1,1)12y^2dy=8`; the ballistic mass is
`integral_(-1,1)(1+u^2)^(-3/2)du=sqrt(2)`. The stated Z is correct.
At t in (1,2), |x|<1 ensures |x/t|<1, so the ballistic density is

    (1/t)(1+(x/t)^2)^(-3/2)=t^2/(t^2+x^2)^(3/2).

Multiplication by its velocity x/t gives m and P exactly as stated.
Adding the stationary summand yields, with r=sqrt(t^2+x^2),

    S=[[t^2/r^3+12x^2, tx/r^3],
       [tx/r^3,          x^2/r^3]],
    det S=12x^4/r^3.

Direct differentiation gives zero divergence in both rows, equivalently
the cofactor-Hessian identity in CAO. At x=0 its normal column is zero,
so restricting to either color introduces no interface current. With
`mu=Z^(-1)rho dt dx`, dividing by rho gives precisely the conditional
unweighted moment matrix of this actual law. Both populations retain the
sign of their initial position for all t>0, so the nontrivial spatial label
is exactly conserved.

For the Gaussian weight, only the ballistic matrix is multiplied by
`exp(-(x/t)^2)`. Along its rank-one direction,

    (t partial_t+x partial_x) exp(-(x/t)^2)=0,

so its row divergence stays zero. The stationary matrix is unchanged.
Its determinant is exactly `12x^4 exp(-(x/t)^2)/r^3`. The weighted moment
matrix therefore remains positive definite off the separating line, and
all true velocity-generator sources are zero because V is constant.

This actual free law has K=0. It demonstrates that projected absolute
continuity, smooth positive projected density, and a.e. conditional
nonflatness do not alone force communication. It does not satisfy the
positive stable lower bound and is not a counterexample to the target.

## 7. The unproved premise remains explicit

CAO supplies a rigorous conditional bridge from open-region uniform
conditional moment nondegeneracy to label overlap. It does not show that
the original stable law provides such a region joining both colors.
Localizing the current to an arbitrary determinant level set creates
uncontrolled interface divergence and is not justified by the bridge.
Proving a suitable covariance lower bound, or a genuine degenerate-adjoint
communication estimate using the original jump dynamics, remains necessary.
