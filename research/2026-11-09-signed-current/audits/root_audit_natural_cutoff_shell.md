# Root audit of the normalized cutoff shell

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: NSB, `notes/natural_cutoff_tensor_positive_shell_boundary.md`,
blob `6fe4667b43f26549738c5c23b7d86673f90c0df0`.

Verdict: **CHECKED as a fixed-prior normalized-potential diagnostic.**
It is not a failure theorem for the complete signed current or the target.

Polar differentiation of the source-evaluated segment measure gives
the factor `R^(1-sigma)/2` in NSB2. Its raw derivative is positive
semidefinite, as is its convolution. Consequently the trace product
in NSB6 is nonnegative even when its two matrices do not commute.
Differentiating the normalization `R^(-2(2-sigma))` gives exactly NSB7.
The sign in NSB8 is unchanged when solving for the negative partial
observation derivative: the cutoff bracket is an additional positive-
sign term. The linear outer-action cancellation NSB4 does not itself
cancel that quadratic bracket.

In dimension one the two radial signs cancel the factor one half.
The elementary integral of `r^(a-1) sin(log r)` gives NSB10. The
symmetric triangular segment average has quadratic coefficient
`(1/2) int theta^2(1-|theta|)dtheta=1/12`. Gaussian likelihood
integration justifies the uniform quadratic remainder in the
potential and its logarithmic derivative. Thus the positive variation
of the nonconstant periodic function `B^2` survives, while the `O(R^2)`
error is integrable in logarithmic radius. The constant-core smoothing
changes the normalized coefficient and its derivative by
`O((r_N/R)^a)`; integration over a fixed logarithmic buffer plus the
remaining periods gives a bounded total correction and the linear
lower bound in NSB14.

The example uses a fixed smooth finite prior and a source-independent
radial row. Its conclusion concerns positive variation of the chosen
normalized coefficient potential. It does not construct a native
sharp family, and it leaves open cancellations with another nonlinear
outer-jump functional.
