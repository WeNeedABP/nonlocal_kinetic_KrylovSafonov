# Independent check of the almost-every-time spatial Frostman deduction

Date: 2026-10-27. Reviewer: `/root/final_actual_law`.
Verdict: **NO_GAP_FOUND.** Frozen candidate
`almost_every_time_spatial_frostman_20261027a.md`, 5538 bytes,
blob `83261773228dd5619a720576bc5ec6c7261f8c29`.
The complete candidate and its inherited TVB1--TVB6 source were read.

TVB's integrated concentration-function bound is uniform over slab
centers. Multiplying its dyadic radii by 2^(n eta), eta<theta, yields a
summable expectation. Tonelli therefore gives a finite measurable
Frostman constant at almost every time. Dyadic monotonicity then gives
one bound simultaneously for all radii and all centers; it does not
exchange a time supremum with an integral. Rational centers suffice:
an open slab at a real center is the lower limit of slabs at rational
centers, so their countable supremum gives the same concentration bound.

At each such time the ball-cover argument excludes all sets of zero
eta-dimensional Hausdorff measure. Taking a countable sequence eta
increasing to theta permits every set of dimension strictly below theta,
including sections chosen after the law is fixed. Borel spacetime
measurability then justifies Fubini for arbitrarily moving sections.
Initial-tag sublaws are dominated by the uncolored law, so the same
zero-mass conclusion applies to either nontrivial conserved tag.

For the fixed-rate reset extension, decompose a terminal slab event into
the no-reset branch and its last-reset branches. At any reset stopping
time, the bounded no-reset likelihood on the remaining interval preserves
the original stable kernel bounds. Conditional TVB is uniform in the
received velocity. Summing over reset times costs at most the compensator
q ds; it does not require that original future motion be independent of
the clock. Thus the additional integral is bounded by
Cq integral_0^t min(1,r^(sigma a)(t-s)^(-a))ds, finite because a<1.
For t<=1 it is bounded by the stated factor C(1+q) times the original
terminal-slab rate.

The velocity-excursion proof gains only the probability qh of a reset.
In TVB's time-pair estimate this adds qH before the square root, or
sqrt(q) r^(1/8) with H=r^(1/4). TVB's exponent theta is smaller than
1/8, so this is absorbed for each fixed q. All ensuing constants may
depend on q, as explicitly stated. No uniform trace under diverging
reset rates, density of spatial receiving laws, or overlap is inferred.
