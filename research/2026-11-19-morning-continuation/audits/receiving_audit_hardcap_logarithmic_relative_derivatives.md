# Independent audit of HLS32: hard-cap logarithmic relative derivatives

Date: 2026-11-19 UTC. Auditor: `/root/receiving`.
Audited source: [alternative_hardcap_logarithmic_relative_derivatives.md](../notes/alternative_hardcap_logarithmic_relative_derivatives.md).
Frozen source blob: `45888cc3a772c172f21c440acb256128158c01d1`.
Verdict: **NO_GAP_FOUND** in the auxiliary derivative and noise-tail conclusions.

I read the entire note and checked it against the complete NQF32 source, which I independently audited at blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`.

## 1. Normalized Fourier moments

On the fixed local frequency ball, the covariance lower bound and the Gaussian modulus estimate imply

integral |k|^j |exp(t E_theta(k))| dk
<= C_j t^(-(n+j)/2) det(H(theta))^(-1/2).

Indeed the change of variable u = sqrt(t) H(theta)^(1/2) k contributes the determinant factor and H(theta) >= m_0 I controls the extra |k|^j.

On the complement, the exposed-packet damping exp[-c t exp(beta|theta|)] multiplies the stable-order Fourier bound. The latter integrates with the asserted t^(-(n+j)/2) factor for t >= 1. The former absorbs det(H)^(1/2) uniformly, exactly as in NQF32. Thus no far-frequency moment is lost.

The positive lower normalization for I_t follows from NQF32's uniform central Gaussian argument, not from a presumed positive tilted law.

## 2. Differentiation and the logarithmic saddlepoint

The contour identity may be differentiated with theta held fixed at the chosen point. Each derivative multiplies by -theta - i k. Dividing the resulting moment estimate by the positive normalization proves HLS6. For the first derivative, the -theta term is exact; the remaining normalized Fourier first moment is O(t^(-1/2)).

The finite exposed-packet cover gives q^T H(sq) q >= c exp(beta s) along every real ray. Integrating from zero, using grad C(0)=0, gives q dot grad C(rq) >= c'(exp(beta r)-1). At the saddlepoint this is bounded above by |x|/t. This proves the logarithmic upper bound for |theta| without any upper control on the optimizing map's derivatives.

These arguments work for the original positive measure mu_1 directly, and for the signed factor through NQF32's all-tilt comparison. The same structural threshold can be enlarged once to cover both.

## 3. Scaling and noise tails

The determinant in HLS8 is c^(2d) h^(d+2d/sigma), as required by the ordinary kinetic dilation in 2d phase dimensions. The derivative factors in HLS9 follow component by component. The amplitude parameter is fixed; no hidden h-dependent amplitude appears.

The half-amplitude convolution is an identity for the positive infinitely divisible observer itself. It does not assert any fractional convolution power of the non-ID factor.

On a fixed structural compact interval of intensities t, bounded jumps give uniform exponential moments of every coordinate and hence of |Y|. The logarithmic score bound implies exp(S/A) <= C(1+|Y|) once A is sufficiently large. Applying the exponential moment gives HLS11. Markov's inequality and a tail integration then give HLS12, absorbing the polynomial S^2 factor into the double exponential.

For the positive factor, exponential moments can also be recovered after positivity by the exact convolution identity and Tonelli: the product of the two independent exponential moments is the finite coarse moment, and the fine moment is strictly positive and finite. This is not used to justify the earlier contour displacement.

## 4. Scope

The theorem supplies all-order logarithmic relative derivative bounds and a strong tail for the normalized score under its own noise. It does not give a globally bounded score, a uniform physical derivative independent of age, or control of a native marked covariance current. The ordinary kinetic powers, the fixed-amplitude condition, and the distinction between the observer and its non-ID factor are all retained.
