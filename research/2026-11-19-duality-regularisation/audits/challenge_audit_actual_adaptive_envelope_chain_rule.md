# Independent audit: actual adaptive-normal envelope maximum gap

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/duality_actual_adaptive_envelope_chain_rule.md`,
Git blob `2c16ebffa3b13144ac117bfb19867b119ac20687`.

Outcome: **NO_GAP_FOUND for the stated conservative characteristics
and fixed observation scale.** The complete candidate was read.
The instantaneous input was derived by this auditor and separately
audited by root and duality; the present review independently checks
the new nonsmooth-envelope passage and actual-law conclusions.

## Uniform observation and test continuity

At each fixed forecast position, the normal projection of the full
Gaussian observation is exactly the scalar observation, and the
normal projection of the isotropic Bessel law has the same scalar
shape and rate. The common measurable projection therefore contracts
the TV differences of both full observed densities. Combined with
the bounded perspective derivatives, this proves (E8) uniformly
over all normal fields. Uniformity in a compact forecast interval
follows from joint continuity of the full observation in the prior
and forecast and tightness of the priors; no velocity is differentiated.

For (E9), regard the normal as a finite-dimensional unit parameter
before substituting its Borel output field. Gaussian and smoothed
Bessel kernels are jointly continuous and bounded on output/source
compacts. A fixed positive amount of the limiting prior lies in a
source compact, giving a uniform positive denominator on compact
`(c,y,s,e)` sets. Thus the ratios converge uniformly there. In the
pullback tests, source derivatives act only on Gaussian means.
Moving `J` onto the scalar source kernel in beta supplies integrable
derivative envelopes uniformly over bounded source translations and
all unit normals. Output truncation followed by these envelopes
proves the claimed local uniform convergence, including source
derivatives through order two. The arbitrary measurable normal
itself is never differentiated.

## Finite maxima and partition inequalities

The same finite family is used at every forecast parameter. Hence
free flight shifts that parameter exactly even after taking the
maximum. Differentiating the compact forecast weight at the VALUE
level gives (E13) and its `sqrt(10)` deficit estimate. No derivative
of an active maximizing index is present.

An endpoint-active index gives precisely the upper inequality
(E17). Its selected individual functional has the exact positive
segment formula (E18), with bounded derivatives on the ratio cone.
The finite retained-jump free-frame law has the weak finite signed
source (E16). This is sufficient to pair every bounded continuous
segment test; a TV-norm derivative is unnecessary.

On compact time intervals the free-frame curve is TV continuous,
and the physical curve is narrowly continuous. The uniform test
continuity just checked replaces segment priors and endpoint times
by the current ones on a source compact. Tightness of the finite
absolute source measure in time and phase pays its complement.
An endpoint-active index need not converge: the uniform functional
continuity ensures its current deficit is at most the current
finite-max deficit plus the uniform vanishing error (E19).

After this passage the free-frame jump maps to `(0,w)` under the
CURRENT free map. The pointwise instantaneous estimate therefore
applies to the current source and its original predictable row.
Restoring the omitted core only in the estimate costs
`C_h M Lambda r^(2-sigma)`, by the uniform paired-test bound.
This proves (E20). The separate explicit time increments converge
by the exact free-group derivative, proving the asserted upper
chain rule. A beginning-active index gives the reverse partition
bound; the absolute paired-generator estimate is uniform in the
inner cutoff and the family size. Thus (E21) is justified.

## Actual-history and all-normal limits

The truncated paths retain the actual original large marks and
compensator. Evenness cancels every removed bounded annular drift,
and the omitted small martingale has exactly the `L2` difference
bound in (E22). These differences need no initial moment.
Uniform-in-probability path convergence and tightness give the
compact narrow family used in (E8). Endpoints and the bounded
right sides of the finite-max inequality therefore pass to the
original law; the core error vanishes. The actual row is not
evaluated at a changed feedback state.

Finite rational-box partitions with directions from a fixed
countable dense subset approximate every Borel normal field in
the finite forecast marginal measure. A subsequence converges
almost everywhere. Scalar Gaussian translations then converge
in `L1` for every original finite velocity, with their difference
bounded by two. Dominated convergence and the perspective bound
prove sufficiency of this universal countable family. Thus (E24)
and the monotone/dominated passages through (E23) are valid.
The family-independent Lipschitz estimate passes as well.

Finally, the normalized inequality and the threshold in (E5)
give a speed at least `nu_a/(2h)` below the threshold. The stated
barrier comparison allows initial deficits both below and above
that threshold and prevents downward reentry. The fixed-scale
choice `q=2` requires no auxiliary reaction estimate.

The result is consequently an actual-law adaptive-normal maximum
gap with arbitrary initial tails and predictable history-dependent
rows. It remains a statement about Gaussian-noisy forecast
conditioning. The candidate correctly retains the separate
source ledger for killed laws and does not infer an exact-spatial
conditional covariance, density, or target Hölder conclusion.
