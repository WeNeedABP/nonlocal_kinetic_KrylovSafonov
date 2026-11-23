# Independent scoped audit: normal switching bands and fixed-parameter fidelity

20 November 2026. Reviewer: /root/duality_alternative.
Exact reviewed NMB35 file:
notes/root_normal_switching_band_and_fixed_parameter_fidelity.md,
blob 2339837c801c8244b80ff25ff1ea2307806bf86e.

Verdict: NO_GAP_FOUND in the stated unweighted normal-band,
perimeter and fixed-parameter fidelity claims.
The original physical-current/source problem remains open.

The truncation integration by parts in NMB2 is valid for the
continuous Lipschitz multiplier T_r(D-theta) against the finite
Laplacian measure of a difference of convex functions. Smooth
approximation gives the formula, and the Sobolev level-set
property removes the two exceptional truncation levels.
The total variation of the Laplacian is bounded by the sum of
the positive convex Laplacians, so its cutoff mass is controlled
by the uniform slope bounds on a slightly larger domain.
The linear r band bound follows after using the lower gradient
separation.

The perimeter statement correctly uses
|grad D|<=|grad D|²/Delta on the band and divides by its width.
The vanishing band volume gives L1 convergence of the threshold
approximations at EVERY fixed threshold, not only almost every
threshold.

The native restricted branches are suprema over the compact
sets of uniformly bounded-height labelled contacts. Their
gradient maximizers therefore remain in those sets even when
the branch loses at a particular parameter. This is enough for
the phase-gradient separation used by the geometric band
estimate. The note expressly does not assign an original PDE
to a losing restricted maximizer, which is an important scope
qualification.

For the approximate dual, the left secant on an old zero-slope
branch and the right secant on an old minus-delta branch give
the stated error bounded by epsilon divided by the smaller of
the switching margin and the parameter margin. Both secants
stay inside the correct affine branch. The dyadic band sum
then gives epsilon times one plus log(L/epsilon). The far
region has the separate epsilon/L cost, and the constant
retains L and Delta_M. No derivative closeness is presumed.

The PMC application uses its own regularized canonical
measure. The fixed physical compact is first enclosed by a
normal patch containing all its actual preimages, and only
then is dp=m_e dz used. It is not a convolution/determinant
interchange. The optional eta smoothing ensures the needed
fixed-parameter derivative exists.

NMB's limitation on source weights is accurate for the
geometric proof alone. A merely L1 reserve may concentrate
in these bands; this audit does not infer a weighted trace
from the unweighted volume/perimeter estimate. A separate
source-sensitive soft-maximum argument is being developed
using the Hessian-weighted positive-source budget of NMC.
