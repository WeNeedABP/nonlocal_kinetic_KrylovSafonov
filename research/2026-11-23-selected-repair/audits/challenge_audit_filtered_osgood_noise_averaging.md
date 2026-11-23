# Independent audit of FOA37: old-loss noise and observer averaging

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_filtered_overlap_osgood_noise_averaging.md`,
exact Git blob `deb1c513c5ee68d50119e7c7a89df67818d9356e`.
Verdict: **NO_GAP_FOUND in the stated conditional old-loss averaging
lemma**. This is not a bound for the complete physical/copy current.

I read the complete candidate, its FBO37 and PAT37 inputs, and the
exact EAM37 moment statement. The original prior and current fields
are fixed independently of the revealed observer throughout.

The reference measure mu(dz)g_i(z)K(y-z)dy has mass at most one.
Its Gaussian exponential moment is uniform in the covariance.
The actual old-loss density with respect to this measure lies in
[0,1], even though its decision depends on the output. Jensen for
the normalized loss measure gives its second noise moment bounded
by C log(C/F). Jensen with exponent sigma/2<1 then proves O4.
No independence of noise and decision is needed. The directional
velocity score is a contraction of the full whitened noise.

The displayed derivative and second derivative of Psi are correct.
It is increasing and concave on the entire risk range, and has
Psi(0)=0. The corresponding opposite-label filtered pair has
mass exactly F and one-slot marginals dominated by the Gaussian
feature reference measures. Cauchy--Schwarz gives the joint noise
exponential moment without independence of the two posterior slots.

For Gaussian kernels, adding a future Poisson variance mark increases
the Bayes risk of the same fixed feature populations and decreases
the inverse directional covariance. Opposite-monotonicity Poisson
association therefore applies to g^(sigma/2) and Psi(F_G).
Concavity then passes from E Psi(F_G) to Psi(E F_G). This genuinely
retains the exponent sigma/2 rather than introducing a further
logarithmic power through a generic Holder estimate.

For the corrected kernel, PAT's lower annealed comparison with the
Gaussian risk is applicable to these same fixed positive feature
measures. The pathwise upper comparison and monotonicity of Psi
give O8; the conversion factor follows from decreasing Psi(x)/x.
For the normalized kernel, the decision is unchanged and risk/noise
mass are both divided by the same m_N. The bound m_N^(-1)<=exp(gamma
B_N), and the decreasing scalar envelope B_N, make the multiplier
in O9 decreasing. EAM and a fixed inverse-covariance moment give
its finite expectation. The phase-dependent potential P_N itself
is not asserted to be monotone.

The final scope restriction is necessary: this pays an integral of
the actual nonnegative OLD loss, not an arbitrary mixed feature
increment or a decision after covariance addition. In particular
it does not justify discarding the physical receiving tails needed
for the literal copy. The auxiliary statement about extra fixed
g^p exp(lambda B) factors is justified by the same monotonicities
and moment bounds; it does not cover exp(Bg).

No correction to the frozen candidate is requested.
