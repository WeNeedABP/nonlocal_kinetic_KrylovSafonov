# Exact positive jump-segment flux and its observed coefficient potential

Date: 2026-11-09 UTC. Author: /root.
Abbreviation: JSF. Status: **new auxiliary representation and bounds; independent audit requested.**
The unrestricted target remains unresolved. No uniform kinetic Krylov estimate or local diffusion realization is inferred.

## 1. Purpose and exact prior interfaces

The forward density is kept unchanged. This differs from replacing a backward unknown by a fractional potential, whose principal transport commutator was computed in FPT:

- FPT, research/legacy-root/notes/2026-10-25c/fractional_potential_transport_commutator_20261025c.md, blob 06c02f6c45b7c0cd3fc7e674243c5ff4596d70cc.
- KJN, research/2026-11-05-native-overlap/notes/krylov_jump_actual_forward_null_telescope_obstruction.md, blob 0bc93e4f9a16932038df04ae60c83b05b8ee289b.

Both complete sources were read. KJN has a later independent audit in its original window; its frozen source header still requests one. This note reconstructs the algebra it uses and does not rely on a new external theorem.

The natural truncated covariance in KJN averages w tensor w at the incoming state. The tensor below instead spreads that contribution over the actual segment from the incoming to the receiving velocity. It is exactly the second-divergence flux of the original forward core operator. Its stronger invariance under scalar forward-null perturbations is useful, but a scale-integrated estimate is still missing.

## 2. A finite positive matrix-valued measure on the same phase space

Fix d>=1, 0<sigma<2, R>0, and let
nu(dw)=|w|^(-d-sigma)dw.
At one fixed time, let mu be any nonzero finite positive measure on phase space z=(x,v). No density is assumed. Let k(z,w) be Borel, increment-even in w, and satisfy lambda<=k<=Lambda.

Define the original small-jump operator on smooth compact phase tests by

    L_(<=R) phi(x,v)
       =int_(|w|<=R) [phi(x,v+w)-phi(x,v)
                         -w.grad_v phi(x,v)] k(x,v,w)nu(dw).   (JSF1)

The linear term cancels on symmetric cutoffs, so this is the original even-row principal-value core. Its Taylor remainder is absolutely integrable. Define the positive semidefinite matrix-valued finite measure J_R by

    int F(z):dJ_R(z)
       =int mu(dx,dv) int_(|w|<=R) int_0^1
          (1-theta) [w tensor w]:F(x,v+theta w)
                       k(x,v,w)dtheta nu(dw)                 (JSF2)

for continuous compact matrix tests, and by positive extension for nonnegative quadratic-form tests. Then

    L_(<=R)^* mu = sum_(i,j) partial_(v_i v_j) (J_R)_(ij)       (JSF3)

as distributions. Indeed Taylor's integral remainder for phi(v+w) is exactly the inner theta integral in JSF2. No derivative of k or mu is taken. In particular a kinetic forward equation becomes

    partial_t mu + v.grad_x mu
       =div_v div_v J_R + L_(>R)^* mu,                        (JSF4)

with its SAME unknown and SAME transport. The full large-jump remainder is retained; its total variation is at most

    2 Lambda |S^(d-1)| R^(-sigma) mu(phase)/sigma

at each time. For sigma>=1 the large part can be written without a linear compensation because it is finite-rate and even. This is a distributional representation, not a substitution of a different stochastic law.

Write

    c_(d,sigma)=|S^(d-1)|/[2d(2-sigma)].

Then

    lambda c_(d,sigma) R^(2-sigma) mu(phase) I
      <= int dJ_R
      <= Lambda c_(d,sigma) R^(2-sigma) mu(phase) I,            (JSF5)

in quadratic-form order. The tensor measure is nondecreasing in R in that order. These facts follow directly from the positive definition, the angular integral of w tensor w, and int_0^1(1-theta)dtheta=1/2.

## 3. Scalar full-tail potential above order one

In d=1 with 1<sigma<2, the limit R=infinity can also be interpreted as a locally finite positive measure in velocity. Disintegrate mu over its position marginal and write its conditional velocity measure as mu_x. For a.e. x relative to that marginal, the full tensor has velocity density

    J_infinity(x,v)
      =int mu_x(du) |v-u|^(1-sigma)
          int_0^1 (1-theta)theta^(sigma-2)
              k(x,u,(v-u)/theta)dtheta.                       (JSF6)

The diagonal v=u is interpreted through the locally integrable kernel, not assigned a finite pointwise value at an atom. The theta integral of its weight is 1/[sigma(sigma-1)]. Hence

    lambda/[sigma(sigma-1)] int |v-u|^(1-sigma)mu_x(du)
      <= J_infinity(x,v)
      <= Lambda/[sigma(sigma-1)] int |v-u|^(1-sigma)mu_x(du).   (JSF7)

Local velocity integrability follows because the kernel has an integrable singularity of exponent sigma-1<1 and decays at infinity. The bound is uniform after integrating over any fixed compact velocity interval and the finite position marginal. Thus monotone convergence in JSF2 proves

    L^*mu = partial_v^2 J_infinity                              (JSF8)

against compact smooth phase tests, retaining the full tail. Equivalently, the Taylor remainder is integrable in expectation after the even row pairing; the first velocity moment of the large mark measure is finite when sigma>1.

There is no fractional-potential transport commutator in JSF8 because the unknown remains mu. However J_infinity need not be absolutely continuous with respect to mu itself. If mu is singular in velocity, J_infinity has a spread velocity density relative to the position marginal. Even for a positive density mu, the quotient J_infinity/mu need not have structural upper or lower bounds.

For example, take a constant row and a Gaussian velocity density of width epsilon. At v=0, the quotient is a positive constant times epsilon^(2-sigma), which tends to zero. At large |v|, J_infinity decays polynomially while the Gaussian density decays exponentially, so the quotient is unbounded. Thus the local uniformly elliptic kinetic theorem cannot be applied to JSF8 by declaring J_infinity/mu to be a structural diffusion coefficient.

For sigma<=1, the positive full-segment theta integral diverges at zero. The finite-core representation JSF1--5 remains valid. No positive full-tail tensor is asserted in that range.

## 4. Gaussian observation: a general translation-perspective lemma

Let Sigma be a positive definite matrix on the full phase space and let g_Sigma be the centered Gaussian with covariance 2 Sigma. Set

    P=mu*g_Sigma>0,       H_p(P)=int P^p,       1<p<2.

Gaussian convolution gives the exact semiconvexity inequality

    D^2 log P >= -(1/2)Sigma^(-1).                            (JSF9)

One can verify it by differentiating the Gaussian mixture: the Hessian is -(1/2)Sigma^(-1) plus a positive posterior covariance. The finite measure need not have moments, since Gaussian damping makes the pointwise tilted moments finite. Also P is bounded and integrable, so H_p(P)<infinity.

For every phase translation a,

    int P(z-a)^2 P(z)^(p-2) dz
       <=exp[(2-p)/(2p) a^T Sigma^(-1)a] H_p(P).               (JSF10)

Here is a direct proof. Put beta=2-p. After z-a=u the integrand is
P(u)^p exp{beta[log P(u)-log P(u+a)]}.
By JSF9,

    log P(u)-log P(u+a)
       <= -a.grad log P(u)+(1/4)a^T Sigma^(-1)a.

Apply JSF9 again with displacement b=-beta a/p to obtain

    P(u)^p exp[-beta a.grad log P(u)]
       <=exp[(beta^2/(4p))a^T Sigma^(-1)a] P(u+b)^p.

Integration yields the coefficient
beta/4+beta^2/(4p)=beta/(2p), as claimed. This proof avoids an unproved pointwise ratio bound for a Gaussian mixture.

## 5. The observed exact tensor is coercive and has a bounded perspective

Let Q_R=J_R*g_Sigma, a positive semidefinite matrix at each phase point. Define the dimensionless geometric parameter

    M=R^2 ||(Sigma^(-1))_(vv)||_op.

The same original coefficient bounds give

    Q_R(z) >= lambda c_(d,sigma) exp(-M/4)
                          R^(2-sigma) P(z) I.                 (JSF11)

To verify this, use k>=lambda in JSF2. Pair the two shifts plus/minus theta w under the radial mark measure. The Gaussian identity gives

    [g_Sigma(z-a)+g_Sigma(z+a)]/2
       >=exp[-a^T Sigma^(-1)a/4] g_Sigma(z).

For a=(0,theta w), |w|<=R and theta in [0,1], the exponent is at most M/4. Integration and convolution with mu give JSF11. This argument concerns the entire original receiving segment, not an incoming covariance assigned to a different measure.

For the upper coefficient potential, Frobenius norm is at most trace on positive semidefinite matrices. Let

    C_R=|S^(d-1)| R^(2-sigma)/[2(2-sigma)].

The positive probability measure proportional to
(1-theta)|w|^2 dtheta nu(dw), |w|<=R, makes the trace bound

    tr Q_R(z) <= Lambda C_R E[P(z-(0,theta w))].

Jensen for the square and JSF10 therefore prove

    R^(2sigma-4) int ||Q_R||_F^2 P^(p-2)
      <=[Lambda |S^(d-1)|/(2(2-sigma))]^2
           exp[(2-p)M/(2p)] H_p(P).                           (JSF12)

Thus the normalized observed tensor has a structural lower coefficient and a quadratic-perspective bound by the SAME observed entropy when M is structurally bounded. Natural kinetic Gaussian covariances at h=R^sigma have this property: their inverse vv block has size R^(-2).

This does NOT assert a pointwise upper bound Q_R<=C R^(2-sigma)P. Such a bound generally fails even for a Gaussian source, because a bounded nonzero shift of a Gaussian has an unbounded likelihood ratio. The integrated perspective estimate is the supported replacement.

At one FIXED R, increasing the Gaussian amplitude convolves P and Q_R by the same further Gaussian. The map (r,Q) -> ||Q||_F^2 r^(p-2) is convex for 1<p<2. Its spatial integral is therefore nonincreasing in amplitude. The latent tensor at that fixed R is genuinely the same in this statement.

## 6. Exact scalar invariance under complete forward-null perturbations

Suppose d=1 and H(z,w) is an even signed perturbation with compact velocity and finite annular mark support. Let J_R^H denote the signed tensor obtained by replacing k mu in JSF2 by H mu. For R containing the entire perturbation mark support,

    (L_H)^*mu=0  ==>  partial_v^2 J_R^H=0.

The tensor has compact velocity support, so a distribution with vanishing second derivative must be affine and hence zero:

    J_R^H=0.                                                (JSF13)

This conclusion is specific to the scalar second-divergence kernel; in higher dimension a nonzero compact tensor can have zero double divergence.

Apply JSF13 to each exact KJN annular perturbation. At the bands selected in KJN6--7, the core radius includes the entire current annulus and all smaller annuli, while excluding the larger ones. Every included perturbation has zero forward action and compact segment support. Its exact segment tensor therefore vanishes. The KJN oscillatory contribution to the incoming-state covariance does not occur in Q_R at THOSE bands.

This is a precise repair of that particular label measurement, not a bound on all scales. When a core radius cuts THROUGH an annular forward-null pair, the truncated perturbation need not be forward null; its omitted large-mark part cancels it only in the full operator. Neither JSF13 nor JSF12 permits dropping that remainder. In particular this note does not claim that KJN's obstruction cannot be retuned to intermediate radii.

## 7. Remaining obligations

The useful new interface is exact: a positive original forward segment flux, the scalar full-potential representation above order one, and a Gaussian-observed lower coefficient and SAME-entropy perspective bound. It keeps source, transport and receiving measure identities intact.

A completed Krylov argument would still need ALL of the following at its actual use point:

1. Retain the exact large-jump forward remainder in JSF4, together with the copy-horizon current and all faces.
2. Control the variation of the latent J_R as R changes, or use a genuinely fixed full flux with paid nonuniform coefficient bounds. Monotonicity of the unnormalized tensor alone does not supply a logarithmic amplitude telescope.
3. Justify any local diffusion realization or local estimate under the actual coefficient hypotheses. The quotient J/mu can be singular or degenerate; an identity of forward distributions is not such a realization.
4. Preserve the tagged density/profile identities and every limit order needed by the original sharp-family contradiction.

The next executable check is to compute the exact tensor on the INTERMEDIATE KJN radii and include the complementary large-mark term. This will determine whether the new flux only relocates the scale loss, before it is used in a purported uniform occupation estimate.
