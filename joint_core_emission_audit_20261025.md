# Whole review of the joint-weight core and stopped-emission interface

CANDIDATE_VERSION:

* `joint_weight_core_persistence_20261025.md`, whole-file blob
  `d86cd4a07d12ca1c0ccff61dee5d3648b0e4fadc` (JWP1--JWP4).
* `joint_weighted_odd_center_20261025.md`, whole-file blob
  `7b25f6ba0fcc2b792e0ab3db79710a84a4f61558` (JOC1--JOC4).
* `stopped_core_emission_20261025.md`, repaired whole-file blob
  `f6d4762c467ba7ad8d475da0f179fc1f2c70845e` (SCE1--SCE3).

The reviewer read the complete three files, including their limitation
sections, and verified the hashes from local bytes. The initial SCE version
was `521feecbfa5d5dd94863cac6b0c3e370e87150fe`; its boundary-law scope was
clarified during this review as described below.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:

Manual reconstruction by the separate worker `/root/compactness_rigidity`
at the parent's request. The reviewer shared the research context, previously
authored the compact-score RKC precursor, and separately reviewed AEB1--4.
The three authors confirmed their frozen versions. This was not a
fresh-context or formally independent review. No proof assistant or numerical
certificate was used. The reviewer did not infer correctness from earlier
review labels.

SCOPE_CHECKED_AND_NOT_CHECKED:

Checked the all-dimensional positive joint-weight estimates for every
`0<sigma<2`; the full and symmetrically truncated upper generator bounds;
the compact-product negative collision bound; the exact score and local
root; its spatial and material derivative estimates; relative denominator
and ratio variation; common-time chain rules; first-exit continuation after
an actual annular anchor; and compensation for the resulting future window.
The lower bound and the absence of coefficient regularity remain exactly
as stated in the sources.

Actual forward laws satisfying the specified weak equation and a predictable
selected local root are hypotheses, not constructed by this audit. Only
bounded hazard killing and first-large-jump killing are allowed in the
reference law. A receiving path can additionally be stopped at the PDE
domain boundary. A reference law itself killed at an arbitrary spatial or
velocity boundary is excluded. No global uniqueness of weighted roots,
all-scale branch count, collar occupation bound, projected occupation
estimate, or target Holder estimate is included.

VERDICT: **NO_GAP_FOUND for the complete stated interface at the repaired
frozen versions above.**

ISSUES:

The original SCE2 interior-killing paragraph could be read as applying the
relative denominator estimate to a boundary-killed reference law. That
interpretation is unsupported: the reference measure then has an additional
boundary loss measure, and an interior collar for the one receiving path
does not control other particles' losses under the everywhere-positive
joint weight. Those losses can enter the time derivatives of `M,Z,F`.

The SCE author explicitly repaired the paragraph. In the reviewed version,
the smoothed fields use the global reference law with only its allowed
bounded/large-jump killing; the receiving path alone is additionally stopped
at the domain boundary. The paragraph expressly excludes the different
boundary-killed reference law. The reviewer checked the replacement and the
new hash. No unrepaired material issue was found in this scope.

MOST_FRAGILE_STEP_RECONSTRUCTED:

## 1. The far receiving tail is controlled relative to the positive weight

Let

\[
 F(a)=(1+|a|^2)^{-m},\qquad d<2m<d+\sigma.
\]

For `|a|=R>=2`, split the absolute centered-difference integral at
`|w|=R/2`. Taylor's formula on the inner part gives
`C R^(-2m-sigma)`. On the outer part, base terms and receivers with
`|a+w|>R/2` have the same bound. On the remaining receiving region,
`|w|` is comparable to R, so its contribution is bounded by

\[
 C R^{-d-\sigma}\int_{\mathbb R^d}F(y)\,dy
 \le C R^{-d-\sigma}\le C R^{-2m}.
\]

The first inequality uses `2m>d`; the last uses `2m<d+sigma`.
Bounded `a` is handled by bounded Hessians and the stable tail. Thus the
absolute centered integral is at most `C F(a)`, with no angular or base
regularity assumption on the coefficient.

At spatial offset z, set `A=1+|z|^2/delta^2`. Scaling the velocity width to
`r sqrt(A)` gives

\[
 |L W(z,a)|\le C\Lambda r^{-\sigma}A^{-\sigma/2}W(z,a)
              \le C\Lambda r^{-\sigma}W(z,a).
\]

The proof is by an absolute integral, so symmetric truncation preserves it.
For the compact product `H=psi(a/r)W`, a distant base `|a|>4r` receives
only from `B_(2r)`. The incoming bound is
`C Lambda W_0 r^d |a|^(-d-sigma)` for H, and has one additional factor r
for its score Xi. Division by the proposed relative bounds leaves

\[
 C s^{-d-\sigma}(1+s^2/A)^m\le C s^{2m-d-\sigma},
 \qquad s=|a|/r>4,
\]

which is bounded. Thus far velocity mass is genuinely included rather than
discarded by the compact numerator.

## 2. The whole-product score supplies exactly the needed stationarity

For `Xi=-r^2 grad_a H`, differentiation of the center gives

\[
 F=\int\Xi\,d\mu=r^2\nabla_b Z,
 \qquad D_bF=-\int D_a\Xi\,d\mu=-D.
\]

Both derivatives of psi and derivatives of W are present. Near zero,

\[
 \frac{D_a\Xi}{W}=2(c_\psi+m/A)I+O(|a|^2/r^2),
\]

uniformly for `A>=1`. A nearly total weighted core therefore makes
`D>=cMI`; the outside part has norm at most `C epsilon_0 M`.
Posterior comparability under a small shift of b follows from
`|grad_b log W|<=C/r`. It keeps this strict inequality on the proposed
small center ball. The bound on F at its center and strict concavity of Z
then place its local maximum in the interior and give the claimed nearby
root and local uniqueness. This does not assert uniqueness among distant
clusters.

At fixed z, Xi is odd in a. The centered score increment at zero is
identically zero for every even kernel. Holding the actual coefficient
fixed and translating only the test gives

\[
 |L\Xi(z,a)|\le C\Lambda |a|W_0r^{-\sigma}
 \quad\text{for }|a|\le\gamma r.
\]

For small increments this uses the third derivative of Xi and integration
of `|w|^(2-d-sigma)`; for increments above r it uses the bounded first
derivative and the stable tail. It does not differentiate or compare
coefficients at different base states.

Differentiating the exact root equation gives the material numerator

\[
 D(\partial_t+b\cdot\nabla_x)b
 =\int\{L\Xi-a\cdot\nabla_z\Xi-q\Xi\}\,d\mu.
\]

The core transport term has two small factors, hence is bounded by
`C gamma^2 r^2 M/delta`; the outside portion costs
`C epsilon_0 r^2 M/delta`. The odd-score estimate gives
`C Lambda(gamma+epsilon_0)r^(1-sigma)M`, and bounded killing gives
`C Q(gamma+epsilon_0)rM`. Division by the positive matrix D proves JOC3.3.
The spatial derivative follows from the same root equation and the
corresponding `grad_z Xi` bound.

## 3. Relative denominator variation and negative numerator variation

The joint structure supplies

\[
 |a|\,|\nabla_zW|\le C(r/\delta)W.
\]

Consequently the full chain rule along an actual path and an AC center is

\[
 \dot M=\int[(V-v)\cdot\nabla_zW-\dot b\cdot\nabla_aW
                      +LW-qW]d\mu.
\]

If `|V-b|<=A_0r` and `|dot b|<=B_0 r^(1-sigma)`, every term is bounded
relative to M by the expression in JWP2.4. No velocity moment is used.
The analogous absolute estimate for Z is relative to M, which suffices
to differentiate `R=Z/M`.

In a narrow core, H is uniformly concave on a fixed small velocity ball.
Outside its small-increment region, the positive second difference is at
most `C gamma^2 W_0`. A fixed annulus landing outside the compact numerator
has a negative contribution `-c lambda W_0 r^(-sigma)`. Small gamma and
small outside mass make the averaged collision term negative of order
`lambda r^(-sigma)M`.

At a root, every center derivative in Z vanishes because `grad_bZ=0`
exactly. Its compact velocity support makes the actual-path transport
error at most `C(1+A_0)rZ/delta`. Taking `delta>=Lr^(1+sigma)` with L large
absorbs this error. Bounded killing is favorable. For first-large-jump
killing, the retained generator minus killing equals the full generator
minus the nonnegative removed receiving gain, so the upper damping bound
also remains valid. Its absolute denominator bound instead uses the
retained upper generator bound plus the bounded hazard; these are distinct
arguments and neither drops a source term.

## 4. Common-time regularity and root continuation are sufficient

On compact parameter sets, the joint tests and any fixed finite number of
their parameter derivatives have bounded transport and collision tests.
For example `v=b+a`, and the potentially unbounded a is controlled by the
joint inequality above. Thus the stipulated weak equation supplies local
time AC with values in the parameter `C^1` space and a common exceptional
set of times. This gives a chain rule on the actual receiving path. It is
not an evaluation of arbitrary spacetime-a.e. derivatives along a possibly
singular path. The sources retain this regularity as an explicit condition
when the actual-law construction has not yet supplied it.

On the AEB good event, and before either core or tracking exit,
`|V-b|<(2+3eta)r<3r`. JOC then gives, with fixed structural constants,

\[
 |\dot b|\le Br^{1-\sigma},\quad
 |\dot R|\le C_Rr^{-\sigma},\quad
 |\dot{\log M}|\le C_Mr^{-\sigma}.
\]

Choosing epsilon_time strictly below both
`(theta_2-theta_1)/C_R` and `eta/B` rules out the first two exits over a
window of length `epsilon_time r^sigma`. At a putative branch endpoint,
b has a finite limit, M has the positive lower bound
`exp(-C_M epsilon_time)M_s`, and the root matrix remains strictly positive.
Continuity of the fields and the local implicit-function theorem extend
that same branch. This excludes failure of continuation; no reselection of
a distant root occurs.

## 5. Future good windows are handled before compensating anchor counts

At each scale the annular jump count is finite. Enumerate its jump times
and condition at each complete post-jump sigma-field. The selected root
and the strong-core state predicate were fixed before the annular mark.
The AEB truncated-martingale and jump-count estimates give success
probability at least `3/4`, after allocating `1/8` to noise failure and
`1/8` to additional bounded-hazard killing when needed. The first-exit
argument then makes the future core condition a consequence on this good
event, not an extra event whose probability was omitted.

The final good event implies every prefix good event. Conditional Tonelli
therefore gives an expected receiving duration of at least `3h/4` per
selected anchor. Only then is compensation applied to the predictable
pre-jump state predicate, with the annular mark restriction kept in the
jump integral. The annular intensity lower bound is a fixed multiple of
`lambda r^(-sigma)`; multiplication by `h=epsilon_time r^sigma` gives
SCE3.2. At each fixed scale, a second contributing anchor would contradict
the first anchor's no-large-jump condition. Across scales the continued
roots can differ, so no disjoint-annulus count has been inferred.

SOURCE_AND_HYPOTHESIS_CHECKS:

The complete AEB1--4 dependency was reread at blob
`94dc58c677f4bcdb9c5a8521723debe0fb82a8c2`; its compensator, actual-process,
time-horizon, and receiving-path collar hypotheses were retained. All
calculus needed for JWP/JOC was reconstructed directly above rather than
depending on an unexamined coefficient-regularity assertion. Kernels remain
arbitrary in their base and increment variables, subject only to their
stated evenness and ellipticity. No pair symmetry, density, velocity moment,
global weighted-root uniqueness, or temporal independence was added.

The duration constant depends on the fixed core-threshold gap. In particular
SCE does not allow an outlier error proportional to that gap to be absorbed
without comparing its size to the simultaneously shrinking emission
constant. That limitation and the unpaid multiscale branch multiplicity
are preserved. This auxiliary review does not change the unresolved status
of the exact target.
