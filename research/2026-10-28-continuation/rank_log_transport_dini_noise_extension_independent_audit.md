# Independent audit of the logarithmic-noise-moment extension

Date: 2026-10-28. Reviewer: `/root/audit_row`.

**CANDIDATE_VERSION:** `rank_log_transport_dini_noise_extension.md`, blob
`4edb8c5cea96a4e51bebc82d3a9669dc273392f8`.
The earlier `9f5361ee806f08aaacb8dba2d32f981f91dd7390` was superseded
by this version's explicit stable-tail proof.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Independent full read and direct
reconstruction of LDN1--LDN2, together with LDB at frozen source
`77bbb229a15e1a8fba87e97ccff2d449c7209c28`.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Finite logarithmic noise moments in
the same-time subcoupling-to-Bayes-Dini implication, stable noise, scale
changes, and extra observations. The physical observation must contain
the exact independent additive spatial statistic specified in the note.
The weighted-law restrictions remain. No arbitrary drift removal,
coefficient-defect estimate, or communication result is proved.

**VERDICT: NO_GAP_FOUND** within this scope.

## Capped crossing probabilities and summation

The random-grid crossing probability is at most both one and
`2^n |x-y|_1`; hence it is at most their minimum. For the level assigned
to `4^(-(n+1))<h<=4^(-n)`, it is bounded by
`min(1,2^(-n)|G|_1)`. This uses the upper endpoint of the h interval,
so integrating costs only its fixed logarithmic length.

For `0<=a<=1`, the sum over `n>=0` equals `2a`, bounded by a
constant times `log(2+a)`. For `a>1`, there are at most
`1+floor(log_2 a)` terms equal to one, followed by a geometric tail
bounded by two. This proves the bound by `C log(2+a)`.
Tonelli then replaces the noise first moment by its logarithmic
moment. The same LDB impurity budget pays the remaining terms.

If the noise has no density, the two noisy finite measures still have
a well-defined common-part mass, equal to the minimum binary error.
The grid-classifier bound applies directly. For precision, measurability
in h of this mass follows from the countable-algebra characterization
of total variation on the standard Borel time-space domain: the noisy
measures form measurable kernels in h, and total variation is a
countable supremum of measurable finite-partition expressions.
Thus the Dini integral is meaningful without a density as well.

## Stable noise and the exact observation scope

For a symmetric isotropic sigma-stable process, split the Levy measure
at `R/2`, `R>=1`. The expected number of larger jumps is `C R^(-sigma)`.
The independent compensated smaller-jump part has second moment
`C R^(2-sigma)`. On the event of no larger jump, the full value equals
that centered part, since symmetry cancels the truncation drift.
Chebyshev and the larger-jump count give `P(|G|>R)<=C R^(-sigma)`.
Integration at exponentially growing thresholds proves the finite
logarithmic moment. Norm equivalence replaces Euclidean norm by the
one-norm without changing finiteness. This proof needs no heat kernel
estimate and works for all `0<sigma<2`.

The substitution `r=h^beta` gives exactly the factor `1/beta` in
the logarithmic scale integral. A fixed multiplicative spatial scale
can instead be incorporated into the noise variable; its logarithmic
moment remains finite.

The expected conditional variance decreases under extra observations
by the conditional-variance identity. Bayes risk also decreases because
the old classifier remains available. Therefore a full phase observation
inherits the spatial estimate when its spatial statistic is literally
`X+h^beta G` with the stipulated independent noise. An unobserved
`hV` term is not removable by this argument; recovering an appropriate
statistic from the actual joint observation requires a separate
identity. The source explicitly retains that restriction.

No whole-velocity unweighting, Shannon-entropy bound, or arbitrary
coefficient covariance comparison follows from LDN alone. No material
gap or required repair was found.
