# Independent audit: directional deficit and posterior hyperplane spread

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/root_directional_deficit_and_posterior_spread.md`,
Git blob `077a7a8085ac5b6ba6514fa86e40f015aefa9e65`.

Outcome: **NO_GAP_FOUND in the geometric lemma and its conditional
actual-law corollary.** The complete candidate was read. The final
corollary still requires the separate adaptive maximum-gap theorem
specified in its premise.

The scalar point ratio bounds give
`integral r^2<=C r0^2 epsilon` and
`k0 r0 epsilon=(2pi)^(-1/2)`. Consequently both terms of the
point test have size `O(C0)`. For its second derivative, the
Gaussian estimate `|phi''|<=C epsilon^(-2)G_(2epsilon^2)`
and probability convolution give `||k''||_infinity<=C
epsilon^(-2)k0`: indeed `J G_(2epsilon^2)` is an additional
Gaussian convolution of `k`, so its maximum is no larger than
`k0`. Multiplying by the displayed integral of `r^2` preserves
the correct normalization. The alpha term is bounded using
`||phi''||_1 ||r||_infinity`. Thus (G5) is uniform under
`m epsilon^2<=1`, without a reciprocal-potential logarithm.

The point test is even, equals the point maximum at zero, and
is everywhere at most that maximum by convexity and translation
of the point prior. Taylor's formula and the global bound
therefore give the nonnegative truncated quadratic deficit
(G3). The supporting-hyperplane inequality at any translated
point prior then yields (G6) for arbitrary probability measures.
All tests are bounded; no moment is needed for this step.

The forecast disintegration (G7) is a probability kernel with
strictly positive marginal density. The scalar Bessel operation
acts at fixed forecast position, so homogeneity gives (G9)
fiber by fiber with the original conditional velocity, before
the added scalar Gaussian noise. Taking the supremum over
normal fields on the functional side has the correct direction:
its deficit is the infimum of the directional deficits. Joint
measurable near-minimizers of the truncated spread can be chosen
from a countable dense set of normals and centers. The integrals
are continuous in these parameters by bounded convergence.
Thus (G11) follows without assuming that a finite center
minimizer is attained.

Under the explicitly separate maximum-gap premise (G12),
`F_delta/C0>=1/sqrt(2)` gives (G13). Since the spread lies
between zero and one, a mean at least gamma forces mass at
least `gamma/(2-gamma)` above `gamma/2`; the displayed simpler
lower bound is valid. On that set every normal and center
has the stated truncated spread. When second moments exist,
choosing the conditional mean and using that the truncated
square is no larger than the full square proves (G14).

The conclusion concerns Gaussian-noisy forecast posteriors and
a structural good fraction at the specified scale. It supplies
neither an exact-`X` conditional covariance bound nor a negative
pressure moment. Those distinctions and the moment condition
for the covariance corollary are correctly retained.
