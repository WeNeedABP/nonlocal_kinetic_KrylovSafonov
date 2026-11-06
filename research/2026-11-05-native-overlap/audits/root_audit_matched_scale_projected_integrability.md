# Independent audit of matched-scale projected integrability

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/krylov_actual_matched_scale_projected_integrability.md`.
Frozen Git blob: `8f253e6845910542919432df4178cb391db77fa5`.
Verdict: **NO_GAP_FOUND in the fixed-blur auxiliary estimates.**

The complete candidate, PSH and PWI were read, together with the NVP
source already independently reconstructed in the adjacent audit.
PSH's source is `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`; PWI's is
`1d762b3b0f152ea96e8d4ef8a0125599f144223c`.
This review checks the new application, not a uniform blur-removal
claim or a complete proof of the target.

## External input and actual current

The primary source was opened and inspected directly:
Denis Serre, [Compensated integrability, arXiv:1803.02641v3](https://arxiv.org/html/1803.02641v3),
Section 2.1's trace-based determinant-measure definition, Theorem 2.2,
and its immediately following matrix-measure extension. The stated
estimate applies to positive symmetric matrix measures with finite
row divergence, with the normal trace included on a bounded domain.
The whole-space cutoff argument in PWI removes that trace because
the cutoff vanishes near the larger enclosing boundary, and its
additional divergence costs at most `C ||M||/R`.

Here positivity and finite matrix mass follow from the Gaussian
velocity weight. Each row uses the bounded test `e^(-|v|^2)a_j(v)`;
its derivatives and its product with v are bounded. Evenness and
the stable upper bound therefore give a bounded generator at every
order. The actual initial and stopped endpoint measures remain in
the divergence. No overshoot moment is needed. Convolution at one
fixed spatial scale commutes with the time derivative as well as
spatial divergence and cannot increase its total variation.

## Covariance factorization and the inverse moment

After spatial convolution, the density of the moment matrix is
`n [[1,b^T],[b,Gamma+b b^T]]`. Its determinant is exactly
`n^(d+1) det Gamma`. The external estimate thus has exponent
`(d+1)/d`, yielding NPI7 with the unchanged divergence budget.

At physical times t>=h, the submeasure weight is
`1_(t<tau)e^(-|V_t|^2)<=1`. It is independent of the new observation
noise, so NVP applies to its true observed mass. It gives the displayed
tail for `det Gamma/rho^(2d)` without normalization by survival mass.
Layer cake gives NPI10; restricting the observed integration set only
decreases its tail term. The power `delta=gamma/(2d)` is precisely
the determinant-tail power, not the larger eigenvalue power.

## Exponents and the small-power limit

For `theta=d(p-1)` and `a=(p-1)/(1-d(p-1))`, the two factors in
NPI12 have total n exponent p and cancel the determinant exponent.
The condition a<delta is equivalent to
`p<1+gamma/[d(gamma+2)]`. Applying Holder and the inverse moment
therefore gives the exact factor `rho^(-2d(p-1))` in NPI13.
The weak set estimate has exponent
`eta=gamma/[gamma(d+1)+2d]`; indeed `1/(1-eta)` is the same endpoint
p. The comparison with the elementary spatial Gaussian bound is
an improvement precisely when sigma>1.

For the entropy statement one restricts to n>=1 before subtracting
the limiting mass and dividing by p-1. The integrand is then
nonnegative, so Fatou is applicable without a negative-entropy
integrability assumption. Differentiating the explicit upper bound
at p=1 gives
`2d M log(1/rho)+d M log(I0/M)+CT/delta`, exactly as written.
The continuous extension at M=0 is harmless. This verifies the
coefficient and does not remove its divergent logarithm.

The result is a physical-time-retaining projected estimate. It is
neither a fine phase density bound nor unblurred conditional
nondegeneracy. The candidate preserves both limitations explicitly.
