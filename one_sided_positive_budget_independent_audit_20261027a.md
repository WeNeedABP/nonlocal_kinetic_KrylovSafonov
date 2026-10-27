# Reconstruction of the one-sided-copy positive-current extension

Date: 2026-10-27. Reviewer: `/root/fresh_noise`.
Reviewed candidate: `one_sided_copy_variance_positive_budget_20261027a.md`,
Git blob `e4f0de4e9947037b93633c58d9debc308041b9d6` (OVP).

Provenance: separate-agent reconstruction, with shared development disclosed.
This reviewer authored OSC and ISS and reviewed VPP before receiving OVP.
The present review checks that the extension imports only those established
copy properties and that its new residual-kernel scope is legitimate.

Verdict: **NO_GAP_FOUND in OVP1--4 at the stated frozen-prior scope.**

The OSC directional Levy family scales by
`(x,v)->(h^(1+1/sigma)x,h^(1/sigma)v)`. Its monotonicity in h and that
of its reflected family follow from the nonincreasing slope profile.
ISS extracts an additive kinetic interval from both the full family and
its dyadic band, in every dimension. Thus its relative derivative and
polynomial translation bounds really apply; independent coordinate-axis
noise has not been substituted for the isotropic physical kernel.

With M=2(d+sigma), VPP's small-mark exponent is K=M+2-sigma, and its
optimization gives gamma=sigma/(K+2sigma)=sigma/(2d+3sigma+2). The
positive-current pairing and large-mark old-risk bound use only the
upper jump envelope. They therefore also prove the physical-current
version for a nonnegative residual density with no lower bound. This
does not assert a uniform Gaussian-channel factorization at degenerate
lower ellipticity. If A<=lambda/2 the residual retains the strict lower
bound and both formulations are available.

The stable moment argument supplies every exponent strictly below sigma;
the allowed 2eta range stays uniformly below that threshold. Conditional
mean optimality hence gives the stated fine risk power for arbitrary
priors. At coarse h, the compact support has normalized diameter
O(B h^(-1/sigma)). Relative first and second derivative bounds, obtained
from the extracted interval and preserved by convolution, control both
the centered posterior amplitude and its vertical gradient. The centering
cancellation costs E|F-F_bar|<=sqrt(V), not a pointwise color oscillation.
The stable energy split at h^(1/sigma) yields the asserted integrable
coarse tail proportional to V.

Consequently all current sizes and horizons are accounted for. The
monotone posterior telescope and fine Holder integral are exactly those
already reconstructed in VPP. The extension pays OSC's positive passive
term only when its current prior actually has the required small variance.
It does not replace the mixed low/high prior by its revealed branches,
and it does not pay a stopping boundary or a branch-reveal current.
Those limitations are explicit in OVP and remain after this review.
