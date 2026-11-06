# Independent audit of entropy-sublevel center compactness

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/receiving_geometry_entropy_sublevel_center_compactness.md`.
Frozen Git blob: `257e9b75407b57c2b7f24c2a29c465e8529ed6be`.
Verdict: **NO_GAP_FOUND in the pointwise sublevel-localization lemma.**

The full candidate and its exact GSE variational identity were read.
No propagation, center-face sign, or target conclusion is supplied
by this review.

Integrating the logarithmic Gibbs density gives
`Phi=E e+b tr Sigma+theta KL(pi|chi)`. The bounded support and
`z exp(-z/theta)` bound justify the e term even for an extended
nonnegative field. The normalized Gibbs density is bounded by
`chi/rho`; since chi is bounded on a finite-volume support, the
entropy terms are finite. Thus Phi<=M gives the stated entropy cap.

The Gaussian maximum-entropy inequality supplies
`det Sigma>=(2pi e)^(-d)||chi||infinity^(-2)exp(-2M/theta)`.
There is no hidden covariance-rank assumption: an absolutely
continuous probability cannot be carried by an affine hyperplane.
Every eigenvalue is at most S squared, so dividing by the largest
possible product of the other eigenvalues yields ESC4 exactly.
In the direction of the mean, the variance is at most
`S^2-|u|^2`, proving the inner mean-ball conclusion.

For the mean-zero scalar projection Y, boundedness by 2S gives
`E|Y|>=kappa/(2S)`. Its positive and negative parts have equal
expectations, hence the negative expectation is at least
`kappa/(4S)`. Removing values below `kappa/(8S)` and using the
remaining upper bound 2S proves the probability lower bound
`kappa/(16S^2)`. On that same negative-projection set, the exact
Gibbs exponent is at most `M-2b|c-u|kappa/(8S)`. Integrating
against the probability prior and comparing with the preceding
probability gives ESC6 with its stated factor 4S/(b kappa).
The normalization lower bound then follows directly.

These constants use a single pointwise Phi bound, not values at
neighboring means or a later receiving L1 bound. At smooth finite
data the fixed-fiber center Jacobian is `(2b/theta)Sigma`, so a
low-Phi cutoff has a bounded center support and avoids the mean
boundary. Derivatives of that cutoff and actual height-level
fluxes remain. The lemma does not bound the inverse-center
derivative along a fan whose spatial base also moves, and the
candidate makes no such inference.
