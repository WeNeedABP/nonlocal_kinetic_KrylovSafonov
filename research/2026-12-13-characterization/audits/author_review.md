# Verification and reading notes

13 December 2026. Subsequent to commit `2cb76a3d78624fe4f4b9d41282243fbd6dadeb8a`.
This records the scope of the written mathematical checks for the
[combined paper](../proof/characterization.pdf). The original general
conjecture was disproved earlier. The new theorems concern the
characterization, the full modulus, its limiting exponent and parameter
stability. No connectedness result is claimed.

## Frozen versions

| Part and Git blob of TeX | Packet | Separate full-proof readings |
|---|---|---|
| [O](../proof/overlap.tex) `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c` | [O](../audit_packet.md) | [Localization](overlap_full.md), [fixed pair](overlap_stress.md) |
| [S](../proof/spatial.tex) `4f6464c03da8a5a95592284cbe7a1e3478bbe28e` | [S](../spatial_packet.md) | [Comparison](spatial_review.md), [class and endpoints](spatial_proof.md) |
| [L](../proof/scales.tex) `cd13e60cd4953a58d0057ed8f2c594f94790869d` | [L](../scales_packet.md) | [Constants](scales_review.md), [logic](scales_logic.md) |
| [C](../proof/continuity.tex) `2175f5221913269de70158743e090994b8f50626` | [C](../continuity_packet.md) | [Comparison](continuity_review.md), [stress](continuity_stress.md) |

The separate reviewers used fresh conversations in the same AI
environment. All eight reports returned NO_GAP_FOUND within scope.
The work is a mathematical manuscript with AI reviews, without formal
verification or human peer review. Each report gives its own scope.
The packets reproduce the exact target. The release check compares
the marked bytes to the launch and saved target as well as to the
prior checkpoint. The [source index](../SOURCE_INDEX.md) records
actual blob IDs including the reviews. The combined PDF uses the
four individually compiled PDFs and two introductory pages from
[this source](../proof/characterization.tex). Compile each part twice
with pdfLaTeX before compiling that source twice in the same directory.
The constituent PDFs retain their own internal links.

## Author review

**Mode and verdict.** Direct reconstruction by the authoring AI for
the above four versions, with separate scrutiny by the named reviewers.
NO_GAP_FOUND under the local classical convention of O §1. The
following details resolve possible ambiguities raised by the reviews.
The two introductory pages also give the clock reduction, localization
of the jump formula and a mollification check.

* The full variation has range $[0,2]$ on probabilities. Optimizing a
  linear signed test after averaging the binary fields is legitimate
  even though both paths must see the same field. Use original
  pre-state occupation until the first discrepancy. Only marginal
  laws are required for that step. The constant-intensity case omits
  proposals entirely. All clocks in O (1) are absolute.
* After undoing the shear, ordinary time derivatives can grow in
  velocity. First stop in phase balls. The paired generator and
  combined transport derivative are bounded, including for squared
  payoffs. Overshoots are paid with the actual function values.
  Local first derivatives control the transport commutator and
  cutoff terms. This argument does not infer regularity for a
  broader solution concept from pointwise principal values alone.
* In O §3, if $\eta$ is the difference at a grid time and $\xi$
  its survivor after repeated cancellation and restriction, then
  $\|\eta-\xi\|\le E$ with $E$ the total discarded variation.
  The barrier pairing plus the newly discarded variation increases
  by at most $C\Delta(D+E)$. Thus the cumulative boundary cost has
  a Gronwall bound by the same integral of $D$ used to measure
  distinguishability. This is essential to endpoint equivalence.
* In O §5 the uniform moment needed for the excess estimate is
  strictly below $\sigma$. The stopped matched mass is fixed before
  the exponent goes to zero. Matching time and post-velocity leaves
  only a spatial separation which may tend to zero. Dilation needs
  an upper bound on that separation only. For any fixed $b>0$ on
  the good side, the time-one test has strict distance below two.
  At time $1/2$ steer from $be_1$ with background jumps near
  $-4be_1,4be_1$ at $1/8,3/8$. Exclude other large jumps and use
  the remaining half-unit of smoothing as on page two. The positive
  probabilities here may depend on $b$.
* For S, the two disjoint moving tubes give at most $B/4$ for each
  exit restart. Translating the start under each of two common rules
  adds $2mN(b)$, hence $B\le4mN(b)$. The exact-spacing interpolation
  uses a segment in the offset direction, so includes $d=1$.
* For L, the two random Gaussian directions have determinant in
  absolute value at least $1/2$ and their squared lengths sum to at
  most four. This gives the $1/16$ covariance bound. At the cut
  $\tau=a^\theta$, signed error against a smoothed payoff costs
  $(\tau/r)N(b)$ times a fixed constant. Rescaling to a prefix
  of duration $\tau/r$ controls the complementary factor by
  $(r/\tau)N(a)$. Counting dyadic terms gives exactly the allowed
  logarithmic loss. Iterating a fixed first factor and then taking
  the supremum gives a limit including exponent zero. For $\beta_*$
  at the ceiling only the capped terminal quotient is asserted.
* In C, the active lower operator has source $-c$, and the upper one
  has $+c$. Negation at negative excess therefore gives the same
  one-sided estimate. With $e=D^{1/4}$ and $k=e^{-(2-\sigma_+)/2}$
  the doubled-variable cost goes to zero as a power because
  $2\nu/\theta_-<(2-\sigma_+)/2$. Vanishing initial data for $N$
  allow zero extension when the smooth source vanishes near the
  initial time. For $F$ one must instead pay for the shortened
  interval. The imported local uniform bound is [T, Theorem 1](../../2026-12-13-thresholds/proof/thresholds.tex)
  at blob `50b7746bb5cd83f07008a261c2822928fb35a93c`,
  which precedes these tests. The new conclusion for all strictly
  suboptimal exponents is stronger. No stability at the optimal
  exponent is used or inferred.

## Supporting results with their own scopes

The notes below are separate contributions by collaborators in
the same AI environment. Each had a further fresh-context reading
with a NO_GAP_FOUND verdict within its stated scope. The work paths
in these reviews refer to the identical note blobs now in `notes/`.
None is needed for O, S, L or C.

* [Universal contrast](../notes/contrast_new.md) and
  [review](check_contrast.md). The absorption estimate uses the
  paired positive Gaussian square root in phase and the projection
  to time and space. I checked the matrix improvement, the convex
  upper bound on the time integral and the coefficient. Using the
  rounded upper bounds gives `1.001*(0.823+1.84*(0.007+12.5*1.733/256)) < 0.994`.
  The strict inequality at the ratio endpoint matters. Alternatively
  its §§1–5 apply directly to the two starts of O after normalizing
  the lower background by simultaneous phase dilation. The cutoff
  spatial occupations have strongly converging subsequences and
  positive almost everywhere limits on the observation band, forcing
  uniform positive time-position overlap. The original transfer in
  §6 can thus be replaced by O.
* [Order width](../notes/connected.md) and [review](check_orders.md).
  Both equations use the same lower normalization. Rescaling multiplies
  the lower-order operator by the difference power of the radius.
  For the converse the order perturbation is absorbed on a polynomial
  annulus using strictly positive contrast slack. The finite search
  is a theorem about a procedure. No numerical enumeration was run.
* [Two-pulse constraints](../notes/allorders.md) and
  [review](check_allorders.md). Sections 1 and 2 use the small
  tolerance exponent condition in the introduction. The model uses
  an axis-parallel cube, with raw tests before the independent mark.
  Section 3 and the final dichotomy have their own exponent ranges.
  Use a deterministic initial velocity for the covering corollary,
  as in the application. The exclusion assumes positive raw velocity
  occupation at fixed base as depth increases and successful integrated
  classification with that decoder. Equality at $s=3/4$ is unresolved.
