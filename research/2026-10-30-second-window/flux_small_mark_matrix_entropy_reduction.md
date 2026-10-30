# A finite-matrix small-mark reduction with absorbable entropy remainder

Date: 2026-10-30. Author: /root/fractional_flux.
Status: elementary observed-operator identity and entropy estimates;
independent reconstruction requested. This does not replace the actual
observed transport current by the displayed velocity.

Write sigma=2s in (0,2). The construction works in every dimension and
for actual history-dependent old/recent conditional rows. It is useful
because the retained diffusion coefficient is a finite-dimensional
posterior matrix, while its signed error can be absorbed by age damping.

## SMR1. One common observation and one actual small-mark matrix

Let mu be a finite old phase measure and nu a finite positive cohort.
They may first pass through any common nonnegative observation in the
base variables. Convolve in velocity with the SAME isotropic IMO kernel

    p_R(y)=c_(d,3) R^3/(R^2+|y|^2)^((d+3)/2),

and write m_R,n_R for the observed phase measures. The proof also works
with any positive smooth scaled kernel whose derivatives through order
four are bounded by C_j R^(-j)p_R and whose shifts by |w|<=R have a
uniform relative bound.

At each latent history the actual even row satisfies
lambda<=k(w)<=Lambda. In the GMS setting this condition is retained
only on |w|<=R0, and both rows are zero outside that fixed ball.
Choose 0<delta<=1 and delta R<=R0 in that setting. Define the latent
symmetric matrix

    A0= (1/2)int_(|w|<=delta R) w tensor w k(w)
                                           |w|^(-d-sigma)dw.   (SMR1)

Let S_R denote the common observation. Define the two posterior matrices
by

    A_m m_R=S_R(A0 mu),        A_n n_R=S_R(A0 nu).              (SMR2)

If the cohort has a different conditional history law, its conditional
matrix need not equal the old matrix. When both populations are carried
by one latent actual law, A0 is the SAME latent matrix before the two
weightings. No whole-row equality after observation is asserted.

Writing omega_d=|S^(d-1)|, each nonzero observed fiber obeys

    [lambda omega_d/(2d(2-sigma))](delta R)^(2-sigma) I
      <=A_m,A_n
      <=[Lambda omega_d/(2d(2-sigma))](delta R)^(2-sigma) I.    (SMR3)

## SMR2. Exact local diffusion plus pointwise dominated error

Let L_small^* be the actual forward contribution from |w|<=delta R.
Then, as distributions in velocity and as measures over the retained
base,

    S_R(L_small^* mu)=partial_ij(A_m,ij m_R)+F_m,
    S_R(L_small^* nu)=partial_ij(A_n,ij n_R)+F_n,              (SMR4)

where the signed errors have zero velocity mass at each retained base
and satisfy

    |F_m|<=epsilon_delta R^(-sigma)m_R,
    |F_n|<=epsilon_delta R^(-sigma)n_R,
    epsilon_delta=C_(d,sigma,Lambda)delta^(4-sigma).           (SMR5)

This is an identity for the forward measures, not just an entropy test.
To prove it, put z=y-v and use increment evenness:

    L_small p_R(z)
      =(1/2)int_(|w|<=delta R)
         k(w)[p_R(z+w)+p_R(z-w)-2p_R(z)]nu_sigma(dw).

Taylor's formula with integral remainder gives

    |p_R(z+w)+p_R(z-w)-2p_R(z)
                          -w_i w_j partial_ij p_R(z)|
         <=C |w|^4 R^(-4)p_R(z).                             (SMR6)

The fourth derivatives have the required relative bound by direct
differentiation of the rational kernel, and |w|<=R pays their shifted
values. Integrating |w|^4 against nu_sigma gives
C(delta R)^(4-sigma), proving (SMR5). Observation and differentiation
commute, so the quadratic Taylor term is exactly (SMR2)--(SMR4).
Each centered difference and each second derivative has integral zero,
which proves the fiberwise zero mass. Absolute domination justifies the
integrations without assuming a raw velocity density.

## SMR3. The signed remainder costs entropy, not the inverse-age cap

At a finite common regularization, let r=n_R/m_R and let Phi be a
smooth convex entropy. The error's contribution to its perspective is

    E_F=int [Phi'(r)F_n+(Phi(r)-r Phi'(r))F_m].                (SMR7)

For OCE's smooth truncated logarithm, Phi(0)=0 and
Phi''(r)=psi'(log(r/A))/r on r>A, with bounded psi'.
Consequently

    0<=r Phi'(r)-Phi(r)<=C r,
    r Phi'(r)<=Phi(r)+C r.

Writing H=int m_R Phi(r) and L=int n_R, (SMR5) therefore gives

    |E_F|<=epsilon_delta R^(-sigma)[H+C L].                   (SMR8)

There is NO separate log(1/h) or inverse-age factor. In particular,
the crude bound by the cap times a logarithm is unnecessary here.

For the power perspective Phi(r)=r^p, p>1, its corresponding bound is

    |E_F|<=(2p-1)epsilon_delta R^(-sigma) H_p,
    H_p=int m_R r^p.                                        (SMR9)

The two coefficients are exactly p and p-1. This estimate retains the
signed forward errors; it does not incorrectly treat them as positive
birth measures.

## SMR4. The remaining marks keep a positive nonlocal operator

For |w|>delta R, the observed forward operators have their exact positive
posterior rows q_m,q_n. They are even and satisfy the stable upper bound.
Write their entropy contribution as a nonpositive common-q_m Bregman
dissipation plus

    int n_R (L_(q_n,tail)-L_(q_m,tail))Phi'(r).                 (SMR10)

For the smooth logarithmic entropy, OCE's relative derivative and shift
bounds give

    Tail_entropy<=C R^(-sigma)L.                             (SMR11)

This constant can be chosen independent of delta in (0,1]. Indeed the
part delta R<|w|<=R is bounded by C|w|^2/R^2, whose stable integral is
at most C R^(-sigma) because sigma<2. The part |w|>R is bounded by
C log(2+|w|/R), again integrable at the stated scale. GMS's upper cutoff
can only reduce these estimates.

For powers p=1+theta with theta sufficiently small, the corresponding
OCE power calculation gives an O(theta R^(-sigma)H_p) upper bound; the
root note supplies its exact uniform range and constants. No power
estimate is required to justify SMR1--9.

## SMR5. Absorption at the natural age scale

For an actual recent cohort, RAD supplies numerator damping -H/h for
the smooth truncated entropy and -p H_p/h for the power entropy, apart
from its explicitly retained birth source. Set R(h)=h^(1/sigma).
Then R^(-sigma)=1/h. Choose delta>0 once and for all, sufficiently small
that epsilon_delta is below a fixed fraction of the damping coefficient.
Equation (SMR8) or (SMR9) absorbs the entropy-dependent remainder into
that damping; its remaining mass term has an admissible C/h budget.

The local diffusion is still genuinely positive, with coefficient size

    delta^(2-sigma) h^((2-sigma)/sigma),

and a finite number d(d+1)/2 of posterior entries. The choice of delta
is fixed and does not change with h, observation widths, or the cohort
cap. The whole actual tail operator and all physical-time/birth terms
remain in the equation.

## SMR6. The transport and potential obligations remain explicit

The exact observed currents are

    J_R=S_R(V mu),        K_R=S_R(V nu).

For the isotropic IMO kernel, CEP's Stein identity gives

    J_R=y m_R+R^2 grad_y m_C,
    K_R=y n_R+R^2 grad_y n_C,                       (SMR12)

where C_R is the Cauchy kernel at the SAME scale and
m_C=C_R*mu, n_C=C_R*nu after the same base observation.
Therefore the current includes an explicit cross spatial/velocity
derivative. It is not the standard kinetic current y m_R.

The finite matrix A0 in (SMR1) is bounded at its displayed scale and
could enter a finite-dimensional posterior potential. But a complete
use of the local HZS method would still have to control (SMR12) on the
SAME observation, retain the tail operator, and verify that every
auxiliary-amplitude derivative is paid. The reduction alone does not
supply those facts. In particular it does not license subtracting an
arbitrary backward Gaussian from the original stable operator.

This note isolates a legitimate finite-matrix part and an absorbable
error. It proves no spatial source trace, no unblurred transport bound,
and no unrestricted Holder estimate.

Dependencies: IMO's rational observation; OCE's exact observed rows and
common-row entropy decomposition; RAD's age equation; CEP's explicit
Stein current. The Taylor/remainder/absorption calculations are given here.
