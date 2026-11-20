# Independent audit of PFK35

20 November 2026. Auditor: `/root/envelope`.

Candidate: `../notes/alternative_primal_feature_contact_kernel_and_compactness.md`,
exact Git blob `08adde14771b96c0d5b1f31801d25a60a533fb3a`.

**Verdict: NO_GAP_FOUND in the explicitly fixed-curvature,
fixed-feature-amplitude auxiliary scope.** The result supplies a genuine
contact probability kernel on ordinary full phase centers, spatial and
velocity `H1` regularity of each of its moments, and strong compactness
of the kernels on the joint center-feature carrier. It does not supply
a physical kinetic path law, a density of the contact image, or native
complementary communication.

## 1. Representation, selection, and contact localization

The common minorant across feature parameters is essential and is
stated. With that convention the full mean-phase minimization is convex
in its center and concave in the feature vector. The feature perturbation
is uniformly bounded by `2 delta`; the declared logarithmic lower tail
and local convex upper bounds therefore confine all supporting normals
and all positive-weight active atoms to one compact. This conclusion
does not divide by an atom's weight.

At a feature differentiability point, fixing any active measure in the
two one-sided parameter comparisons gives the displayed derivative of
the value. Countable Fubini over the product measure consequently gives
all separating moments simultaneously. Equality of these moments
implies uniqueness of the entire optimal probability measure. The
compact moment embedding gives its measurable inverse. No measurable
ordering of individual atoms is required.

For the support bound, take `2d+2` disjoint positive-mass pieces. Their
mass/first-moment vectors in dimension `2d+1` admit a nonzero linear
dependence. Multiplying the original measure by a sufficiently small
piecewise constant signed factor gives two distinct feasible positive
measures with the same full mean. Since their average is optimal, both
are optimal. This contradicts uniqueness and proves the claimed
`2d+1`-atom bound, including affine independence of the positive atoms.

## 2. Exact time/source calculus and full receiving budget

At a fixed classical stage, all relevant competitors remain in the same
legal compact contact neighborhood. Their classical time derivatives
are locally bounded there, which proves local time Lipschitz continuity
of the value even if the exterior minorant has no such bound. A fixed
active representation remains feasible at neighboring times. The two
time comparisons therefore prove the Danskin identity without
differentiating the moving atoms or weights.

Write `p=grad Gamma` at a phase differentiability point. At every genuine
contact, `grad(q+R_eta)=p`. The full mean constraint gives
`integral v_a dmu=v`, so

    partial_t Gamma+v dot p_x
      = integral[partial_t(q+R_eta)+v_a dot p_x] dmu
      = integral YR_eta dmu.

The cancellation uses `Yq=0`. This establishes the source identity on
ordinary `dt dz dpi`, without taking a time-derivative trace on a graph
in a different set of coordinates.

At a genuine contact, the full original-row operator separates exactly
into envelope positive curvature, negative curvature, and the original
nonnegative receiving gap. Convexity of `Gamma` bounds the near-mark
negative curvature of `K=Gamma-q` by a quadratic. The signed lower-tail
bound and compact contact levels bound its entire far negative part.
Thus the negative term has a uniform finite bound in this fixed scope.
Integration of the resulting one-sided transport inequality against a
compact nonnegative test proves the positive curvature/receiving budget
and the local `L1` source bound. No operator is applied to an untruncated
quadratic tail. Subtracting the smooth feature from `K` retains the exact
unperturbed original receiving gap, with the asserted `O(delta)` curvature
correction.

## 3. Mixed regularity and compactness

The mixed saddle identity has the correct signs. For a convex center
coordinate and concave feature coordinate, the term
`-u_rr u_ss` is nonnegative. The cutoff terms contain only locally bounded
first slopes and one mixed derivative, so Young's inequality bounds the
mixed derivative in `L2`. Joint convolution in that finite coordinate
pair preserves both signs. Applying this separately to each of the
`2d` center coordinates gives the stated moment `H1` estimate.

Only the selected feature coordinate is enlarged from `[-1,1]` to the
available `[-2,2]` interval. The remaining coordinates retain their
original product measure. Hence there is no comparison of mutually
singular infinite product measures hidden in the cutoff argument.

The one-sided time derivative bound, local phase slope bounds, and
bounded value levels give uniform local time variation. The feature
Lipschitz bound is summable. Freezing all but finitely many coordinates
therefore makes a uniformly vanishing error, while each finite product
family has uniform translation bounds in time, center, and parameters.
Diagonal finite-dimensional `L1` compactness proves the joint value
convergence.

Coordinate concavity is load-bearing in passing from values to moments.
Its monotone derivative gives the finite-difference estimate with error
`C h^{-1} ||u_n-u||_1+C L h`; endpoint strips cost at most their length
times the common slope bound. This proves strong moment convergence,
not merely distributional convergence of derivatives. A single fast
subsequence handles the countable family. Compactness and separation of
probability measures then give pointwise weak kernel convergence almost
everywhere on the joint carrier. The full barycenter constraint and the
finite support bound are closed under this convergence.

The conclusion is deliberately not a uniform estimate at an arbitrary
feature parameter fixed before the native sequence. The candidate's
almost-everywhere parameter and subsequence caveat is correct.

## 4. Exact limitation

The response equation differentiates the barycentric original source
in an external feature parameter. Its right side is not a physical
phase divergence, and its `L1` source bound is not a total-variation
bound on that parameter derivative. The stated one-coordinate smoothing
estimate pays the derivative by `h^{-1}` and is consistent with the
displayed square-root time modulus.

The finite-simplex diagnostic correctly shows that smooth moments,
generic uniqueness, and the full mean-phase constraint permit an atomic
image measure. It is explicitly geometric and does not claim the full
original kinetic equation or the native complementary pair. No target
conclusion is obtained by deleting those extra requirements.
