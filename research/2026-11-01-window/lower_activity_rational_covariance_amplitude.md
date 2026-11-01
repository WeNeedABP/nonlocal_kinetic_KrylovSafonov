# Rational covariance changes have an additive mass entropy cost

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: proved observation-family calculation; independent audit
requested. It does not estimate the spatial transport commutator.

## RCA1. The observation and the exact covariance derivative

In velocity dimension d let

    p_A(u)=c_d det(A)^(-1/2)
                (1+u^T A^(-1)u)^(-(d+3)/2),  A>0,
    p_hat_A(xi)=(1+sqrt(xi^T A xi)) exp(-sqrt(xi^T A xi)).

Thus A=R^2 I is the repository's rational p_R. Fix any two finite
nonnegative latent measures mu,nu, possibly already subjected to other
common observations independent of A. Convolve only their velocity
coordinate by p_A and call the results m_A,n_A. An arbitrary spatial
label, including exact position, may remain. Let N=mass(nu).

For a symmetric covariance tangent H, differentiation of the multiplier
gives

    partial_H p_A=L_(A,H) p_A,
    L_(A,H)=(1/2) H:D_v^2 (I+|A^(1/2)D_v|)^(-1).   (RCA1)

This operator is symmetric and translation invariant. It need not be
a Markov generator for a general H>=0; no such sign is used below.

Let q_A be the probability density with Fourier multiplier
(1+sqrt(xi^T A xi))^(-1). It has the Poisson-mixture representation

    q_A(u)=integral_0^infinity exp(-a) P_a^A(u) da,

where P_a^A is the anisotropic Poisson density. Away from zero the
signed jump kernel of L_(A,H) is (1/2)H:D^2 q_A. After normalizing
u=A^(1/2)z and writing H'=A^(-1/2) H A^(-1/2), it obeys

    |j_(A,H)(A^(1/2)z)| det(A)^(1/2)
       <=C_d ||H'|| min(|z|^(-d-1),|z|^(-d-3)).     (RCA2)

Indeed |D^2 P_a(z)|<=C_d a(a^2+|z|^2)^(-(d+3)/2).
Integrating exp(-a) gives |z|^(-d-1) for |z|<=1 and
|z|^(-d-3) for |z|>=1. The even compensated jump integral with this
kernel represents RCA1: distributional differentiation agrees away
from zero, the multiplier has growth at most order one, so there is
no second-order delta derivative, and annihilation of constants fixes
the remaining delta term. Equivalently one can integrate twice by
parts outside a small ball; the second-difference boundary error tends
to zero since its size is O(radius).

## RCA2. Uniform relative tests and the entropy derivative

Let psi(r)=(1+r)log(1+r)-r and

    F(A)=integral m_A psi(n_A/m_A).

For the actual capped pair nu<=K mu this is finite. At every fixed A,
the common rational observation gives, in normalized velocity
coordinates, bounded first and second derivatives of log m_A and
log n_A. Consequently ell=log(1+n_A/m_A) satisfies

    ||D_z^2 ell||<=C_d,
    |ell(v+A^(1/2)z)-ell(v)|
                           <=2(d+3)log(1+|z|).      (RCA3)

The shift estimate follows from the pointwise moderation of p_A;
it is uniform in the ratio cap and in the latent measures. Symmetric
Taylor expansion for |z|<=1 and the second bound outside that ball,
together with RCA2, imply

    ||L_(A,H) ell||_infinity<=C_d ||H'||.            (RCA4)

Direct differentiation of p_A also gives

    |partial_H m_A|<=C_d ||H'|| m_A.                (RCA5)

The perspective derivative, symmetry of L_(A,H), and
|log(1+r)-r|<=r now yield

    partial_H F
      =integral n_A L_(A,H)log(1+r)
        +integral (partial_H m_A)[log(1+r)-r],
    |partial_H F|<=C_d N ||A^(-1/2)H A^(-1/2)||.   (RCA6)

For a literal differentiation proof first use positive spatial blur,
bounded ratios and compact cutoffs. RCA2--5 give the displayed
integrable bounds, independently of those cutoffs. Passing them and
then the spatial blur removes no spatial derivative from a current:
this is only a value derivative with respect to A. Alternatively
disintegrate over the exact spatial label and integrate the same
one-velocity calculation. Zero recent mass contributes zero.

## RCA3. Additive comparison for arbitrary anisotropic covariance

For any A_0,A_1>0 join them by

    A_t=A_0^(1/2) exp(t L) A_0^(1/2),
    L=log(A_0^(-1/2) A_1 A_0^(-1/2)),  0<=t<=1.

The symmetric normalized tangent A_t^(-1/2) A'_t A_t^(-1/2)
has the same eigenvalues as L, hence has norm ||L||. Integrating RCA6
proves the cap-independent additive comparison

    |F(A_1)-F(A_0)|
      <=C_d N ||log(A_0^(-1/2) A_1 A_0^(-1/2))||.  (RCA7)

In particular A_0<=A_1<=kappa A_0 gives an error at most
C_d N log kappa. There is no multiplier on the potentially divergent
entropy. The statement concerns the rational Student family, not the
Gaussian family of GLA/CLA; it does not contradict their sharpness
examples. The actual finite cap is sufficient for every assertion here.

The same calculation covers CNP's normalized near-log powers. For
p=1+b in (1,2) let

    phi_p(r)=((1+r)^p-p(1+r)+p-1)/b,
    F_p(A)=integral m_A phi_p(n_A/m_A).

Here phi'_p(r)=p[(1+r)^b-1]/b and
phi''_p(r)=p(1+r)^(b-1). On r<=K, the first test has normalized
second derivatives bounded by C_d p(1+K)^b and shift differences
bounded by C_d p(1+K)^b log(1+|z|): write it as a function of
log(1+r), whose derivative is p(1+r)^b. Its old perspective
derivative has absolute value

    r phi'_p(r)-phi_p(r)
       =integral_0^r u phi''_p(u)du
       <=p r(1+K)^b.

Thus RCA6--7 give

    |F_p(A_1)-F_p(A_0)|
       <=C_d p(1+K)^b N
          ||log(A_0^(-1/2) A_1 A_0^(-1/2))||.       (RCA7a)

In the capped near-log regime b log(1+K)<=c_*, this is again an
additive mass bound with constant depending only on d,c_*. There is
no 1/b factor in this derivative estimate.

## RCA4. Isotropic scaling has an additional Markov sign

For A=R^2 I,

    partial_R p_R=L_R p_R,
    L_R=R Delta_v (I+R|D_v|)^(-1).

Its jump density is nonnegative and equals

    j_R(w)=c_d integral_0^infinity a exp(-a)
       [|w|^(-d-1)-(R^2 a^2+|w|^2)^(-(d+1)/2)] da. (RCA8)

To verify it, write L_R=-|D|+(1/R)(I-(I+R|D|)^(-1)).
The Poisson/Cauchy jump density minus q_(R^2 I)/R is exactly RCA8.
It is comparable to |w|^(-d-1) below R and to
R^2 |w|^(-d-3) above R. Hence this is a genuine even Levy generator.
The integrated generators give a common inhomogeneous convolution
Markov evolution as R increases, so data processing supplies

    0<=F(R_0^2 I)-F(R_1^2 I)
                         <=C_d N log(R_1/R_0), R_1>=R_0. (RCA9)

The factor two from log(A_1/A_0) is included in C_d. No corresponding
Markov sign for an arbitrary anisotropic tangent is asserted.

## RCA5. Placement and limitation

The same calculation applies to a Student observation on all phase
coordinates, with the ambient dimension replacing d, or to any fixed
linear subspace. A full-phase Student family whose spatial scale tends
to zero and whose velocity covariance remains R^2 I has the correct
velocity Student marginal in the limit (Student degrees of freedom
three is preserved by marginalization).

This last statement is ONLY weak convergence of the noise law. It
does not identify an entropy limit for that degenerate full-phase
family: its spatial and velocity noise coordinates share a mixing
temperature. If latent position is a fixed atom, the observation
epsilon W_x reveals W_x exactly for every epsilon>0, and this can give
extra information about W_v. Thus vanishing spatial noise can retain
a scaled-noise label. The independent extra Gaussian of FCL avoids
this problem; the full-phase Student family is not substituted for it.

RCA7 can pay comparable-shape rational observation entropy faces by
an additive mass term. It does not identify different coefficient
potentials on different covariance faces. Repeating an additive mass
error over infinitely many logarithmic lag scales is not free.

Most importantly, the actual residual current remains

    -integral [T_R,r]m . grad_x log(1+r),
    T_R=-R^2 grad_v(I+R|D_v|)^(-1).

RCA4 controls the common velocity covariance generator, whereas this
current contains a spatial derivative. Its passage between a current
atom and a transported future heat direction retains the exact GHC
coefficient-one cancellation. No strict current estimate or removal
of the physical spatial blur follows from RCA7--9 alone.

## RCA6. Revealing a Gaussian-mixture temperature is not free

Student degree-three noise is a Gaussian scale mixture. Its mixing
temperature cannot simply be retained as an extra label while claiming
RCA7 for that labeled entropy. In one dimension take

    mu=(1-epsilon)delta_0+epsilon delta_a,  nu=delta_a.

The ratio cap is 1/epsilon. Unlabeled Student relative entropy is at
most C log(1+|a|)+C, uniformly for epsilon<=1/2, by the pointwise
polynomial shift moderation of the Student density. The corresponding
psi perspective differs from this ordinary relative entropy by a
bounded mass correction, so the same growth conclusion holds for it.

At fixed a, let epsilon tend to zero while the Gaussian temperature
is revealed. For every temperature the old observed measure converges
to the Gaussian centered at zero. Lower semicontinuity and Fatou give
a lower bound equal to the Gaussian mean-shift entropy averaged over
any fixed temperature interval of positive probability. That bound
is c a^2. Thus, for each sufficiently large a, epsilon can be chosen
small enough that the labeled entropy is at least c a^2/2. Its excess
over the unlabeled Student entropy is unbounded at fixed masses.

This is an observation-channel calibration, not an actual cohort law.
It prevents an unsupported temperature-label transfer of RCA7. The
future-only fixed-h zero-covariance limits of FCL/FFL remain valid;
they concern a different limiting operation.

## RCA7. A full-phase Student shear identity, with its singular limit retained

For a nonsingular Student observation on the full (x,v) space, let
R_A=(I+|A^(1/2)D|)^(-1), r=n/m and

    U=grad R_A n-r grad R_A m,
    I_ij=integral U_i partial_j log(1+r).

The matrix I is symmetric. For its first term this follows by
integrating partial_i R_A n against partial_j log(1+r) and commuting
mixed derivatives. For its second term use
r partial_j log(1+r)=partial_j[r-log(1+r)] and do the same. Positive
regularization and cutoffs justify these integrations whenever the
current is finite; at a fixed positive covariance the rational bounds
and finite noise second moment give the needed integrability.

The exact noise first-moment density is -A grad R_A f. Put
J=[[0,I],[0,0]], so J(x,v)=(v,0), and H=JA+AJ^T. The relative kinetic
transport current of this observation is therefore

    P_A=integral (A U)_v . grad_x log(1+r)
        =(1/2) H:I
        =-partial_H F(A).                           (RCA10)

The last identity is RCA1 integrated by parts. Thus this particular
Student current is a covariance SHEAR derivative of the entropy
itself. By RCA6,

    |P_A|<=C N ||A^(-1/2)(JA+AJ^T)A^(-1/2)||.       (RCA11)

For A=diag(epsilon^2 I,R^2 I), the norm is R/epsilon. This is not
a spatial-blur-uniform current estimate. Moreover RCA5's scaled-noise
label warning prevents identifying its entropy diagonal with FCL's
physical pair merely by weak convergence of the observation law.

On covariance space the shear vector field H(A)=JA+AJ^T has zero
Lebesgue divergence, since the congruence flow A->exp(tJ)A exp(tJ^T)
has determinant one on the symmetric-matrix space. Consequently an
integrated version of RCA10 has only its actual shear boundary fluxes,
without the radial normalization term of CCF. Their signs and their
relationship to the required future-clock observation are NOT paid
by this identity. It is an additional exact interface, not a completed
replacement rectangle.
