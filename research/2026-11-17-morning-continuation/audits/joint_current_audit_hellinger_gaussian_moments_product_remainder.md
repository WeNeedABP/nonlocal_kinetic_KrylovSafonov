# Independent audit of HGR27 Gaussian moments and product remainders

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/root_hellinger_gaussian_moments_and_product_remainder.md`,
HGR27 v1, blob `90184ee0d7a21d7126e0ba295e4a369244dd2609`.
Result: **NO_GAP_FOUND** at the stated moment/small-mark/product scope.

The posterior Gaussian tail bound HGR1 follows exactly from two
different upper bounds: total affinity H and Cauchy--Schwarz between
the colored densities followed by conditional Jensen. The latter is
bounded by the square root of an ordinary Gaussian tail, with the
actual colored masses retained. Layer cake at a structural multiple
of `sqrt(log(e/H))` gives HGR3, uniformly for the declared bounded
exponential-weight parameter. No latent phase moment is used.

The paired small-mark Taylor expansion has the correct quadratic
coefficient `(1/2)int ww^T q nu`. Its fourth derivative is evaluated
on the ORIGINAL Gaussian, whose shifted likelihood contributes
`exp(a_b |Z|)` and a bounded factor on the declared a_b range.
The four leverage powers and the full small-ball fourth moment
give `b^(4-sigma) theta^(-2) R^(-sigma)`. Conditioning the actual
Gaussian noise against the same original colored prior, and then
using the exact Hellinger first variation, gives HGR7. This argument
does not replace the observation by an inflated Gaussian kernel.

With theta proportional to `b^(2-sigma)`, the two substitutions in
HGR8 are exact: the remainder coefficient is `C b^sigma/r` and
the exponential tilt parameter is `C b^(sigma/2)`.

For conditionally independent copies with the same original common
color, the joint densities and their affinity factor exactly. A
single block's linear source or remainder pairs to its one-copy
Hellinger pairing multiplied by all other affinities. Independent
covariance differentiation is essential and is retained.

Common Gaussian garbling proves `H_j<=H_max`, and ordinary
Cauchy--Schwarz gives `H_max^2<=B_max` for total mass at most one.
The decorated factor
`x log(e/x)^m exp(C a sqrt(log(e/x)))` is bounded on `(0,1/2]`,
including its zero limit. Leaving the other k-1 affinity factors
therefore proves HGR12. At k>=3 they contain at least H_max squared,
so the ORIGINAL linear Brier budget pays every fixed logarithmic
power and the displayed subpower exponential. This gives HGR13
with no hidden small-affinity constant.

Finally, the lag change of variables is `|dr|/r=sigma dz`.
Consequently HGR15 is exactly the corresponding integrated physical
remainder cost, with its same physical/birth weights. The hypothesis
that Gamma_max belongs to the actual SFF family is necessary and
is explicitly stated. It is not inferred for an arbitrary covariance
domain or a different source.

The remaining full mark currents, changing labels, block leverage
clock, covariance sides and coarse scales remain open. In particular,
the small factor b^sigma alone does not compare against a coarse
face whose covariance may shrink when b is reduced. No full-tail
Hellinger receiving-gain finiteness is asserted or needed for this
small-mark theorem. This audit certifies the scoped remainder gain,
not a complete tensorized native contradiction.
