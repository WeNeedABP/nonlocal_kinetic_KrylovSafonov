# Independent whole-proof audit of Theorem 1 in angular.tex

13 December 2026

**VERDICT NO_GAP_FOUND**

I reviewed the sufficient condition
\[
 (R-1)\min\{s(2-s),(3+s)/4,999/1000\}\le 1
\]
for the Euclidean interior estimate, including equality and the case \(R=2\) in all dimensions at every fixed order. My review covers the angular proof and the parts of its cited dependencies used to get from the original local equation to the dissipation test and back. I used no previous audit conclusions. I did not review the separate entropy result, a converse for the displayed range, or the full order-threshold classification. The verdict records an adversarial mathematical review, without a claim of formal verification.

## Version and provenance

I read the audit packet and the target in the launch message and computed Git blob IDs from the bytes, including the Git object header. The target retains measurable senderwise increment-even kernels, the full receiving tail, essential norms, and a fixed tuple of parameters. Paths below use the 13 December 2026 research directories specified by the packet.

| Input | Git blob |
|---|---|
| Launch message in work/gates | `524f80602f92cc3a7529e4dff5a6d3a849de0c50` |
| Entropy audit packet | `3898d5dbd0394ff14852074fbca565a139385c20` |
| angular.tex | `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36` |
| [U] newlower.md | `3d63269fce39d039c90091dcdf7895098827e1b3` |
| [C] covariance.tex | `ad71c79f6a7d9f51d3033fca6318699820d52a4b` |
| [P] pairing.tex | `68effa225ebdb986dab1d1876d67c7fbceef3fa4` |
| [O] overlap.tex | `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` |
| newlower.py | `13a8ed430e44bd122447b6c9d726d2bec70b776c` |
| rotation.py | `bc16eece4eaa09d71dd1338fc08ea952a580a1e5` |
| split.py | `6a6a6936e9d438197335653d3f0470396ccbe750` |
| verify_pairing.py | `fdc23f9e5a5b131543c158c281952738aa06b741` |

The angular SHA-256 is `06c8669ca47d016b9e483d3754a0535425397e71ac2044345c6e8ba1205cb891`. I also consulted the projection and positivity argument in directional.tex §§6–7 and the convention in thresholds.tex §1. Neither of those results is needed as an extra premise for Theorem 1.

## Angular and projection checks

For independent Gaussian inputs, rotation through a right angle gives an independent pair at every fixed starting angle. The conditional angular mean square of the quadratic difference is \(2B^2\). The corresponding conditional mean square after applying absolute values is \(4B^2\mathbb E_\theta\min(p^2,\cos^2\theta)\). This checks both normalization identities, including zero amplitude. The sign of the angular offset can change the phases of the harmonics but leaves their squared amplitudes unchanged. Common rotation in the two-copy correlation contributes exactly \(a_j^2/2\) per unit squared amplitude. Hermite degrees \(2n\) contribute the nonnegative squared norms multiplied by \(\cos^{2n}t\), so the Fourier coefficient is \(2^{1-2n}\binom{2n}{n-j}\). Square integrability controls the correlation expansion uniformly, and only eight harmonics are tested. Thus the nonpositive dual sum can indeed be removed in the lower bound.

I checked the split integrals at the zero crossing of \(\sin t+\cos\theta\), including the exceptional first harmonic. Differentiation gives \(v''=(8/\pi)[\cos(2t)(\pi/2-t)-\sin t\cos t]\). The claimed derivative bounds imply a curvature bound below \(8+171[(4/\pi)^2+16/\pi]<2000\). Linear interpolation therefore controls the entire interval. For \(p\ge1\) only the first harmonic remains.

For the sign function of a real response the dual estimate on constants and centered quadratics follows by testing each function in this subspace against the sign and bounding by its absolute first moment. The coefficient \(cu/((1-u)(1-c))\) is in \([0,1]\) for both choices. Interpolation gives the reciprocal weights of the desired inequality even when the remainder penalty is large. On a frequency with squared Gaussian argument \(2z\), the centered degree-two projection has norm squared \(2z^2 e^{-2z}\). Subtracting this from \((1-e^{-2z})^2/2\) gives the stated remainder, bounded by \((2/3)z^4\) using the fourth derivative of cosh. The real projection inequality is applied before transforming in phase. Fixed orthogonal projections then commute with Plancherel.

## Most fragile scalar step

I reconstructed the improvement with the actual tilted moment held fixed. In the following formulas \(L=\mathbb E U^s\), \(D=\mathbb E[U^2e^{-aU}]/k\), and \(\Delta u,\Delta r\) are small-mark parameters minus large-mark parameters. The unequal factors add to the original covariance and have positive determinants since \(1\pm a>0\). This gives the mixed signed response \(-l(y)\), squared source norm \(H(-a)\), and frequency weight \(e^{-aU}\) on the squared response. The excess at the sender is bounded by the smaller Gaussian convolution times \(\Lambda-\lambda\) before taking the absolute moment. No multiplier depending on the Gaussian mark remains in that moment.

With weight \(1+t_*/y\), integrating the inverse weight gives \(t_*^{-s}B_0E_0\). The normalized integral of quadratic energy against the extra power of \(y^{-1}\) contributes \(s2^s\) times the moment ratio \(M\) of [U], and the remainder contributes \(s2^s d_s M\). This yields \(F_2\). The additional unnormalized saving on the small interval is bounded below by
\[
 k\left(
 \frac{2\Delta u D\delta^{1-s}}{1-s}
 -\frac{4\Delta u(3/4)\delta^{2-s}}{2-s}
 -\frac{(2/3)\Delta r(11/5)\delta^{3-s}}{3-s}\right).
\]
The two moment caps follow by maximizing \(x^n e^{-ax}\) at \(n/a\) under the tilted probability. Dividing by \(I=\Gamma(1-s)L/s\) introduces \(1/\Gamma(2-s)\). This factor can be dropped for a positive saving. If the lower bound is negative the all-large-mark estimate is available throughout, which separately justifies the weaker signed bound in the text.

The exponential tangent at \(j\) bounds both \(J\) in terms of \(M\) and the tilted zeroth moment in terms of \(D\). Hölder then gives \(M\le k S(D)/L\). The coefficient is positive by the certificate. The resulting term is \(kY(D)/L\). Concavity and a positive derivative at the right endpoint give the upper bound at \(\bar D\), **before** replacing \(1/L\) by its upper bound, since only \(Y(\bar D)\) needs to be positive. The moment cap in [U] uses the contact inequality at 5 with the correct sign. Its polynomial minorant follows by first replacing the positive exponential multiplier by its positive degree-eight lower sum, then lowering the other factor by the degree-21 Taylor sum.

## Finite checks and order coverage

I inspected and reran all four scripts listed above with Python 3.9.6, assertions enabled, and obtained byte-for-byte agreement with their recorded outputs. I checked the interval product extrema, reciprocal signs, integer floors and ceilings, the series degrees and tails, the Machin enclosure, the trigonometric recurrence and coverage of the closed parameter subdivisions. The exponential, logarithm and trigonometric truncation bounds are each below one interval unit. The Euler product tails use \(sk/6\) and \(sk/18\) for four and sixteen factors. The lower trapezoid-based bound for Euler's constant and the positive quadratic term in the log-Gamma expansion give the required upper bound on the reciprocal.

* The harmonic sign polynomial has maximum \(-4233600\) on the first 19 integers. I independently reconstructed the shifted coefficients by forward differences of the binomial formula. Their largest value is \(-4666485\). The certified excess after interpolation is \(116005963127/200000000000000\).
* The squared slacks for [U] and the angular split are at least \(20244987356276/10^{14}\) and \(2167702006394/10^{14}\), respectively. A secondary decimal interval check with direct logarithms and exponentials, rearranged products and twice the mesh density also gave positive margins on the two ranges used here. The integer certificates supply the proof.
* For [P] I checked the opposite-translation triangle inequality, the small-mark correction, monotonicity of the tangent cost for large marks and the cancellation of the two scale errors. The surviving error is bounded by zero since the positive coefficient \(2c-2\) is less than \(c4^s/2\) and its range is shorter. The rational majorants have the required signs and cleared degree at most 100. The exact interpolation gives zero constant term and 100 positive coefficients, starting with \(371831328/25\).

For \(s\le0.3\) the coefficient \(6s/(4-s)\) is below all three target costs. For \(0.3\le s\le0.7\), \(s-s^2\ge0.21\) and \(3s\le2.1\) give the required comparisons with \(s+0.2\). Above that range the squared gap exceeds \(0.021\), whereas replacing a cost of one by \(0.999\) costs only \(0.011996\) in the squared test. Strictness persists under decreasing \(k\) slightly at each fixed order. The endpoint \(s=1\) occurs only in scalar bounds. Equality in the stated ratio condition still gives strictly negative jump cost, with the background alone covering \(R=1\).

## Transfer to the original equation

I checked the following steps in [C] and [O] independently of the changed scalar bound.

* The density estimate at finite proposal rate follows by conditioning on proposal times and marks while leaving decisions unconditioned. The longest free gap supplies the density bound, with each subsequent proposal costing at most two. This suffices for attainment at fixed rule. Dyadic time rescaling retains the rate cap and yields a summable weighted time cost. Shape variation changes the determinant by \(1+y\) and gives the contact transform and first moment exactly.
* The two-copy shear has the negative derivative in the flight term. At contact this term vanishes and dissipation bounds \(r_v\) at near-global maxima uniformly in the rate cap. If the determinant tends to zero, \(r_y/r_x\to0\). The upper derivative bound integrated backwards retains large energy along any fixed finite set of the prescribed shears. The disjoint trimmed frequency tubes then force growth linear in their number against the broader Gaussian bound growing as its \(2k\)-power. The number is chosen before passing along the sequence. The symmetric split still suffices off contact.
* The exponent \(\gamma=2k(2+2s)<1\) gives the gain \(r^{1-a'-\gamma}=r^{a'}\) for \(a'=(1-\gamma)/2\) by counting translated velocity frequencies along backward characteristics. The flight cancels before expectation, so no velocity first moment is needed. The multiplier-weighted source estimate uses the positive physical Gaussian. Cutoff removal uses tightness after the frequency estimates. Compactness is for the joint clock-position law.
* For positivity, conditioning on the first selected background jump gives a uniform post-velocity in the large ball and independent future drivers. The retained path restriction is used only by domination by an unrestricted cutoff observation. The scaled rule remains annular. At fixed scaled clock the velocity cubes give bounded spatial overlap and \((hr)^{-d}\sum p_j^2\) stays bounded. Integrating over launch clock keeps the density bound, and the actual occupation dominates the normalized observation with factor \(ch^{1+\sigma}\). Approximating a fixed positive-measure set by a continuous test before choosing \(h\) gives positivity of every strong limit. This supplies uniform common mass for the two prescribed starts.
* In [O] the smooth backward test and its square yield a common clock-position mass bounded above by a constant times the square root of terminal common mass. Approximation on the original paths transfers the terminal lower bound to annular rules. The reversed local zoom has the correct transport sign. Essential bounds pass by clipping and Fubini, and continuous extremal endpoints for the localized paired operator give a single annular rule on the whole compact sender region. Truncation errors and actual exit values cost \(O(L_j^{-\sigma}/D_j)=o(1)\) at the growing normalized radii. The matched flagged jumps give bounded equal times and velocities with a fixed positive probability. After rotation, translation and scaling, terminal overlap for the prescribed pair yields the contradiction for sufficiently small exponent. The symmetric kinetic distance is bounded by a constant times the Euclidean distance to power \(1/(1+\sigma)\) on the core.

## Issues and limits

I found no invalid implication in this chain. The local classical convention matters. As [O] specifies, the proof uses individual interior derivative control, continuity of the transport derivative and uniformly vanishing local absolute paired tails, all available for the ordinary interior classical regularity stated there. It imposes no uniform derivative norm on the data and no regularity on exterior values. I would keep this convention explicit. The proof supplies no assertion for a weaker interpretation based solely on existence of a pointwise principal value. The estimate remains a sufficient range with constants allowed to depend on the entire fixed tuple.
