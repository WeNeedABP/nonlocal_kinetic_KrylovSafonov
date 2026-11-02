# Independent audit of singular and critical maximizer calibrations

Date: 2026-11-02. Auditor: /root.
Candidates:
- direct_paid_residual_singular_maximizer_calibration.md, SMC1--7, blob e2c47c9d5c20e01b4f19b3b850d5cffc5caeded4.
- direct_critical_dini_maximizer_calibration.md, DMC1--4, blob aa31c615eec0d0e1b9aacc3f423105e839778385.
Status: CHECKED; NO_GAP_FOUND in the stated auxiliary countercalibrations. Original solutions remain uniformly C1,1; the exact target is not refuted.

## ASM1. Actual common potential and source

The Cantor distribution is continuous, singular and alpha-Holder. For alpha in an interval bounded away from one, its Holder constant can be bounded uniformly: a test interval at a given construction scale meets only a uniformly bounded number of parent/child intervals. Subtracting the smooth return with derivative at most 1/2 makes beta_epsilon=c+a b_epsilon strictly increasing with derivative at least 1/2. Its inverse is 2-Lipschitz and both maps equal the identity outside a fixed compact interval.

The inverse construction F'=2B(v-Psi(v)) has the stated support, sign and derivative bounds. In particular F''=2B(1-Psi') lies between -2B and 2B. H'=2B Psi is strictly increasing, so the claimed maximizer is the actual unique global maximizer. The envelope derivative is 2Ba b_epsilon and its additive constant is fixed on the far left.

For f=exp(-F), the first two velocity derivatives are uniformly bounded; pairing even stable increments makes Lf uniformly bounded at every fixed sigma<2. Defining h=-Lf gives the original classical equation exactly. No altered kernel or formal source is used.

## ASM2. Uniform full residual

The source and envelope gradients agree. Taylor's bound for F and the Holder or Dini modulus for the envelope gradient therefore give the stated nonnegative receiving defect. Since both increments lie in [-L,L], the mean-value theorem for exp(-z) gives R<=exp(L) times that defect. This is the precise exponential constant; it need not be enlarged to exp(3L). The large-mark remainder is bounded by exp(L). The radial integrals in SMC3 and DMC2 are thus correct and uniform in the smoothing parameter and center.

The smooth envelope itself is a global receiving test. Hence these are actual full receiving-test energies, not merely formal self-residuals at a nonsmooth limit.

## ASM3. Singular distortion and power sharpness

On each complementary Cantor gap, the limiting beta preserves length. Its total image interval has gained length a. Therefore the null Cantor set has an image of length a. Uniform upper volume bounds, or a uniform Lipschitz constant for beta_epsilon, would pass to a contrary bound for this limit.

The pushforward of center Lebesgue measure assigns zero mass to that positive-length image. A uniform positive density floor on the specified buffered interval would pass weakly to the limit, giving the asserted contradiction. This does not exclude a diffuse component on a different receiving subset.

At the leftmost construction scales, increments are at least a r^(k alpha). Choosing alpha between sigma-1 and any proposed stronger exponent, with a=alpha-(sigma-1), keeps the quotient a/(1+alpha-sigma) fixed. This verifies the uniform-energy sharpness claim. At sigma=1, taking a=alpha similarly rules out a uniform positive power.

## ASM4. Critical Dini constructions

For ell_k=exp(-k^2), an interval at scale between ell_(k+1) and ell_k meets at most two level-k pieces, apart from finitely many harmless initial scales. Its modulus is bounded by 2^(1-k), and the Dini integral is controlled by sum 2^(1-k)(2k+1), which converges. Yet 2^(-k)/ell_k^gamma tends to infinity for every gamma>0.

For the near-logarithmic lengths, the successive logarithmic gaps grow like 2^k/(k+k0)^p. Their Dini contributions are summable exactly in the asserted p>1 range. The endpoint increments are comparable to 1/[log(1/ell_k)(log log(1/ell_k))^p], so no power log^(-1-eta) can uniformly replace the critical estimate. All parameters are fixed before epsilon tends to zero.

The passive-coordinate extension uses the full stable measure in every dimension and the fixed interior scaling preserves singular distortion. None of these facts creates a loss of regularity in f_epsilon itself or an arbitrary-history transition theorem.
