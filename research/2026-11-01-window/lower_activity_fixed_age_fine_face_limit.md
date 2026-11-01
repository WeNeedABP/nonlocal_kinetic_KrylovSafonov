# Fixed-age fine faces need no Gaussian amplitude loss

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: proved auxiliary limit, extending FCL to the coefficient
potentials used in PCH/OCL. It does not supply the missing rectangle.

## FFL1. A bounded vector perspective has the same fine limit

Fix a finite nonnegative measure mu on Euclidean phase space, and
signed measures f_i mu whose density vector f takes values in a fixed
compact set K. Let G_S be centered Gaussian convolution, allowing a
singular nonnegative covariance S. For a continuous function Phi on the
convex hull of K define

    V(S)=integral G_S mu(y)
        Phi((G_S(f_i mu)(y)/G_S mu(y))_i) dy.

The same definition uses measure disintegration if the convolved base
is singular. Then, as S tends to zero,

    V(S) -> integral Phi(f(x)) mu(dx).                 (FFL1)

No convexity of Phi is needed. To prove this, normalize mu to a
probability and couple X with Y_S=X+Z_S, where Z_S is the independent
Gaussian. The observed vector is E[f(X)|Y_S]. For any bounded uniformly
continuous vector phi,

    E|E[f(X)|Y_S]-f(X)|
      <=2 E|f(X)-phi(X)|+2 E|phi(Y_S)-phi(X)|.

Bounded uniformly continuous functions are dense in L1(mu). First
choose phi to make the first term small, then use Z_S->0 in probability.
Uniform continuity of Phi on its compact domain proves (FFL1).
The zero-mass case is immediate. This also proves convergence uniformly
over all sufficiently small covariance matrices, rather than only along
one specified matrix ray.

Consequently random S_ell->0 in probability satisfies E V(S_ell)->V(0)
when the fixed latent vector and base measure are independent of this
randomness. The compact-domain bound supplies domination. A finite
physical-time integral passes by dominated convergence whenever the
base masses have an integrable bound.

## FFL2. Application to the actual fixed-age physical pair

Fix cohort age h>0 and rational velocity observation p_R. Apply FFL1
AFTER this fixed observation, with the actual old base mu_R and the
bounded vector consisting of

    r=nu_(h,R)/mu_R,     0<=r<=C/h,
    B_i=(old coefficient numerator)_R/mu_R,
    C_i=(recent coefficient numerator)_R/mu_R.

The coefficients are bounded in the inherited finite-dimensional
coefficient realization; hence all listed densities lie in a compact
set at this fixed h. If a recent quotient A_i is needed, retain C_i=r A_i
as the basic variable. A perspective whose formula divides by r must
have a continuous extension on the corresponding bounded cone; the
specific quadratic recent potential has this extension because
|C_i|<=A_* r and r^p |A_i|^2<=A_*^2 r^p tends to zero at r=0.

FFL1 applies to the capped relative powers, the augmented normalized
near-log entropy, the convex old barriers with denominator bounded away
from zero, and the SIGNED or nonconvex old linear potentials

    Q_i=a integral r^p (C-B_i) dmu_R,  a=p-1.

Every fixed Gaussian amplitude c>0 therefore has the SAME limit as the
future Gaussian covariance vanishes. This applies equally to finitely
many fixed anisotropic shapes tending to zero. One does not need a
finite-covariance Gaussian KL or power comparison to identify these
fine endpoints.

For the future-only B clock on (s,s+ell], the physical weighted priors
and current bounded coefficient variables are independent of that
clock. Its kinetic Gram tends to zero in probability for either a fixed
bounded q cutoff or the scale cutoff Q0 ell^(2/sigma). These are exactly
the FCL1--2 hypotheses. A positive spatial base blur may first be
removed at each ell, or may tend to zero jointly in this entropy/value
limit. The fixed rational background is not changed with ell.

## FFL3. Terminal Doob corrections do not change this limit

The actual old Doob measure differs from the physical old measure by
0<=dmu<=C ell mu. The recent Doob measure is

    nu_D=exp(-ell/h)nu_h+beta_ell,
    0<=beta_ell<=C min(ell/h,1) mu.

Multiplying these same weights by any fixed bounded current coefficient
gives the corresponding dominated bounds for its signed numerator.
After ANY common observation, all component density changes, relative
to the original observed mu, are uniformly O_h(ell) at fixed h. In
particular attenuation contributes at most
(1-exp(-ell/h)) C/h<=C ell/h^2 to this relative bound; no uniform-in-h
O(ell+ell/h) estimate for that term is asserted.
The denominators remain bounded below by that same base. Uniform
continuity of a bounded vector perspective on the fixed compact cone
therefore makes its integrated change tend to zero, uniformly in the
spatial blur, Gaussian covariance, and future-clock value.

This covers coefficient numerators formed by weighting the same actual
current coefficient. It does not identify a different future-time
coefficient with that current coefficient, and does not assert a
uniform-in-h modulus. Such a replacement would need its own source or
coefficient argument.

Full-horizon labels can be used in the intermediate PRV/TSO energy
proof, but the present endpoint claim uses the future-only pair and its
actual common coarsening, as in FCL5. Triviality of a marginal Poisson
tail is not a substitute for this label convention.

## FFL4. Exact consequence and exact limitation for a rectangle

Suppose a VALID complete physical/auxiliary rectangle has, at each
fixed h and p, only finitely many fine endpoint terms V_j(c_j Sigma_ell),
with finite coefficients independent of ell. FFL1--3 identify their
limits with their respective physical rational potentials V_j(0).
Thus a bound V_j(0)<=C_j H_p(0) has exactly its stated coefficient;
there is no additional factor c_j^p, no Gaussian KL amplitude constant,
and no restriction such as sigma<sqrt(5)-1 arising from that comparison.
The scalar calibration in HAT is not needed for this limiting step.

This observation does NOT identify different coefficient potentials
Q_i with one another. It also does not make

    integral_(ell)^R [Q_i(Sigma_r)-Q_j(Sigma_(kappa r))] dr/r

telescope when i and j differ. Even if two fixed fine values have the
same limit, bare convergence supplies no integrability of their
difference against dr/r. Bounding a face by C a H_p/r before integrating
still leaves the exact logarithmic-lag debt described in OCL4.

The ordered limit h fixed, ell->0, followed by h->0 is legitimate for
the values proved here. No current derivative, signed time identity,
or integrated covariance-face term is passed to the limit by FFL alone.
The remaining task is a same-law rectangle whose signed faces either
cancel exactly, have a favorable sign, or admit an independently paid
integrable bound.
