# MPS35 — Stability of the complete canonical matrix graph current

20 November 2026. Author: `/root/original_law`.
**New auxiliary theorem; independent audit requested.**
The unrestricted target remains open. The theorem preserves the
off-contact face matrix; it does not replace that matrix by an original
velocity-jump current.

Exact inputs:
SPS35 `cb9290bbba64bb0a7ffe7f30e868f67fbc167e92`,
SWB35 `4f05d7bc2818091e9c0446ebdc1ee51c7161f8b4`,
NMC35 `a184897d6fc9dd7f61f0823978ad869e63374a71`,
and GCC35 v2 `180b94743104e3efdf95db3925e538e8b6c79ee4`.
The proof below is elementary once the displayed SPS/SWB estimates are
available. It needs no imported parabolic Monge--Ampere continuity
theorem.

## 1. The precise current, common gauge, and local statement

Initially let u and v be smooth convex normal potentials on an enlarged
time/normal patch. Use the SAME fixed upper constant C:

    D u<=C,              D v<=C,
    R_u=C-D u>=0,        R_v=C-D v>=0,
    D=partial_t-(B^T p) dot grad_p,       trace B=0.        (M1)

Assume uniform bounds for their values and normal slopes there, and

    ||u-v||_infty<=epsilon,             0<epsilon<1.       (M2)

All tests are supported strictly inside the patch. The test's physical
gradient range lies in the common bounded slope range. Enlarge the
patches a fixed amount when a cutoff or the one-dimensional
inf-convolution below is used. All constants may depend on these fixed
margins, the value/slope bounds, C, B, and the test.

Define the matrix-valued graph measure

    M[u]=(t,p,grad_p u)#[
                   R_u(t,p) D_p^2u(t,p) dt dp].           (M3)

It is positive semidefinite. A finite compact normal/time prior is
inserted as a test or cutoff, rather than silently removed. The physical
matrix pushforward is its projection to (t,z), z=grad_p u.

For every fixed smooth compact matrix test F(t,p,z), the theorem is

    | integral F:dM[v] - integral F:dM[u] |
                                      <=C_F sqrt(epsilon). (M4)

This includes arbitrary matrix tests, not only physical Hessians
D_z^2 phi. It therefore compares the complete matrix and not merely its
double divergence. The constant does not involve stage-dependent
second derivatives or two-sided time Lipschitz constants.

The same result defines a unique canonical matrix graph completion for
locally Lipschitz convex u satisfying M1. Its definition uses smooth
admissible approximation. Singular face contributions are retained.
The unqualified product of an L1 source with an arbitrary singular
Hessian is NOT used as a definition.

## 2. Reduction to transported coordinates

Put E_t=exp(tB), pi=E_t^T p, and

    ubar(t,pi)=u(t,E_t^(-T)pi).
    y=grad_pi ubar=E_t^(-1) grad_p u.                    (M5)

Then partial_t ubar=D u, dp=dpi, and

    D_pi^2 ubar=E_t^(-1) D_p^2u E_t^(-T).                (M6)

The source R is unchanged. The physical matrix transforms by conjugation
with E_t. Thus M4 for B=0 implies the general statement after a fixed
smooth transformation of the test and nested patches. We prove the
remaining assertions with B=0. In particular all quadratics and
directions used below are transported when returned to the original
kinetic coordinates.

## 3. SPS for a smooth joint graph test

The SPS estimate remains valid when its separated test
a(t,p)phi(t,z) is replaced by a fixed smooth joint test G(t,p,z),
compact in (t,p) and with bounded needed derivatives on the slope range:

    | integral R_v G(t,p,grad v)
            - integral R_u G(t,p,grad u) |
                                      <=C_G sqrt(epsilon). (M7)

Here is the exact additional calculation. Let d=v-u, u_s=u+sd,
Z_s=grad u_s, H_s=D^2u_s, R_s=C-partial_t u_s. Then

    J(s)=integral R_s G(t,p,Z_s)

satisfies

    J'(s)=integral d G_t(t,p,Z_s)
          +2 integral R_s G_z(t,p,Z_s) dot grad d
          +integral R_s d [
                  div_p^explicit G_z(t,p,Z_s)
                         +H_s:D_z^2G(t,p,Z_s)].          (M8)

Indeed differentiate J, integrate -d_t G in time, use
partial_t Z_s=-grad R_s, and integrate that gradient in p. The factor
two is real. The displayed p divergence differentiates only the explicit
normal argument, with z held fixed.

SPS/SWB give on the common enlarged support

    integral R_s<=C_0,
    integral R_s trace H_s<=C_1,
    integral (R_u+R_v)|grad d|^2<=C_2 epsilon.            (M9)

Thus all terms in M8 are O(epsilon) except the gradient term, which is
O(sqrt(epsilon)) by Cauchy--Schwarz. This proves M7. Actual normal and
time cutoff derivatives are included in G; none is discarded.

## 4. A rank-one normal change of variables

Fix a unit direction e and a small FIXED kappa>0. Choose kappa so that
2 kappa times the slope bound is less than the available normal-patch
margin. Define, locally on the enlarged inner patch,

    u^e(p)=inf_theta [
                   u(p-theta e)+theta^2/(2 kappa)].      (M10)

The minimizer satisfies

    theta=kappa e dot grad u(p-theta e),                 (M11)

so |theta|<=kappa M_1. Consequently every minimizer stays inside the
declared original patch. One may first restrict theta to a slightly
larger compact interval; M11 then shows the minimizer is interior.
This is a local construction with verified minimizers, not a global
extension of an unprescribed dual.

The theta objective is strictly convex, so the minimizer is unique.
For smooth u, u^e is smooth and convex. It has the same slope bound
(up to the declared enlarged-patch bound), and

    partial_t u^e(p)=partial_t u(p-theta e)<=C.           (M12)

Equivalently, the upper time inequality is preserved by the infimum,
even before differentiating. Define its OWN positive source by
R_u^e=C-partial_t u^e. The same construction applied to v obeys

    ||u^e-v^e||_infty<=epsilon.                          (M13)

For an OLD normal p set Z=grad u(p) and

    T_u(p)=p+kappa(e dot Z)e.                            (M14)

Then the minimizer for u^e at p'=T_u(p) is the old p, and exactly

    grad u^e(p')=Z,
    R_u^e(p')=R_u(p),
    det D_p T_u=1+kappa e^T D_p^2u(p)e.                 (M15)

The last equality is the rank-one determinant identity. Along every
line parallel to e the map T_u is strictly increasing, and its
orthogonal coordinates are unchanged. It is therefore injective on
the declared line sections. This supplies the legitimate local change
of variables; the support and minimizer restrictions above prevent a
boundary contribution from being added.

## 5. Matrix directions are differences of source graph measures

Let f(t,p,z) be a fixed smooth scalar graph test with compact normal/time
support. Choose a smooth cutoff b(p') equal to one on every image of
that support under T_u and T_v and supported on the larger patch.
Such a SINGLE cutoff exists because the displacement in M14 is at most
kappa M_1. Put

    f_e(t,p',z)
       =b(p') f(t,p'-kappa(e dot z)e,z).                 (M16)

Using M15 and changing variables gives the exact identity

    kappa integral R_u f(t,p,Z) e^T D^2u(p)e dt dp
       = integral R_u^e f_e(t,p',grad u^e(p')) dt dp'
                    - integral R_u f(t,p,grad u(p))dt dp. (M17)

The cutoff b is identically one wherever the transformed integrand can
be nonzero. The same exact identity holds for v with the SAME b and
f_e. Every source in M17 is the actual reserve of its displayed
potential. There is no assignment of an old source to an unrelated
new point.

Apply M7 first to u^e,v^e and then to u,v. M13 and M17 imply

    | integral R_v f e^T D^2v e
                  - integral R_u f e^T D^2u e |
                                <=C_f kappa^(-1)sqrt(epsilon). (M18)

All maps inside f are their own maps. Kappa is fixed by the patch and
slope bound, so its factor is part of the legitimate constant.

The diagonal matrix entries follow with e=e_j. For i!=j, use
e=(e_i+e_j)/sqrt(2) and

    H_ij=e^T H e-(H_ii+H_jj)/2.                          (M19)

Applying M18 with each scalar coefficient of F proves M4.

## 6. The primal determinant interpretation and the actual gauge

When the primal Legendre transform Gamma=u^* is smooth strictly convex,
M10 is exactly the dual of

    Gamma^e(z)=Gamma(z)+kappa(e dot z)^2/2.               (M20)

In transported coordinates the added quadratic is independent of time.
In the original kinetic coordinates it is a transported quadratic,
so Y q_e=0. Therefore

    C+Y Gamma^e=C+Y Gamma                                 (M21)

at the SAME physical point, including filled-face means when reached by
a limiting construction. No genuine-contact claim about the modified
primal is needed for this source identity.

If H=D_z^2Gamma, then

    det(H+kappa e tensor e)-det H
                              =kappa e^T cofactor(H)e.   (M22)

Thus M17 is precisely the rank-one polarization of source-weighted
parabolic Monge--Ampere measures. This explains why the full matrix
is recovered from SPS even though an arbitrary physical matrix test
is not a Hessian test.

The constant C in all these expressions is the SAME. Changing C by a
constant c changes the matrix by the corresponding canonical unweighted
Hessian graph current, multiplied by c. It does not change the signed
GCC branch-reserve difference. This theorem compares the complete
positive matrix with its fixed gauge; it does not subtract that gauge
while retaining an unjustified positive floor.

## 7. Canonical singular completion and approximation independence

For a fixed locally Lipschitz admissible u, smooth it in the transported
coordinates on smaller patches. Positive convolution preserves convexity
and the upper time inequality. It converges locally uniformly to u.
If useful, add a vanishing positive normal quadratic independent of
transported time to obtain strict convexity.

For any two such smooth approximations, M4 shows that their graph
matrices are Cauchy against every smooth compact graph test. NMC/SWB's
local R trace-Hessian bound gives uniformly bounded positive matrix
mass on the enlarged compact. Therefore they converge to a unique
positive semidefinite matrix-valued Radon measure on (t,p,z).
Approximation independence follows from the same M4 comparison.

The limiting graph is contained in z in partial_p u(t,p): uniform
convergence of convex functions gives closed-graph convergence of their
subgradients. This includes entire face gradients, rather than assigning
the a.e. gradient to a singular Hessian carrier.

The same comparison passes to two locally Lipschitz admissible
potentials by separate admissible approximation. In particular M4 is
uniform when the original native stage changes: it compares the TWO
specified potentials at that stage. It does not assert that a
time-discontinuous limit has already been supplied with a new source
density. That further limit can instead be taken as a weak current
limit with its declared time convention.

## 8. A face survives with its correct physical interpolation

For a transparent local example, let

    u(t,p)=max(z_0 dot p+c_0(t), z_1 dot p+c_1(t)),
    d=z_1-z_0 !=0,        R_i=C-c_i'(t)>=0.              (M23)

Here z_0,z_1 are fixed, and c_i are smooth. Smooth only the maximum
through a convex profile with derivative theta increasing from zero to
one. Across the normal interface d dot p+c_1-c_0=0 one has

    Z_theta=z_0+theta d,
    R_theta=(1-theta)R_0+theta R_1.                      (M24)

The singular graph matrix is

    [d tensor d/|d|] dt dH^(m-1)(p on the interface)
                  times integral_0^1 R_theta
                                 delta_(Z_theta)(dz)dtheta. (M25)

This follows directly by the one-dimensional change dtheta =
F''(g/epsilon) dg/epsilon and normal coarea dg/|d|.
It is independent of the smoothing profile. It lives on the WHOLE
physical segment, even though the ordinary canonical occupation has
only endpoint gradients.

The formula also applies in an augmented normal space that includes a
native label parameter. Its physical gradient coordinate is then the
mixed label along the segment. The new matrix theorem preserves this
interpolation; it does not declare the matrix-supported label binary
because the ordinary native occupation is binary.

For physical Hessian tests, M25 reduces to CFE/GCC's endpoint face
identity. The interior matrix can be nonzero while its double
divergence is supported at the endpoints. This is exactly why continuity
of the full matrix is stronger than, and compatible with, continuity
of the canonical current equation.

## 9. Consequence for PMC and the unresolved native obligation

PMC supplies uniformly admissible duals Phi and Phi_e with
||Phi_e-Phi||_infty<=C e on the declared enlarged patch. Therefore M4
proves, for every fixed smooth compact graph matrix test,

    |<M[Phi_e]-M[Phi],F>|<=C_F sqrt(e).                  (M26)

The source is the OWN source of each dual, with the same fixed C.
The statement also holds for the augmented phase/label graph. It
identifies a unique limit of PMC's full physical matrix, with all
ordinary and singular face contributions retained.

This does not identify that matrix with a pure original velocity
operator, transfer a merely measurable original coefficient row to a
changed source, or bound a changing native label derivative by a fixed
test norm. In particular it does not make the GCC signed interface
transfer small. The next native-specific problem is now sharper:
estimate the identified face current or its gauge-invariant signed
transfer using the SAME actual original birth and full-receiver
resources. The ambiguity of which admissible regularization defines
the canonical matrix has been removed under the stated hypotheses.
