# Independent reconstruction of Lipschitz scalar-phase label rigidity

Date: 2026-10-28. Reviewer: /root/counter_new.
Verdict: NO_GAP_FOUND in the stated auxiliary theorem.
Reviewed source: source_lipschitz_scalar_label_rigidity.md, Git blob
fae0fbd54caf69990a6fc142f924f443295f5abd.
The full source and its frozen MCL input
363d01128a03d183d9a48e0c1bc6c0f41b3305c1 were read.

The proof needs differentiability at just one chosen spacetime point.
A nonconstant Lipschitz function on a connected ball has nonzero weak
gradient on a positive-measure set; Rademacher supplies a point with
nonzero Frechet derivative. A covector cannot vanish on every (1,v)
unless it is zero. Thus the ballistic endpoint gap is h d_*+o(h).
No derivative along the actual random curve is inferred from this
single-point differentiation statement.

The reviewer checked the order of the small parameters: fix velocity
tolerances first using L and |d_*|, take initial spatial tolerance of
order h, and then decrease h. Tagged full phase support gives positive
mass even for that shrinking initial box, while the conditional tube
failure probability is at most C h epsilon_1^(-sigma), independently
of its mass. Actual endpoint errors are at most |d_*|h/16; the middle
third has length at least |d_*|h/6 and remains enclosed by both tags'
endpoint pairs. This avoids subtracting a fixed error from a rare event.

Lipschitz composition with the absolutely continuous spacetime path
gives the precise Lusin-N property needed by MCL2. The Borel classifier
is never differentiated. Its wrong-label values in the common interval
are images of a path-specific time-null set, hence form a null set.
Positive probability of a suitable path for each tag suffices, and the
contradiction concerns the same deterministic interval and classifier.

The constant-phase case is correctly separated and follows directly
from opposite-tag occupation positivity on every open box. The proof
works in all dimensions and on one local patch. It does not imply
that a general Borel label admits the required scalar factorization,
nor that a W1,1 mass CDF has the pathwise Lusin-N property. No such
extension is used in the conclusion.
