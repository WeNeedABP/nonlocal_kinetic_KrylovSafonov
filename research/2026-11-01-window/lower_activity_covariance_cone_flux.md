# Old-coefficient flux on the full covariance cone

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: exact matrix identity and exact d=1 cone-shell bookkeeping.
The full-cone proposal avoids signed three-leg polarization, but its
scale normalization has an additional bulk/lateral-face balance. No
physical rectangle or strict current estimate is proved here.

## CCF1. The matrix divergence identity does hold

Use covariance parameter S with Gaussian covariance 2S, so the
directional derivative in a symmetric matrix E is E:D_z^2. Let the
finite measures n,m and every entry of g share this common heat flow.
Write r=n/m, H=n^p m^(1-p), a=p-1, B=g/m, and let L map the physical
velocity directions into the current phase coordinates. Hold L fixed
while taking covariance derivatives. Choose C I-B nonnegative and set

    Q(S)=a integral H L(C I-B)L^T dz.                (CCF1)

This is a positive semidefinite matrix field on the SPD cone. Let
div_S Q be the Euclidean divergence on the space of symmetric matrices,
using its Frobenius inner product. Then

    div_S Q
      =2 p a integral H div_z(L B L^T).grad_z log r
       -p a^2 integral H
                   [L(C I-B)L^T]:grad log r tensor grad log r. (CCF2)

For a proof choose any orthonormal basis E_k of symmetric matrices.
Apply the scalar OCL identity to the linear coefficient
<L B L^T,E_k> and the common generator E_k:D^2, then sum over k.
The identity

    sum_k (E_k)_(ij)(E_k)_(uv)
                 =(delta_iu delta_jv+delta_iv delta_ju)/2

contracts the coefficient-gradient term to the displayed divergence;
symmetry of LBL^T makes the two terms equal. Although individual E_k
can be indefinite, the derivative is a legitimate tangent derivative
inside the SPD cone and the common heat formulas follow by
differentiating the positive Gaussian there. This step does not assert
a positive semigroup in an indefinite direction.

Thus the physical old cross term is one HALF of div_S Q plus a
positive O(a^2) Fisher remainder. This is an exact alternative to the
signed finite-direction decomposition of OCL2--3.

## CCF2. Loewner intervals have favorable normals but do not tile

On the lower boundary of {A<=S<=B}, the outward normal is negative
semidefinite, and on its upper boundary it is positive semidefinite
(at smooth points; the same statement holds for the normal cones).
Consequently Q:n has the desired nonpositive/ nonnegative signs.

However adjacent intervals [A_r,A_(kappa r)] and
[A_(kappa r),A_(kappa^2 r)] intersect only at the matrix A_(kappa r).
Their codimension-one flux boundaries do not coincide. There is no
telescoping of those complete faces merely from the equality of the
two named endpoint matrices. A nested family of cone balls repairs
this particular geometry, as below.

## CCF3. Exact kinetic cone scaling in d=1

Work in a shear in which the physical direction is vertical. Write
S=[[x,z],[z,y]], with x,y>0 and z^2<xy. Put

    beta=2/sigma,
    D_r=diag(r^(1+1/sigma),r^(1/sigma)),
    phi(S)=x^(1/(beta+2))+y^(1/beta),
    Omega_r={S positive definite: phi(S)<r}.

Then phi(D_r S D_r)=r phi(S). The three covariance coordinates have
degrees beta+2, beta+1, beta, so Lebesgue covariance-space volume has
degree

    nu=3+6/sigma=3 beta+3.

The radial level normal grad_S phi is positive semidefinite. The
lateral PSD-cone normal is negative semidefinite. Hence all lower and
lateral boundary fluxes of Q are favorable before any normalization.

In d=1, Q=q(S) E_vv with q>=0 and div_S Q=partial_y q. Its radial flux

    F_q(r)=integral_(phi=r,S>0) q(S) n_y(S) dS

has homogeneous degree nu-beta when q is invariant under the kinetic
dilation. Set m_*=nu-beta=3+4/sigma>0. The factor follows either from
the change of variables in the divergence theorem or from the general
surface-vector rule: the y component of normal times surface measure
scales as det(Dilation)/r^beta.

This is the precise normalization mismatch: a bounded homogeneous
potential has F_q(r) proportional to r^m_*, not a scale-invariant flux.

## CCF4. Removing the surface scaling creates an exact positive bulk

Let epsilon<phi<R and use the radial weight w(S)=phi(S)^(-m_*).
For smooth q, first on regular exhaustions and then when the displayed
integrals converge, the weighted divergence theorem gives

    integral_(Omega_R minus Omega_epsilon) w partial_y q dS
      =R^(-m_*) F_q(R)-epsilon^(-m_*) F_q(epsilon)
       -L_q(epsilon,R)
       +m_* integral_epsilon^R r^(-m_*-1) F_q(r) dr. (CCF3)

Here

    L_q=-integral_(lateral PSD boundary) w q n_y dS >=0.

The last term is POSITIVE because
partial_y w=-m_* phi^(-m_*-1) partial_y phi<=0. Its coarea expression
uses partial_y phi/|grad phi|=n_y on a radial level. Thus the weight
which makes the radial endpoint flux scale-invariant creates a
logarithmic-lag bulk term with coefficient m_*.

For a constant q, the left side is zero and the two normalized radial
fluxes are equal. Consequently the lateral term cancels the positive
bulk EXACTLY. Dropping the favorable lateral flux discards this
cancellation and introduces even a spurious constant-mass logarithm.
Any use of the weighted cone must therefore retain that lateral face
or supply a separate argument replacing it.

The lateral face has rank-one Gaussian covariance. At a fixed positive
lag its coefficient potential is not identified with the full-rank
kinetic potential by FFL's fine-limit theorem. Keeping this face has
removed the old signed-leg issue, but has introduced a genuine
singular-covariance face comparison.

## CCF5. Positivity plus a common fine limit cannot alone pay the bulk

This is a geometric calibration, not a construction of an actual heat
coefficient. Choose a nonnegative smooth angular function psi supported
strictly inside the PSD cone, invariant under the kinetic dilation,
and not identically zero. Let q(S)=chi(phi(S)) psi(S), where chi is
supported in (2 epsilon,R/2) and equals one over most intervening
logarithmic scales. Then q is bounded, has zero fine limit, vanishes
on the lateral face and on both radial endpoint faces, but (CCF3) gives

    integral w partial_y q dS
          =m_* c_psi integral chi(r) dr/r >0,
    c_psi=F_psi(1)>0.

This can grow like log(R/epsilon). Each member of the family has the
same zero covariance limit. Thus neither matrix positivity nor mere
convergence of all fine faces supplies a uniform bound for this bulk.
The actual common-heat structure of q would have to be used to rule
out this behavior or to compare its lateral and radial fluxes.

## CCF6. The remaining mathematical obligation

CCF2 is valid algebra. Nested kinetic cone balls genuinely make shared
radial boundaries coincide and avoid the negative middle coefficient
of three-leg polarization. They do not yet provide the HPR logarithmic
telescope. Normalizing the covariance volume to the physical kinetic
scale leaves the exact CCF3 bulk/lateral pair.

A complete route must connect this pair, for the SAME actual observed
old coefficient and cohort, to an absorbed Fisher term, a favorable
entropy decrement, or an exact finite-face cancellation. It must also
place the cone average inside the actual physical nonlocal/clock
balance; introducing arbitrary Gaussian covariance parameters alone
does not identify that balance. FFL removes a Gaussian amplitude loss
at a legitimate finite fine endpoint, but does not settle either of
these two obligations.
