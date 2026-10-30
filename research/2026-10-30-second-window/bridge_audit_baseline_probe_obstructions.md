# Independent audit: common-baseline and likelihood diagnostics

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Sources:
- `geometry_common_baseline_finite_probe_obstruction.md`, Git blob
  `c82d402552d64d6f30843571d0256bb28edae37f` (CBF).
- `geometry_bounded_compensator_likelihood_loss.md`, Git blob
  `f78e47437432aafdfca3751d6c19458ee6a2ee05` (BCL).
Status: **NO GAP FOUND in these stated diagnostic results.** Their
static/count examples are not kinetic counterexamples.

## CBFA1. Exact measurable occupation separator

For a baseline with I=chi(t,X_t) on occupation measure, every absolutely
continuous law has the same zero tag error. Keeping the same initial
joint law therefore fixes the expectation of the initial scalar
potential A_chi, so E_Q F_chi=-E_mu A_chi exactly.

Under the scalar kinetic comparison law, the position noise is the
stochastic integral of (t-r)dL_r. Its characteristic exponent is the
stable exponent times integral_0^t (t-r)^sigma dr, namely the displayed
t^(1+sigma)/(1+sigma). Its characteristic function is integrable and
provides a continuous density. Strict positivity also follows directly
from the positive finite-channel jump component on a physical interval
separated from t; convolution with the remainder preserves positivity.
Mixing over any nonzero initial tagged measure preserves positivity.

The scalar tagged position densities h_0,h_1 thus have positive overlap
for every positive time. On a compact time band bounded away from zero,
a common initial compact carrying positive mass of both tags gives a
uniform lower density on a common spatial compact. Hence

    E_mu A_chi >= average_t integral min(h_0,h_1)>0.

All expressions are bounded Borel, and the occupation band avoids a
selected-time trace premise. This proves a single exact measurable
separator. It does not show that this payoff belongs to the fixed
finite smooth scalar-forward probe class.

The terminal-null-set example in CBF2 is consistent: an indicator
supported on a Lebesgue-null set is killed at every strictly earlier
scalar heat time, while an unrelated singular baseline terminal measure
can retain it with full mass. A scalar backward extension therefore
cannot silently replace that baseline trace.

## CBFA2. Finite continuous moment matching under equivalent reweighting

For full-support probabilities mu,nu on compact K, remove affine
dependencies of the finite vector F. Its target moment b=integral F dnu
is in the relative interior of conv(F(K)): a proper supporting face
would give a continuous nonnegative defect of zero nu integral, which
full support forces to vanish everywhere, contradicting properness.

A finite selection of F-images has a convex hull containing a relative
neighborhood of b. Small disjoint neighborhoods of their preimages
have positive mu masses; their conditional means stay close to the
selected images by continuity. The perturbed target
b_eta=(b-eta integral F dmu)/(1-eta) stays inside their convex hull
for sufficiently small eta>0. The displayed piecewise-constant density

    r=eta+(1-eta)sum_l lambda_l 1_(U_l)/mu(U_l)

has mass one, the exact target moments, lower bound eta, and finite
upper bound. This proves the constructive lemma, including all finite
or lower-dimensional degeneracies after quotienting.

Applying it separately to two singular full-support tagged baselines
matches any fixed finite continuous family to a common Lebesgue target.
Increasing a uniformly dense countable family forces the tagged
measures weakly to the same target. If the corresponding densities were
uniformly integrable relative to the common singular baseline, a weak
L1 subsequence would instead make the limit absolutely continuous with
respect to that baseline, an impossibility. Thus the example genuinely
exhibits loss of the immutable bit in a weak limit despite two-sided
bounded densities at each fixed finite stage.

## CBFA3. Frostman and noisy-classifier refinements

For the two-digit contraction Cantor set with R>4, the difference
rC-sC has k-level covers of total length at most
C(r+s)(4/R)^k, so it is null. At every placement step, forbidden
translations against the earlier compact copies form a null set.
There is a permitted translation within the prescribed basis interval.
The countably many pairwise-disjoint copies therefore yield disjoint
null Borel carriers with full topological support for both tags.

The weights proportional to 2^(-k)r_k^gamma give
sum weight_k r_k^(-gamma)<infinity, proving the claimed gamma-Frostman
bound. All component measures and hence their mixtures are nonatomic.
The additional factors L_k^(-theta) preserve these properties. Since
L_k is increasing, the tail after N is at most C L_(N+1)^(-theta).
For the finite head, opposite-tag compact sets have positive separation
D_N. Their full-support construction forces D_N to zero as N grows.
Choose N with D_N>=sqrt(r)>D_(N+1). The tail is then at most
C[log(1/r)]^(-theta), and Gaussian misclassification of the finite head
requires |rG|>=D_N/2, of probability at most C exp(-c/r). This verifies
the optional logarithmic risk refinement, for sufficiently small r.

## BCLA1. The bounded-compensator calculation

The normalized Poisson-tail profile U_K starts at zero and has range
[-alpha_K,1]. Its original rate-one backward equation is
partial_t U_K=-Delta U_K, with nonnegative Delta U_K. Under rate one
half the drift is -(1/2)Delta U_K, so the displayed increasing A is
the actual compensator. For large K, Delta U_K<=2, hence A_1<=1
pathwise. Taking the endpoint expectation gives

    E_(1/2) A_1=[P(Poi(1)>=K)-P(Poi(1/2)>=K)]
                                      /[1-P(Poi(1)>=K)]
               ~alpha_K.

On [0,1], convexity gives e^(cA)-1<=(e^c-1)A, and A^p<=A for p>=1.
Thus every displayed exponential-moment increment is O_c(alpha_K),
a stronger fact than a uniform tail bound.

The fixed likelihood from rate one half to rate two is
Z=e^(-3/2)4^(N_1), with every finite moment. Under rate two the drift
of U_K is +Delta U_K, so E_2 A_1=(1/2)E_2 U_K(1,N_1). The ratio is
therefore exactly

    E_2 A_1/alpha_K
      =(1/2)[P(Poi(2)>=K)/P(Poi(1)>=K)-1]
      ~e^(-1)2^(K-1),

which diverges. The fixed-mean Poisson-tail asymptotic follows by
bounding successive term ratios by c/(K+1). This verifies the factor
one half and the sharp-order failure.

## Exact scope

CBF shows that common-label equivalence alone does not extract a finite
continuous separating family. BCL shows that even pathwise bounded
compensators with all exponential increments O(alpha) do not preserve
O(alpha) under an unbounded fixed likelihood with all moments. These
are precise failures of proposed abstract passages; they do not
disprove kinetic regularity. ULC improves matching-law approximation
inside each one fixed-cost class, while FPS still has a family-dependent
cost. A uniform density/entropy or comparable joint estimate would
be an additional input, not a consequence of these diagnostics.
