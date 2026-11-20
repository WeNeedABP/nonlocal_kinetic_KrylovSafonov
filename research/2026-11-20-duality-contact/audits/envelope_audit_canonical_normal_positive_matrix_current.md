# Independent audit of NMC35's canonical positive matrix current

20 November 2026. Reviewer: `/root/envelope`.

Candidate read in full:
`notes/original_canonical_normal_positive_matrix_current.md`,
exact blob `a184897d6fc9dd7f61f0823978ad869e63374a71`.
Relevant exact inputs already read: DKN35, SRD35
`bb6255911310755104b0321499c154c5bac368fb`, ECR35 v2,
and CST35 `aeca6d86bb315b2e8dc63bea0318bbaf18c72374`.

**Verdict: NO_GAP_FOUND within the stated local convex-potential scope.**
This is an independent reconstruction of the claimed weak current and its
positive product estimate. It is not a verification of a diffusion
ellipticity floor, original-source trace on the matrix carrier, or target
communication theorem; NMC explicitly leaves those conclusions open.

## 1. Sign and transpose check

With D=partial_t-(B^T p) dot grad_p and Z=grad_p Phi,

    D Z=B Z+grad_p(D Phi).

Thus, writing S=D Phi=C-R, the differentiated equation is
D Z=B Z-grad_p R. For D rho=0, integrating D[rho varphi(t,Z)]
gives the physical kinetic term plus
integral rho grad_z varphi dot grad_p S.
Normal integration by parts gives

    -integral S[
        rho D_p^2 Phi:D_z^2 varphi
                         +grad_p rho dot grad_z varphi].

The C contribution is precisely the integral of a compact normal divergence
and is zero. The remaining two terms have the POSITIVE R sign in C6.
This also checks the sign of the drift b and the distributional form C15.

## 2. The Hessian product is paid before passage to a limit

For the physical quadratic varphi=chi(t)|z|^2/2 on the bounded gradient range,
the Hessian contraction is chi tr(H). Since rho,R,H are nonnegative in
the required senses, its integral is nonnegative. The exact identity
therefore bounds it above by the absolute values of the three stated
terms: time endpoints/cutoff, kinetic quadratic drift, and the normal-density
gradient term. Each term has the bound in C8.

The last term really uses the normal L1 R budget. Its sign is not known and
its normal derivative is not dropped. No inequality interchanges the
uncontrolled product of weak limits with a product of their limits.

## 3. Convexity-preserving regularization

In the coordinates pi=exp(t B^T)p, partial_t Phi_tilde=S. Nonnegative
space-time convolution preserves both the upper bound partial_t Phi_tilde<=C
and convexity of every pi slice. Transforming back therefore gives the
EXACT D Phi_delta<=C, without a transport commutator.

The locally bounded linear transformations preserve a uniform local
normal-gradient bound. Since trace B=0 their normal Jacobian is one, and
the stated local L1 R estimate transfers directly to the mollified defect.
The approximate-identity convergence of local weak first derivatives gives
the stated a.e. and finite-Lq convergence of Z_delta.

## 4. Pushforward and singular-face scope

The quadratic estimate gives locally finite nonnegative matrix measures
M_delta; the normal-boundary term gives uniformly finite vector measures
b_delta. Their supports lie in a common compact physical range. Weak
subsequential limits therefore exist. The canonical occupation nu_delta
converges to the actual gradient pushforward because Z_delta converges
a.e. with a uniform range bound. Passing the smooth physical tests proves
C14 with these actual limiting measures.

The distinction between nu and M is necessary. Near a normal gradient
jump, regularization fills the segment between its endpoint contact values.
The Hessian-weighted image can charge that segment even though ordinary
normal Lebesgue occupation does not. NMC keeps this carrier explicitly and
does not apply an original PDE or original-height trace to it.

The order of first sending the mollifier scale to zero at each fixed
classical native stage is also correct. It recovers that stage's genuine
canonical contact occupation before the changing native field is passed
to a limit. The scaled-normal factor 1/c in the final paragraph of section 6
is required and correctly retained.

## 5. The fractional corner diagnostic

For sigma<1, a uniformly bounded Lipschitz continuation of
sqrt(v^2+epsilon^2)-epsilon has uniformly finite full absolute stable
curvature, because the small-mark integral is bounded by
C integral_0^1 r^(-sigma)dr. Choose its continuation positive away from
zero, as permitted in the note. After adding a fixed positive quadratic,
a sufficiently small fixed cone lies below the limiting obstacle globally.
The convex minorant therefore retains a nonzero corner, so its dual is
flat on a normal interval. On that interval its velocity Hessian is zero
while the gradient pushforward has a velocity atom.

This validates the diagnostic's limited purpose: bounded fractional
receiving work does not itself imply the desired pointwise positive
velocity matrix on the canonical occupation. The example supplies no
native complementary failure family and is not used as one.

## Remaining obligation

NMC provides a genuine positive matrix CURRENT with a controlled boundary
current. To use it for hypoelliptic communication requires a further
coercivity or original receiving-height estimate on the matrix's TRUE
carrier, or a proof that the singular face component can be absorbed.
Neither ordinary kinetic martingale realization nor M<<nu follows merely
from the weak identity.
