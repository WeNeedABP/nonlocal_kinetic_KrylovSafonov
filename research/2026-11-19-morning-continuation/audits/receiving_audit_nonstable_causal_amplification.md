# Independent audit of NQF32: nonstable causal amplification

Date: 2026-11-19 UTC. Auditor: `/root/receiving`.
Audited source: [alternative_nonstable_causal_exact_convolution_factor.md](../notes/alternative_nonstable_causal_exact_convolution_factor.md).
Frozen source Git blob: `25eef00f7e38a093d58ed686a7d24bec6afdd986`.
Scope: the entire auxiliary theorem, with independent emphasis on Sections 6–8 and the global Euclidean positivity argument.
Verdict: **NO_GAP_FOUND** in the stated auxiliary theorem. This verdict does not assert a native signed-current estimate or the repository target.

## 1. Exact signed measure and the uniform tilted comparison

I checked the two scaling substitutions separately. The hard-cap family has ordinary kinetic dilation in age, while mark scaling by c turns its fixed-amplitude quotient into the time-t signed semigroup with t = a c^(-sigma). The signed measure is mu_L - kappa mu_1; it has bounded jumps and finite second absolute moment, despite infinite activity.

The lower comparison F_1(k) comparable to min(|k|^2, |k|^sigma) follows from a fixed interior slope interval and a common positive mark cap there. The affine map eta + u xi is uniformly large on a subset of slopes of uniformly positive length. Hence the age scaling gives F_L >= c L F_1.

The weighted radial lemma is valid. If A_R denotes the unweighted positive oscillatory integral and I_r the weighted inner integral, monotonicity of g gives

I_r <= g(r) A_r, and I_R - I_r >= g(r)(A_R - A_r).

Thus I_R >= (A_R/A_r) I_r, although 1-cos is not monotone. The weight (cosh(av)-1)/v^2 is nondecreasing by its positive power series. The coarse/fine radius ratio on every shared slope is at least L^(1/sigma). These facts establish the all-real-tilt inequality

G_L(theta,k) - kappa G_1(theta,k) >= G_L(theta,k)/2

after one fixed sufficiently large choice of L. The choice does not depend on theta, k, intensity t, or the final spatial point.

## 2. Uniform local Gaussian approximation without presupposed positivity

Write H for the signed tilted Hessian. The quadratic limit of the preceding inequality gives H >= H_+/2 >= m_0 I. In particular, the signed cumulant is strongly convex on the entire real phase space.

The absolute tilted covariance obeys

H_abs <= H_+ + kappa H_1 = 2 H_+ - H <= 3 H.

This is the key uniform estimate. For any real k, the third Taylor remainder has absolute value at most

(M/6)|k| times k^T H_abs k <= (M/2)|k| times k^T H k,

where M bounds all jump lengths. The same argument with the fourth-order cosine remainder proves the local lower bound D_theta(k) >= (1/4) k^T H k for a single fixed frequency radius r_0. Neither calculation uses a positive tilted law.

After k = t^(-1/2) H^(-1/2) u, the cubic remainder is O(|u|^3/sqrt(t)) with a constant independent of theta, since H >= m_0 I. The local Gaussian integral therefore has a uniform positive main term. This verifies the signs and normalization in NQF19–NQF21.

## 3. The exposed packets supply a genuinely uniform far-frequency bound

For every phase direction q, a nonzero interior point of the coarse jump parameter set has q dot D_u w > 0. Continuity supplies a whole fixed parameter box with a positive lower projection. Compactness of the phase unit sphere reduces the construction to finitely many boxes. One does not need a packet that follows an exact support maximizer; consequently no packet shrinks as |theta| grows.

I checked all three parts of the packet Fourier energy estimate:

- At zero, the noncentered second moment is positive definite because a linear form vanishing for all u in an interval and all w in an open ball must vanish identically.
- At every nonzero frequency, vanishing energy would force the continuous phase into one integer multiple of 2pi on a connected box. Differentiation in w and variation in u again force the frequency to be zero.
- At large frequency, integrating in w first yields a rapidly decaying Fourier transform evaluated on eta + u xi. Integration along the affine line is O(1/|xi|) if |xi| is large; if |xi| is small compared with the full frequency then |eta + u xi| is uniformly large.

Thus the singular ambient support of one jump for d > 1 creates no gap: its finite packet Fourier energy is bounded below by c min(|k|^2,1).

The directional exponential weight yields G_L(theta,k) >= c exp(beta|theta|) min(|k|^2,1). Combining this with the untitled stable-order high-frequency bound produces, outside the fixed local ball,

integral exp[-t D_theta(k)] dk <= C t^(-d) exp[-c t exp(beta|theta|)].

The Gaussian normalization is t^(-d) det(H)^(-1/2), since phase dimension is 2d. The elementary upper bound det(H)^(1/2) <= C exp(d M |theta|) is dominated uniformly by the double exponential damping above. This verifies the only global tail step needed by the saddlepoint argument.

## 4. Contour displacement, positivity, and mass

The signed cumulant is entire: its defining integrand vanishes quadratically at zero, all jumps are bounded, and second absolute moment is finite. The real-tilt bound gives uniform integrable decay on every bounded intermediate tilt box. Coordinatewise contour displacement is therefore justified directly by entire integration and vanishing side faces; no moment property of a hypothetical positive kernel is assumed.

Strong convexity makes the minimizer of C(theta) - (x/t) dot theta exist and be unique for every x. At this saddlepoint the inverse Fourier density is a positive exponential prefactor times the centered integral.

For the centered integral, choose a fixed Gaussian radius B so that the local complement is small, then t large so the uniform cubic error is small; finally the remote frequency estimate is uniformly small. This proves positivity simultaneously for all theta and hence all phase points x. In particular, the proof controls remote Euclidean tails, which finite-period numerics cannot certify.

The untitled characteristic candidate and all its derivatives are rapidly decreasing: derivatives of the exponent of order at least two are bounded, first derivatives grow at most linearly, and the exponent has a positive stable-order lower bound at high frequency. Its inverse transform is thus smooth, Schwartz, integrable, and has mass one. After positivity is proved this is a probability density.

## 5. Payment, non-ID status, and remaining scope

The distributional age derivative is positive. Its near-birth second-moment density is proportional to s^(2/sigma-2), integrable for every 0 < sigma < 2. Integration by parts gives the precise transport commutator A_h - B_h, and B_h is a vertical row bounded by a. Thus physical ellipticity pays the full auxiliary generator when a <= lambda.

On the common old slope interval, the signed measure has coefficient 1-kappa on a nonempty small-mark annulus. The parametrization (u,w) -> (u w,w) is injective away from w=0. Uniqueness of the Levy–Khintchine measure away from zero therefore excludes infinite divisibility of the positive quotient factor. This is compatible with the proof because no signed small-time semigroup positivity is asserted.

The result rigorously combines ordinary kinetic scale, exact positive transport payment, and an arbitrary probability amplification factor. It leaves every native signed covariance/history term, physical source and exit face, and any relative-score requirement unpaid. In particular, it does not remove the infinite physical-mark diagonal obstruction documented elsewhere in this window.
