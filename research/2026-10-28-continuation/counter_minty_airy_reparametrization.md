# A bounded Hamiltonian representation of the Airy hinge current

Date: 2026-10-28. Author: `/root/counter_new`.
Status: exact local geometric reduction; independent review requested.
The boundary-lifting statement in MAR4 is NOT proved. This is neither
whole-graph exclusion nor a solution of the spatial-label problem.

## MAR1. Convex resolvent and a matrix measure identity

Let U be convex and W^{2,1} on a planar open set. Work on a compact
subdomain K strictly inside it. Using supporting planes from a larger
compact subdomain, extend U to a globally finite Lipschitz convex
function agreeing with it near K. The following statements concern
only inverse images of K, so no regularity of this extension outside
that neighborhood is asserted or needed.

Use the resolvent parameter s and define

    G(s)=(Id+partial U)^(-1)(s),       P(s)=s-G(s).

Both G and P are 1-Lipschitz gradients of convex functions. Almost
everywhere their derivative matrices are symmetric, commute, and
satisfy

    0<=DG<=Id,       DP=Id-DG.

For every smooth compactly supported scalar test psi in K, one has the
matrix identity

    integral psi(G(s)) cof DG(s) ds
          =integral psi(z) [Id+D^2U(z)] dz.             (MAR1.1)

Here in dimension two the cofactor is linear in the matrix entries;
all matrices are symmetric, so adjugate/cofactor transpose conventions
coincide. A proof avoids any assumed area formula for the possibly
non-Lusin gradient map. Convolve the global Lipschitz convex extension
to obtain smooth U_epsilon. The map `F_epsilon=Id+grad U_epsilon` is a
global smooth diffeomorphism, with inverse G_epsilon. Ordinary change
of variables gives (MAR1.1) for this pair. The convex functions converge
uniformly, hence their resolvents converge uniformly on compact sets;
all G_epsilon are 1-Lipschitz, so DG_epsilon converges weak star in
L-infinity to DG. Linearity of the planar cofactor and uniform
convergence of psi(G_epsilon) pass the left side. The right side passes
by distributional convergence of the positive Hessian measures, and
equals the displayed L1 Hessian on K. Preimages of the test support
stay in a fixed compact set because the global convex extension has
bounded subgradients. This proves the identity.

## MAR2. The singular parameter part is purely vertical

Set `E={s:G(s) in K, det DG(s)=0}`. The ordinary Lipschitz area formula
for G gives Lebesgue measure zero to G(E). Formula (MAR1.1), extended
from smooth tests to Borel sets as an equality of positive matrix
measures, shows

    integral_E trace(cof DG) ds=0.

Indeed its pushforward is dominated by the absolutely continuous
measure `trace(Id+D^2U)dz`, which vanishes on G(E). Since DG is positive
semidefinite and in dimension two `trace(cof DG)=trace(DG)`, it follows
that

    DG=0,       DP=Id                   almost everywhere on E. (MAR2.1)

No injectivity of G on the singular set is required. Nondifferentiable
points of U can have entire resolvent fibers; the conclusion covers
them as well.

On `R={G in K, det DG>0}`, the Lipschitz area formula removes the inverse
images of exceptional Lebesgue-null base sets. At the remaining points
the ordinary inverse approximate differential gives

    DG=(Id+A)^(-1),       DP=A(Id+A)^(-1),
    A=D^2U(G(s)).                                      (MAR2.2)

If `rank D^2U<=1` almost everywhere, then DP has rank at most one on R.
Thus the entire parameter domain over K splits, up to null sets, into
the ordinary rank-one part and the purely vertical part (MAR2.1).
In particular `det DP=0` on R and `det DP=1` on E. This is consistent
with the Liu--Maly examples: their singular second Hessian measure may
have full support, even though the first Hessian measure is ordinary L1.

## MAR3. Exact bounded-current representation

Use the moving coordinates of HHE and rename the corresponding convex
Airy potential U. Thus in coordinates z=(t,y),

    H=U_t,       A=D^2U>=0,       rank A<=1,
    C=( (H_y)_+, -H_t 1_(H_y>0) ).

Let `H_tilde(s)=P_1(s)`, a globally Lipschitz scalar Hamiltonian, and
define the bounded field

    C_tilde=( (partial_2 H_tilde)_+,
               -partial_1 H_tilde 1_(partial_2 H_tilde>0) ).

On E, DP=Id, so partial_2 H_tilde=0 and C_tilde=0. On R, write the
nonzero eigenvalue of A as lambda_A (the zero-matrix case is immediate).
Since `A(Id+A)^(-1)=A/(1+lambda_A)`, the signs of A_12 and DP_12 agree
and

    C_tilde=C(G(s))/(1+lambda_A),
    det DG=1/(1+lambda_A),
    DG C_tilde=C_tilde.                                (MAR3.1)

The last identity holds because C is perpendicular to the rank-one
range of A, hence lies in its null direction. The Lipschitz area formula
on R now proves the exact vector-current pushforward identity

    G_# [DG C_tilde ds] = C(z)dz                       (MAR3.2)

locally on K. At almost every ordinary base point U is differentiable,
so its resolvent preimage is the unique point `z+grad U(z)`; the
exceptional base set contributes zero to C(z)dz. The singular parameter
part contributes zero because C_tilde vanishes there.

Consequently, if the original divergence is the finite measure q, then

    -integral C_tilde dot grad(psi composed with G) ds
                     = integral psi dq                (MAR3.3)

for every smooth base test psi supported in K. The composed test is
Lipschitz, so its gradient and this integral are legitimate. This is
an exact reformulation, not a formal product of two L1 Hessians.

## MAR4. The remaining boundary obligation

The bounded field C_tilde has a Lipschitz Hamiltonian. This suggests
using the ordinary Hamiltonian product rule and level decomposition in
the parameter plane. But (MAR3.3) tests its distributional divergence
only against functions `psi composed with G`. It does NOT establish
that `div C_tilde` is a finite measure, or that its restriction to R is
the absolutely continuous lift of q.

Formally the desired lifted source on R would be

    q_tilde(s)=q_density(G(s)) det DG(s),

with possible additional singular contributions on E. Proving a finite
boundary identity with this regular part would be a substantive new
step. In the actual HHE setting this source avoids the critical levels
and the original Hamiltonian discontinuities. A valid lift would make
the Lipschitz-Hamiltonian binary-level argument available.

The naive attempted test on the original side is
`psi(z)=phi(z+grad U(z))`. It is generally only W^{1,1}. Although the
formal identity `(Id+D^2U) C=C` cancels the bad derivative pointwise,
the original divergence equation for an L1 field does not automatically
extend to that test. Smoothing creates products of Hessians of the
same type as the HHE commutator. Thus (MAR3.3) cannot be upgraded by
asserting density of smooth tests without proving the required weighted
convergence. This is the exact boundary-lifting gap retained here.

Sources and scope: ARG supplies the convex W^{2,1} Airy potential only
under its whole monokinetic and integrability premises; HHE supplies the
finite hinge source only in its stated actual bounded-jump/moment
setting. The resolvent reduction above does not derive either premise
from LSP's binary spatial label. No developability, source-foliation,
or unrestricted kernel theorem is claimed.
