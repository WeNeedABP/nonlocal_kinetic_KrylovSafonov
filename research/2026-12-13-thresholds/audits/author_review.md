# Source map and author's verification

**13 December 2026.** I prepared the threshold manuscript and the
finite-test supplement as the parent Codex agent. I checked them
against the exact marked question and the follow-up about a single
threshold in the order. All reviews here are written AI mathematics,
without formal certification, human peer review or a novelty claim.
For the meaning of classical solution see §3 of the first paper.
The conclusions use ordinary interior classical regularity. They
do not cover an alternative notion requiring only a conditionally
convergent principal value almost everywhere without the local
classical controls used there.

## Frozen arguments

* [T, full source](../proof/thresholds.tex), Git blob
  `50b7746bb5cd83f07008a261c2822928fb35a93c`.
  [Main packet](../audit_packet.md) includes the target and the exact
  SHA-256. The [first](review_main.md) and [second](review_threshold_2.md)
  whole-proof reviews verify the core and the applications of [L],
  [U], [C]. Each returns NO_GAP_FOUND. They use those inputs as
  theorems. Separate dependency checks are linked below.
* [F, finite tests](../proof/finite_tests.tex), Git blob
  `b6e4425c43ebe364db69937837d009013ee55337`.
  See [the supplement packet](../supplement_packet.md).
* The [alternative proof](../notes/threshold_property.md) gives a
  related critical-ratio formula and compares directly to a viscosity
  solution. See its [independent review](audit_ratio.md). In §5 of
  that note the uniform norm after the velocity cutoff is taken on
  $D$, which has bounded positions. T uses a direct comparison at
  varying parameters instead and obtains nearly full oscillation.
  Reports citing temporary work paths refer to the identical blobs
  in this folder. The root checkpoint they cite is preserved in
  [the pre-threshold archive](../../../docs/research/archive/2026-12-13-before-thresholds/checkpoint.md).

## Earlier inputs and their exact roles

1. [L](../notes/uniform_zero.md) with [review](audit_uniform.md)
   gives goodness for $0<s\le1/(8192R)$. It uses
   [KOC39](../../2026-12-11-kinetic-continuation/notes/kinetic_occupation_compactness.md)
   §§3,5 and [BFO39](../../2026-12-11-kinetic-continuation/notes/broad_flight_original_holder.md)
   §§1–3. The review checks the full chain. The key finiteness of
   the global energy suprema before absorption uses a longest gap
   among finitely many proposals. One conditions on proposals, never
   on acceptance. The per-process bound may depend on the proposal
   rate only for this finiteness argument. The gain from averaging
   directions in the half-Gaussian convolution cancels the $\sqrt d$
   cutoff cost. With $L=2sR$ the final coefficient is at most
   $(240\cdot8+1800)L\le3720/4096<1$. The [earlier logarithmic
   dimension bound](../notes/nearzero_new.md) and [review](audit_lower.md)
   are separate.
2. [U](../notes/nearone_new.md) with [review](audit_upper.md)
   gives goodness near one for each fixed $d,R$. Its local
   Liouville part also excludes limit obstructions in F at $s=1$.
   The inputs are [the October manuscript](../../2026-10-28/manuscripts/near_local_kinetic_regularity.tex),
   [VP](../../legacy-root/notes/2026-10-26b/local_kinetic_viscosity_pucci_bridge_20261026b.md),
   [NLB](../../legacy-root/notes/2026-10-26b/near_local_weighted_holder_blowup_20261026b.md)
   in its essential-norm version, and
   [NTC](../../legacy-root/notes/2026-10-26b/near_local_exact_target_corollary_20261026b.md).
   U proves the needed contraction by flight slicing. I checked that
   a stack interval can extend its slice to the right by at most
   $1/m$ of the length of its containing component. This yields the
   strict volume expansion after the small boundary leakage. The
   review reconstructs the supporting diffusion and limit arguments.
3. [C](../../2026-12-13-order-transition/proof/order_transition.tex)
   with [matching earlier review](../../2026-12-13-order-transition/audits/order_release.md)
   supplies the fixed tuple for the contradiction to a single order
   transition. Here $[1/4,2/3]$ is one compact interval inside its
   open range. Its two parameters $d_0,R_0$ work simultaneously.
   C is unnecessary for T's local transfer or the certificate search.

## Reconstruction of the delicate steps

**Comparison at varying orders.** For each fixed small $\gamma$
the capped weighted quotient gives uniformly continuous rescalings
on each fixed compact set. The full tail after the second dilation
is controlled by $C_{\rm set}|w|^\gamma$ until a radius comparable
to $L_j/N$, and the remainder costs
$O(N^{a_j-\gamma}D_j^{-1}L_j^{-a_j})=o_j(1)$.
Thus clipping an essential bound poses no problem after trimming.
The inner extremal inequalities extend from almost every point by
local continuity. The blowup does not use uniform estimates for
classical derivatives.

In the doubled maximum the penalized flight derivative picks up
$k(v-v')\cdot(x-x')$, whose absolute value is at most
$k|Z-Z'|^2/2$. The growth barrier localizes its two arguments before
$k$ is chosen. Equicontinuity of the primed functions then pays for
the penalty and fixes the sign of the feedback. For small marks
the two one-variable second differences are bounded on the correct
sides by the barrier and $k|w|^2$. For intermediate marks common
translations remove the quadratic penalty, and the scalar lower
extremal is increasing with Lipschitz constant $R$. Taking the
varying-order limit only on the fixed annulus is essential. Choose
the outer cutoff large, the truncation parameter small, then pass
to the limit in $j$. No regularity of the original multipliers
or uniform derivative estimate on the new solutions enters.

**Nearly full separation.** The fraction $1-\gamma$ in the
maximization gives an oscillation bound tending to one on every
fixed compact set after choosing $N=1/\gamma$. The rescaled gap
is $\gamma^\gamma\to1$. At a fixed comparison accuracy the barrier
power and compact localization radius can be chosen independently
of $\gamma$. The guiding functions may therefore be cut off at a
fixed radius for that accuracy. The origin's value is zero, so
cutting off and mollifying do not enlarge the range needed for
comparison with constants. One can first choose the accuracy and
the localization radius, then $\gamma$, then the approximation.
Continuity moves the two points off the top face.

**Finite certificates.** See the [analytic review](supp_analytic.md)
and [search review](supp_logic.md) of F. Both report NO_GAP_FOUND.
The obstruction family requires all growth exponents at the same
parameters, with no compatibility assumption between the functions.
On the compact product, passing the pair and anchor tests gives
unique continuous extensions by density. A strict differential
violation persists in two nested rational boxes after a small
quadratic perturbation, then polynomial approximation. In the
inner patch the leading angular term has multiplier
$\epsilon^{2-\sigma}/2$ and the remaining error is bounded by
$C\epsilon$, uniformly up to the local limit. A tail bound from
$\gamma_n<2a$ and finite annular grids suffice outside. This
justifies excluding an open cylinder using finitely many samples.
The survivor projection is compact. A closed parameter box disjoint
from it has a finite covering certificate, detectable by rational
grids. Each finite step is one-sided. No numerical run of this
exhaustive search or finite stopping error is claimed.

**Verdict — NO_GAP_FOUND** in the two new proofs with the identified
inputs and convention. In particular finite critical contrast and
the extreme bad orders are included in failure. The topology does
not imply intervals of failure. The [three-annulus test](../notes/interpolation.md)
only obstructs an interpolation of pointwise residuals. The
[activation attempt](../notes/beyond.md) remains conditional.
