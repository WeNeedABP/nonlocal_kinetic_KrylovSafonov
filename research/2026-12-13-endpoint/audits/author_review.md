# Review record · 13 December 2026

The main results are sufficient conditions for the original estimate
under the local classical convention in
[O, §1](../../2026-12-13-characterization/proof/overlap.tex).
I checked the verbatim target against the launch text (Git blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`) in the verified parent
tree. Some reviewers had only the complete copy in the packet in
their sparse working directory. The navigation check compares the
marked blocks, including the encoded spaces. The annular rules
are in the observation test, with additive stable noise at all
scales. No annular restriction or extra regularity of the original
kernel was introduced.

Reviews here are by separate AI agents. They are written mathematical
checks, without formal verification or external peer review. I also
checked the arguments, parameter translations and application of the
hypotheses. The papers use earlier theorems with their own proofs and
reviews. There was no fresh independent certification of the entire
branch. The working notes are not used as black boxes.

## All ratios

The operative [endpoint proof](../proof/endpoint.tex) is blob
`7653f4d78b71301fa61f129ef9e7995975aae11b`. The
[whole argument](poly_audit.md), [local tests](poly_heat.md) and
[probability and geometry](poly_prob.md) received NO_GAP_FOUND
in separate fresh contexts on the [second packet](../versions/audit_packet_v2.md).
The later [packet](../audit_packet.md) adds the numerical addendum.
These two packets have the same endpoint proof.

The first [draft](../versions/endpoint_v1.tex), blob
`31022e78537ffee9169252b6a9b801e0b66b6ebb`, used one test per
child and had an exponentially small sufficient range. Its
[full](end_whole.md), [geometric](end_geom.md) and
[equation](end_pde.md) reviews identified a locator in [T] and
the need for care bounding the artificial matrix in the weak
equation. Use the explicit factor $d^2$ and §6 of [T] in the
current proof. The earlier verdicts do not certify the present
proof. Archived versions retain their original text, including
relative pointers interpreted from the original locations.

**Author reconstruction.** Condition on all shifts to telescope
the determinant power over the actual descendants. The defect
includes mass invisible to the occupation measure, controlled
by the trace difference. With the point fixed instead, the shifts
give independent face distances. Both estimates apply on the joint
space by integration. The cap on the change of the predictor
ensures a uniform contraction of charts even for large condition
numbers.

At admissible cells the local heat equation has a matrix error
controlled by an $L^2$ Hessian and a quadratic error tested against
a bounded Hessian. Select grandchildren by mass relative to volume.
On every full child their total volume fraction is at most
$b^{-1/8}$. The time-averaged Gaussian has summable first derivative
variation, including both time faces. Its integral against the union
is small by the cube mean inequality. The Hessian of the smoothed
indicator is bounded by $8/l$ times the square root of the
smoothed probability, using a centered Gaussian quadratic form
against an arbitrary unit Frobenius matrix. This permits absorption
of half the unknown maximal probability. The remaining cost is
linear in the determinant defect. Iteration over each parity and
telescoping tile determinants give a loss of $1/4$ in the time scale.
The phase smoothing loss is $3/4$ in velocity scale, sufficient for
$1<q<4/3$ close enough to one.

[Directional entropy, §§6–7](../../2026-12-13-explicit/proof/directional.tex)
uses this gain for compactness and a marked background jump for
positivity. Each observation includes its time. Two strongly
converging nonnegative densities with positive limits almost
everywhere have positive limiting common mass. [O] supplies the
implication for bounded classical solutions with full receiving
tails. The first usable scale, exponent and constant can depend
on the ratio, even though the interval does not.

## Moving covariance and the simpler criterion

**GAP_FOUND** in the [first draft](../versions/gramian_v1.md),
blob `860f9ad4b1a26cf38aeac081788e4a1adf40a758`, in the
[first packet](../versions/audit_packet_v1.md). The second sum in (7)
uses two radial integrals. In each, cancellation of the linear normal
term and division by the radial variable leave the power $2m$.
The denominator must be $2m+2-\sigma$ after integrating against
$\Delta z^{1-\sigma}dz$. The old upper bound 0.0107 is false.
This invalidates that proof from (5) onward, including its unrounded
criterion. The endpoint proof uses none of these numerical estimates.

**NO_GAP_FOUND** after revision to
[the current proof](../proof/gramian.md), blob
`e91fca66b978161241e1228f316e9fe748ff0010`. The parameter is
now $57/25$, the second bound is 0.0109 and the constants downstream
are recomputed. The [whole review](gram_whole.md) and
[adversarial review](gram_stress.md) cover the correction. See also
[exact checks](../code/verify_gramian.py) and [output](../code/verify_gramian.txt).
The typeset version preserves the mathematical formulas. The Markdown
source identifies the precise audited version.

The [addendum](../proof/clean.tex), blob
`bbeb810afcb5e6a205396a8e1dd3957e99e4cb19`, received NO_GAP_FOUND
in a [fresh full review](clean_audit.md) and an
[independent arithmetic review](clean_arithmetic.md). Its first
branch uses [pairing](../../2026-12-13-explicit/proof/pairing.tex).
The second branch is needed only for $0<r=(1-s)/s<1/2$,
which lies inside the range of the corrected radial estimates.
The inequality for the absorption coefficient remains strict at
the stated boundary. The change of parameter occurs before the
choice of $q$ in the integration step.

The [forward differences](../code/verify_clean.py) and
[direct rational expansion](../code/clean_independent.py) agree.
See [signs](../code/verify_clean.txt) and
[all coefficients](../code/clean_independent.txt). I reran all
three Python programs with assertions enabled. The finite tests
establish polynomial inequalities on intervals by substituting
$r=(u+vt)/(1+t)$, not by sampling the original inequality.
For the intersection, the positive root satisfies
$8dr^2+(9d-4)r-4=0$, and evaluation at $4/(9d)$ gives
$-16/(81d)$. Thus $3/2+8/(27d)$ is strictly below the crossing.

**Limits of the result.** These proofs establish no necessity away
from the previously known counterexamples. The two-particle formula
and the critical ratio describe the boundary implicitly. No
connectedness of the failure set follows from the shape of these
sufficient conditions.
