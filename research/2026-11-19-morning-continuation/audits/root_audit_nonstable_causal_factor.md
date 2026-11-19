# Root audit of the nonstable causal probability factor

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate: `../notes/alternative_nonstable_causal_exact_convolution_factor.md`, exact Git blob **`25eef00f7e38a093d58ed686a7d24bec6afdd986`** (NQF32 v1).

## Verdict

**NO GAP FOUND in the stated auxiliary theorem.** For every fixed dimension, order strictly between zero and two, and amplification greater than one, a sufficiently large horizon ratio and sufficiently large normalized intensity give the claimed strictly positive probability factor. The factor is not infinitely divisible. This result combines ordinary kinetic scaling with exact positive transport payment; it does not estimate the actual native signed covariance or resolve the target.

I read the complete proof and independently reconstructed the tilted radial comparison and the saddlepoint argument. Numerical FFT values play no role in this verdict. A second independent review has also been requested.

## Checks that matter for the conclusion

### 1. Scale and transport identities

The substitutions in NQF5 and NQF6 leave exactly the intensity `a c^(-sigma)` and the ordinary kinetic dilation. There is no unrecorded age-dependent amplitude. In the slope representation, differentiating the monotone birth profile gives a positive measure; its boundary at birth zero vanishes for every nonzero mark. Integration by parts gives the negative vertical boundary row and the identical positive age term, with the signs also verified by the Fourier transport operator `-xi dot partial_eta`. The radial boundary's second-moment integral has power `s^(2/sigma-2)`, which is integrable for every fixed `sigma<2`. The physical payment therefore stays within the available lower row when `a<=lambda`.

### 2. Untilted and tilted coercivity

The normalized truncated symbol is comparable to `min(|k|^2,|k|^sigma)`: a compact interior slope interval and a fixed admissible mark ball already give a nondegenerate phase quadratic form, as well as the large-frequency stable bound. Its kinetic dilation yields the factor proportional to L needed for the untilted comparison.

For the tilted part I separately used `p=2-sigma` and

`J_p(z)=integral_0^z r^(p-1)(1-cos r)dr`.

This is comparable to `min(z^(p+2),z^p)`. Consequently enlarging a radial cap by a factor M multiplies the corresponding integral by at least a structural constant times `M^p`. Multiplying by the nondecreasing function `(cosh(ar)-1)/r^2` preserves this comparison: its average on the outer added shell is no smaller than its average on the inner interval. This is exactly the justified mechanism in NQF13, and it does not assume that the cosine oscillation is monotone.

The coarse to fine cap ratio on every shared slope is at least `L^(1/sigma)`. Choosing L large enough for both comparisons proves NQF15 for every real tilt and every frequency. This is substantially stronger than a real-axis modulus check.

### 3. Uniform centered local approximation

Taking quadratic limits in the tilted inequality gives a Hessian bounded below by a fixed positive matrix. The total-variation second moment of the signed measure is at most three times that Hessian. Bounded jumps then control the third Taylor remainder uniformly in the tilt after the normalization `k=t^(-1/2)H^(-1/2)u`. The stated constant follows from the `1/6` Taylor remainder and the factor three. The fourth-order cosine bound gives the uniform Gaussian absolute majorant on a fixed frequency neighborhood. No assertion that the tilted signed integrand is already a characteristic function is used.

### 4. Remote frequencies in all dimensions

The exposed packet proof correctly uses a slope interval times a velocity ball. Although its phase pushforward is singular for `d>1`, its quadratic form is positive definite and its Fourier transform vanishes at infinity. The latter follows by first integrating in the velocity ball: when `|xi|` is large, the integral along `eta+u xi` is bounded by `C/|xi|`; when `|xi|` is small relative to the full frequency, the entire affine segment escapes to infinity. This verifies the nonlattice energy bound without assuming an ambient phase density.

A finite cover of tilt directions supplies the exponential factor `exp(beta|theta|)`. Combining it with the untilted stable Fourier lower bound gives an integrable remote-frequency majorant. Its extra factor `exp[-c t exp(beta|theta|)]` beats the Hessian determinant's at most exponential growth in `|theta|`, uniformly as t grows. This is the step that a finite Fourier grid could not certify.

### 5. Saddlepoint, contour, and normalization

Uniform positive Hessian makes the real cumulant coercive and strictly convex, so each spatial point has a unique real saddlepoint. The local Gaussian part of the centered tilted integral is uniformly positive; the local Gaussian tail and the remote-frequency bound make the two discarded parts uniformly smaller. The cumulant is entire because jumps are bounded and its integrand vanishes quadratically at zero. The same tilted coercivity controls every intermediate contour face, justifying the contour shift without assuming any probability or tail property of the factor in advance.

On the real Fourier axis, the multiplier and all derivatives decay rapidly: derivatives of the exponent of order at least two are bounded by the finite bounded-jump moments, and first derivatives grow at most linearly. Hence its inverse transform is integrable and smooth. Its strict positivity and its mass one now establish an actual probability density.

### 6. Non-ID status and retained limits

The map `(u,w)->(u w,w)` is injective away from `w=0`. On a small-mark annulus of shared slopes the formal Lévy measure has the strictly negative coefficient `1-kappa`. Distributional uniqueness of a Lévy exponent away from zero rules out infinite divisibility of this probability factor. Stable homogeneity therefore cannot be substituted at this step.

The proof supplies no bounded global relative score for the hard-cap density, no summability of infinitely many physical mark features, and no original-law covariance estimate. Those remain separate obligations, as the candidate states.
