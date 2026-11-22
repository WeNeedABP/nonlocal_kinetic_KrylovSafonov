# Scoped independent review of the smooth shear pressure diagnostic

Date: 22 November 2026. Reviewer: /root/contact_envelope.
Reviewed source: notes/challenge_smooth_shear_affine_pressure_snapshot.md.
Exact reviewed blob: 63ca188efacd1d0811ba301333d24213a8d076c1.
Verdict: **NO GAP FOUND in the stated static scope.**

## Reconstructed steps

The two smooth source bands have masses one half, remain in a common bounded velocity box after the spatial shear, and lie strictly inside the appropriate plateaus of X0. Thus source material flatness is literal even though the off-source transition derivative grows with k.

At each x, changing the latent and observed velocities by kx leaves the source first receiving variation and every displayed Gaussian information quantity unchanged. The conditional-moment invariance in Section 1 is understood for CENTERED conditional velocity moments and original observation-noise moments; the absolute conditional mean itself is kx+m0, as the source explicitly records in S3.

I differentiated c and Sigma under the Gaussian posterior. Their quotient gives H=r^2 Sigma b_y with no omitted derivative of the conditional mean. Since b(x,y)=b0(y-kx), the complete integrated pressure is exactly minus k times the nonnegative quadratic form in S5. The spatial density normalization removes every k-dependent mass factor.

The coefficient is finite by H^2/Sigma <= E[e^2 A^2] <=4R^2 E[e^2], followed by the affine projection bound. This does not assume a lower covariance bound in the output tails. It is strictly positive: symmetry gives b0(0)=0, while for sufficiently positive output the outer-band conditional mean exceeds the central-band one, making c0 and b0 strictly negative. Smoothness then implies a region with nonzero derivative. Reversing the shear reverses the pressure sign.

## Exact limitation

The example does not impose the original global native equation. Its large off-source material derivative is explicitly retained. It therefore refutes only a sign or magnitude payment from conditional-mean monotonicity and the unchanged pure-velocity budgets. It gives no counterexample to the target or to an estimate using global native source information and actual evolution.

The affine predictor is not used as an unrestricted full-stable generator test. I independently checked that the source retains GAP's receiving-tail warning.

## Reviewer provenance

I supplied the exact affine correction/pressure interface GAP35 that this source tests. The smooth compact three-band shear construction, its scaling, and its nonzero coefficient were devised by the author and reconstructed independently here. This is an independent audit of the new diagnostic, not an independent origin claim for GAP.
