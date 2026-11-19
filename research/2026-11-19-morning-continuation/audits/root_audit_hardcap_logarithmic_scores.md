# Root audit of HLS32 logarithmic relative derivatives

Date: 2026-11-19 UTC. Auditor: `/root`.

Candidate: `../notes/alternative_hardcap_logarithmic_relative_derivatives.md`, exact Git blob **`45888cc3a772c172f21c440acb256128158c01d1`**.

**Verdict: NO GAP FOUND** in the stated auxiliary score theorem, conditional only on the NQF32 theorem already independently audited at blob `25eef00f7e38a093d58ed686a7d24bec6afdd986`. This review covers the complete note. It supplies neither a bounded global score nor an original-law current estimate.

The normalized Fourier moment estimate is valid uniformly in the real tilt. On the fixed frequency ball, the positive Hessian majorant and `H>=m_0 I` give the stated power of t after Gaussian normalization. Outside that ball, multiplying the NQF remote bound by a fixed power of frequency preserves integrability and the small-frequency order `t^(-(n+j)/2)`. The double-exponential suppression in the tilt still absorbs the covariance determinant. Thus division by the positive centered tilted integral is justified uniformly.

For spatial derivatives, it is essential to hold the contour tilt fixed while differentiating and choose the saddlepoint only at the evaluation point. The note does this correctly. It yields the exact leading score `-theta`, with remainder `O(t^(-1/2))`, and bounds each higher derivative by the corresponding power of `|theta|+t^(-1/2)`.

The logarithmic bound on theta follows from a genuine lower bound, not an upper moment estimate: the exposed positive packet gives `q^T H(rq)q>=c exp(beta r)`, including for the signed factor by its Hessian comparison. Integrating along the ray and using `grad C(0)=0` gives `|x|/t>=c'(exp(beta|theta|)-1)`. This proves the displayed logarithmic inversion.

The phase Jacobian and derivative powers in HLS8–HLS9 are correct: its determinant is `c^(2d)h^(d+2d/sigma)`. The half-amplitude identity refers to the positive infinitely divisible observer, not to an unproved convolution root of the non-ID factor. Choosing the normalized intensity interval above the common threshold makes every constant structural and independent of age.

Finally, bounded jumps and finite second moments give all real exponential moments of the positive observer. The logarithmic score therefore has the stated double-exponential tail under its own noise law. For the factor, its exponential moments follow after positivity from the actual convolution identity and Tonelli; no such moment assumption was used circularly in NQF's positivity proof. This last extension is not needed for the reverse-score application.

The score's logarithmic growth is compatible with the light tails and is exactly the explicit input used by OFD32. Physical integration, changing mark features, density-power factors, and native boundary faces remain separate obligations.
