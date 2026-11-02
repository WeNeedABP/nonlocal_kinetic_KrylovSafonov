# Product Student scores pay finite-band future-remainder errors

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: exact companion to PSG/RFS; independent audit requested. This
is an alternative observation family, not a silent replacement of
FCL/PBC's original Gaussian-space family. The critical entropy
coefficient and spatial-current obligation remain unchanged.

## PSR1. A bounded-score version of the Fisher mixture estimate

Use PSG's independent product Student background with
D=diag(S^2 I,R^2 I). Let mu,nu,beta be finite positive latent measures,
with masses M,N,B and 0<=beta<=K mu. Apply this same background and
any additional common Gaussian observation to all three, giving m,n,b.
Put rho0=m+n and rho1=m+n+b. For the relative Fisher matrices define
DeltaJ=J(rho1||m)-J(rho0||m).

Every positive population obtained by this common observation has
|D^(1/2)grad log density|<=C_d. Therefore, for A_e=e^T D^(-1)e,

    J_e(m||rho0)<=C_d M A_e,
    J_e(b||m)<=C_d B A_e<=C_d K M A_e.              (PSR1)

No entropy bound or ratio cap for nu is needed for these estimates.
The exact numerator-mixture identity from RFS is

    DeltaJ_e=J_e(b||m)
       -int rho0 b/(rho0+b)
                  |e.grad log(rho0/b)|^2.

Since b<=K m, its nonnegative second term is at most
2K J_e(m||rho0)+2J_e(b||m). Hence, as quadratic forms,

    -C_d K M D^(-1)<=DeltaJ<=C_d K M D^(-1).        (PSR2)

Polarization gives the corresponding bilinear bound. In contrast to
the Gaussian-posterior RFS estimate, even the old reverse-Fisher bound
here needs no N term. Individual Fisher matrices are finite whenever
M,N are finite, because the relative scores are bounded.

## PSR2. Gaussian transport correction needs only the first clock moment

Let Sigma=tau sum q L_a L_a^T be the future Gaussian Gram, with
L_a=(-a theta,theta), 0<a<ell. The Gaussian transport correction is
Q_G=-(1/2)(B_kin Sigma+Sigma B_kin^T):J. Contracting PSR2 gives

    |Delta Q_G|
       <=C_d K M tau sum q [a/S^2+1/(SR)].         (PSR3)

For example, the xx block of the covariance tangent is the symmetric
cross block 2 Sigma_xv, and the xv/vx blocks are Sigma_vv. Whiten
these blocks by D to obtain exactly the two displayed terms. There
is no inverse random covariance and no assumption that any clock
point has occurred.

For intensity c da dq/q^(1+alpha), alpha=sigma/2, cutoff
Q=Q0 ell^(2/sigma), and the natural spatial background
S=ell^(1+1/sigma), Campbell expectation gives

    E|Delta Q_G|
       <=C K M Q^(1-alpha)[ell^2/S^2+ell/(SR)]
       <=(C K M/ell)[1+ell^(1/sigma)/R].            (PSR4)

Every finite q subband has the same upper bound, because only a
nonnegative first-q sum was used. In particular the empty finite
clock is harmless. The same estimate holds for a finite angular
mixture, with its total mass in the constant; full-dimensional
angular nondegeneracy is not needed for this particular bound.

## PSR3. Both heat-loss perturbations have the same finite-band payment

For an additional Gaussian covariance q e e^T, integrate the Fisher
difference along its covariance interpolation. The common added
Gaussian leaves all background score bounds unchanged, so PSR2 gives

    |L_q^e(m,n+b)-L_q^e(m,n)|
                        <=C K M q e^T D^(-1)e.    (PSR5)

The actual capped application has finite entropies, and the bounded
scores justify its de Bruijn identity directly. For e=L_0 or L_ell,
integration over 0<q<=Q yields, respectively,

    C K M Q^(1-alpha)/R^2,
    C K M Q^(1-alpha)[ell^2/S^2+1/R^2].

With the same natural S and Q these are bounded by

    (C K M/ell)[1+ell^(2/sigma)/R^2].              (PSR6)

Again this holds uniformly for every finite subband, without inverse
Gram estimates. The outer remainder beta may depend measurably on
the outer q or retained clock; it is held fixed during each common
Gaussian interpolation. The same old density is required throughout.

## PSR4. Actual bounded future values and the limit scope

For the actual future-only terminal-Doob pair use the common old
prior and attenuated current recent prior as the base. Its positive
future-birth addition obeys beta<=K_ell mu, with
K_ell<=C min(ell/h,1), while M<=2. PSR4 and PSR6 are therefore
O_R(1/h) uniformly in finite revealed bands, for bounded ell. Comparing
two such positive remainders uses their common base and the triangle
inequality. The independent-prior GHC identity then yields the same
approximate Doob cancellation as RFS16, now for this product-Student
background. This pays observation-response terms only; the bare
incoming-prior Bregman is still paid by PRV and the state terms by TSO.

At any fixed S,R>0 the spatial score is bounded by C/S. The physical
current convergence argument of PBC therefore becomes simpler:
physical mean-velocity differences have the same second-moment bound,
the score is uniformly bounded, and the observed densities are
uniformly bounded and tight. Holder gives current uniform
integrability and vanishing tails. L1 convergence of the conditional
densities, their derivatives and physical fluxes then passes the
current products as the finite bands exhaust the full clock.

If auxiliary positive Gaussian bases epsilon,delta are used to start
from the already written finite-band formulas, they can both be
removed at this fixed S,R. The Student kernels supply all derivative
and score bounds uniformly in those Gaussian bases. The static delta
velocity-Gaussian commutator costs at most C delta N/(SR), so it
vanishes. PSR4--6 already give uniform finite-band error bounds and
do not need a temporary inverse-Gram device. The finite-band moving-
label chain rule remains the actual FWC one, including its deletion
Jensen term and its good-lag qualification.

The product observation's entropy diagonal as S->0, ell->0 with
fixed R,h is PSG3/FCL's independent approximate-identity limit.
This does not prove current convergence in that final limit: the
spatial score bound C/S diverges there. Nor does it turn the assembled
coefficient one into a strict coefficient. In any calculation varying
ell, the observation background and cutoff must be held fixed during
the derivative or their explicit parameter derivatives retained.

## PSR5. Fixed-cutoff corollary for every stable order

Let c1=int q nu_B(dq)<infinity for ONE FIXED upper-q selected clock.
With S=ell^(3/2), the same first-moment calculations give

    E|Delta Q_G|
       <=C K M tau c1[ell^2/S^2+ell/(SR)]
       <=(C K M tau c1/ell)[1+sqrt(ell)/R],

and, for current or terminal heat directions,

    integral |Delta L_q|nu_B(dq)
       <=C K M c1[ell^2/S^2+1/R^2]
       <=(C K M c1/ell)[1+ell/R^2].                (PSR7)

These estimates hold uniformly for every finite subband of that
fixed clock and do not have RFS's fixed-cutoff inverse-Gram threshold
at sigma=1. They use the additional independent spatial Student
background, so they do not contradict or strengthen the original
zero-spatial-base inverse-Gram statement. With K=K_ell<=C min(ell/h,1)
the error is again O(1/h) for all stable orders.

The corresponding Gaussian amplitude edge is PSG4. The spatial noise
S=ell^(3/2) still vanishes, so its entropy diagonal remains valid.
This fixed-clock variant avoids choosing a q cutoff from the lag;
one may select good lag slices of the same finite-band exhaustion.
It still does not pay the rational spatial current as ell tends to
zero, and any derivative in which S itself varies must retain that
observation-parameter contribution.
