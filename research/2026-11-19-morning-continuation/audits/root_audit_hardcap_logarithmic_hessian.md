# Root audit of HLC32 logarithmic Hessian and translation entropy

Date: 19 November 2026 UTC. Auditor: `/root`.

Candidate: `../notes/alternative_hardcap_logarithmic_hessian_and_translation_entropy.md`, exact Git blob **`1ebd563ca1b228bb7b1c50e4796836dd92aada3a`**.

**Verdict: NO GAP FOUND** in the complete stated auxiliary theorem, using the previously checked NQF32 and HLS32 at their frozen versions. No native communication or weighted-age boundary estimate is certified by this audit.

At each evaluation point, the contour tilt may indeed be fixed in a whole neighborhood before differentiating. The logarithm of the factor `exp(-theta.x)` is affine in x, so it contributes nothing to derivatives of order two or higher. The remaining derivatives are the finite cumulant polynomials in the normalized complex Fourier moments. HLS4--5 bound each order-j moment by `C_j t^(-j/2)` uniformly in the real tilt; every term in the order-j cumulant has total order j. Positivity of the original or quotient density makes its real logarithm legitimate. This proves the global two-sided logarithmic Hessian bound without differentiating the saddlepoint map.

The paired logarithmic translation estimate follows by the integral second-difference formula. It is not a bound on either individual density ratio or on the ordinary relative Hessian. The latter still contains the unbounded score square. HLS logarithmic score growth and the already justified full exponential moments give integrability of the first derivative. Integrating it against a cutoff and passing to the limit yields the zero score mean. Taylor's formula then proves the stated translation relative-entropy bound, including all tails. The same derivative and tail bounds justify the Fisher identity.

The kinetic scaling has determinant `c^(2d) h^(d+2d/sigma)`. Substituting its inverse into the normalized quadratic form gives exactly `a^(-1)c^(sigma-2)[h^(-2-2/sigma)|e_x|^2+h^(-2/sigma)|e_v|^2]`. No age power or amplitude factor disappears. Applying the result to the half-amplitude observer requires the declared threshold on its normalized intensity. The positive quotient factor is not assumed to be infinitely divisible.

The mixture identity follows by differentiating the positive convolution. The conditional score moments are finite because the kernel times any fixed score power is bounded and the prior is finite. Its covariance is positive semidefinite, hence only the lower logarithmic Hessian bound survives uniformly over arbitrary priors; the note correctly refuses an upper bound for mixtures or a Hessian bound for posterior ratios.

A useful consequence, consistent with but not asserted as a completed native argument in HLC32, is the full paired density inequality. From `D^2 log k >= -C I`, geometric-mean comparison gives `k(z+e)+k(z-e) >= 2 exp(-C|e|^2/2) k(z)`, hence `delta_e^2 k >= -C' min(|e|^2,1) k`. Convolution with a nonnegative loss preserves that one-sided inequality. Integrating the velocity translation against the complete stable mark measure costs a finite structural constant times `h^(-1)`; this uses both the quadratic small-mark bound and the constant large-mark bound. A nonnegative Shannon loss is therefore a legitimate complete-current test. Its physical source, time faces, age faces and limiting order remain to be proved separately.

