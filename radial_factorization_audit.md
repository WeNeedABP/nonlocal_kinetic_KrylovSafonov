# Audit of the summably separated radial Holder theorem

CANDIDATE_VERSION: `radial_factorization.md`, frozen Git blob
`12f24ca31b5dd78906847859929439b9b3039508`. The initial complete candidate
`4ac6ce79bcf3b27da3dd0e7a75a00b7804ac39a0` was read, followed by the
representative and limit-order clarifications in `24e7b3e0ffbd5060864dda797e0c45e63bb83bca`,
the Borel-factor clarification in `261b6d1d37cbe0be66612e68eff287070e5c6eb5`,
and the final almost-everywhere qualification of RF4.1. Actual observed
audit clock before final writing: 2026-10-23T15:03:06Z.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker mathematical review
by `/root/conditional_bridge_audit`, which previously reviewed CB, AH,
and FP. The reviewer read the complete exact target and mandatory
research procedure earlier, and read RF1–RF5 completely. It reconstructed
the new weighted L2 estimate and the original-kernel truncation argument,
and communicated explicit representative and comparison clarifications
to the author. This is not a blinded external expert review or formal
verification. Prior dependency familiarity and revision discussion are
part of the actual provenance.

SCOPE_CHECKED_AND_NOT_CHECKED: The target-shaped interior Euclidean
Holder estimate, in the explicit local C1(t,x)/C2(v) classical domain,
for all d>=1, sigma=2s in (0,2), and kernels satisfying the target stable
bounds and increment evenness, together with the extra representation

\[
 k(z,r\theta)=\sum_j b_j(r,\theta)a_j(z,\theta),
 \qquad \mathfrak L=\sum_j\|b_j\|_\infty\|a_j\|_\infty<\infty.
\]

The b_j are independent of the base z. The constants may depend on
mathfrak L in addition to d,s,lambda,Lambda. Factors may have either
sign and need not individually be even. Countably many terms and the
stated almost-everywhere interpretation are included. Essential norms
and bounded measurable exterior velocity data are retained. No theorem
uniform over unrestricted radius dependence, and no general rough
limiting Markov process, is included.

VERDICT: **NO_GAP_FOUND for RF1–RF5 at the final frozen hash, within
this precise partial-theorem scope.**

## Dependency scope

The substantive posterior estimate is AE4 in `angular_entropy.md`,
blob `afbb41377b07fb255b50a9f6ea2f25b41e82cfcc`, with its independent
AE4–AE5 audit in `angular_audit.md`, blob
`c4560d6a4d86244798ea656d32cccffdffa9fd01`. Its hypothesis explicitly
allows labels between 0 and M; no positive lower label bound is needed
for AE4. Its constant depends on the fixed triangular smoothing
coefficient c=lambda/2 and structural parameters.

The scalar entropy proof is `scalar_entropy.md`, blob
`b38f928464bd6784d3904bd2f47507a0cd29cb7c`. The process construction
and growth dependencies are CB7a and CB2–CB5 in
`conditional_holder_bridge.md`, blob
`2cd23572809bca17986841017590f6810fba2d10`, and their review
`conditional_bridge_audit.md`, blob
`459c2645d03de762cdd828034494921b31aad6ec`.
The tail iteration is NB2 in `nonlocal_bridge.md`, blob
`98b0ccf67dd52113fa215e4a5e93707b4d44edf3`, with `partial_audit.md`
at `495158bbb82be7efbb9d3ffed321efda0d6c8710`.

The reviewer read these relevant proofs and their audits rather than
using favorable audit labels as substitutes for checking the interfaces.
The constant-reference primary source used in AE4 and the geometric
primary source used in CB5 were inspected in the preceding reviews.
RF makes no new external theorem application.

## RF2: one common weighted space closes the radial error

Fix physical time, prior mu and direction theta. The same smoothed
density p_h=S_h mu is used for every factor. Since |a_j|<=A_j, shifting
the label to a_j+A_j places it in [0,2A_j]. Its posterior shifts by
the same constant, leaving every spatial increment unchanged. AE4
therefore gives

\[
 \int_0^1\!\int_0^\infty\!\int
 \min(p_h(z),p_h(z+(0,r\theta)))
 |\delta_{r\theta}u_{j,h,\theta}|^2
 \,dz\,\frac{dr}{r^{1+\sigma}}\,dh
 \le C A_j^2.
\]

The factor four from the shifted range is absorbed in C. Crucially,
the nonnegative weight in this L2 space is common to all j. Multiplication
by b_j(r,theta) has operator norm at most B_j. Minkowski consequently
gives

\[
 \left\|\sum_{j=1}^n b_j\delta u_j\right\|_{L^2}
 \le C^{1/2}\sum_{j=1}^n B_jA_j.
\]

The summable bound makes the sequence Cauchy in L2. On the other hand,
the absolute pointwise sum of posterior increments is bounded by
2*sum_j A_jB_j, so its pointwise limit is the increment of the total
posterior. These two limits agree almost everywhere, giving the full
series estimate. The constant is uniform in theta; sphere integration
costs its fixed finite surface measure. This proves RF2.5 with a squared
representation norm, not a hidden count of profiles or radial cells.

The total residual posterior lies in [lambda/2,Lambda-lambda/2], even
though its separate factors may be signed. Thus the scalar pair
inequality is applied to a positive total coefficient, as required.
For fixed smoothing scale, its jump-generator integral is L1:
small increments use the L1 second derivatives of the smoothing
kernel and large increments its mass. The residual coefficient bound
is uniform in increment. These bounds justify the forward commutator,
directional/radial Fubini exchanges and characteristic entropy chain
rule, without a first velocity moment.

Combining the new integrated error with
-partial_h H=E_(B_h)<=E_(M_h) gives exactly the scalar entropy rectangle.
The scale-zero initial entropy is handled by the integrable log(1/h)
bound, so arbitrary atomic initial probabilities are allowed. The
nonnegative terminal entropy is discarded with the correct sign.
Approximate-identity convergence and convex lower semicontinuity
then give RF2.7. This remains an a-priori assertion about an existing
weak law until RF3 supplies the actual laws.

## RF3: representative repair before using entropy

This was a delicate interface and was made explicit during review.
One cannot first change an arbitrary joint-null subset of (base,w)
and assert it has no occupation for a possibly singular law whose
entropy has not yet been proved.

The final proof instead chooses bounded Borel representatives of all
factors. Countably many such changes preserve the joint-almost-everywhere
representation. Fubini gives a full-measure Borel set E of good bases
where the represented series agrees with the original coefficient for
almost every increment. At each such base it is bounded and even for
almost every increment. On the complement of E, including exterior
bases, use lambda. The represented extension is

\[
 \lambda(1-1_E(z))+\sum_j b_j(r,\theta)1_E(z)a_j(z,\theta),
\]

with norm at most mathfrak L+lambda. At each good base, replace the
union of bound-violation and evenness-violation increment sets and
their reflections by lambda. This is Borel and increment-null at
every such base. The resulting coefficient is pointwise admissible.

The representation now agrees in the increment integral at EVERY
base, including bad bases where the constant term supplies it. Hence
it remains valid after integration against any base probability law,
even a singular one, by Tonelli. The posterior and forward identities
used to prove entropy are therefore legitimate before any density
claim. The original equation need only be preserved at good bases,
which is almost everywhere; its exceptional set can be ignored only
after the newly proved entropy bound is available. This order avoids
the circularity.

Multiply all extended profiles by 1_(r>=delta), and add the profile
lambda*1_(r<delta) with constant base label. This represents the
original-coefficient small-jump truncation with norm at most
mathfrak L+2lambda, uniformly in delta. Both ellipticity and evenness
are preserved. Selecting an extremal minimizing coefficient would
not have preserved this information and is not done.

The delta process exists explicitly: additive symmetric lambda
small jumps below delta, with finite-rate proposals above delta and
measurable state-dependent acceptance. Finite recursion at proposal
times and independent noise restart give the exact compensator and
strong Markov property. Symmetry cancels finite annular compensation;
there is no continuous covariance. This construction needs no base
continuity and no inverse radial map. Its weak forward law is narrowly
continuous, so the entropy result just proved applies with constants
uniform in delta, initial point and starting time.

Density truncation now yields joint occupation uniform integrability.
Restricting to a fixed velocity ball gives the needed projected
modulus. In particular joint base-null sets have zero time occupation
from every initial state. Backward characteristics follow by time
reversal of the coefficient and reflection of x.

## RF4: the classical error and its almost-everywhere qualification

The essential-norm repair and the velocity cutoff are the same checked
steps as in CB7/AH5. Exterior clipping leaves the interior function
unchanged and preserves the equation almost everywhere by Fubini.
For nonnegative g, replacing receiving values by chi*g only decreases
the collision operator at bases where chi=1. Thus G=chi*g is an
almost-everywhere supersolution and a valid global velocity test.

At every good comparison base, the only remaining coefficient change
is for |w|<delta. The symmetric second difference is bounded by
C||D_v^2G||*|w|^2 there, giving

\[
 |(L_{k_\delta}-L_k)G|
 \le C\Lambda\|D_v^2G\|\delta^{2-\sigma}.
\]

The final version explicitly states this on the good bases, hence
almost everywhere. Comparing with the original k on discarded bad
bases would not give this bound; no such comparison is needed.
There is also no unjustified sign assumption on the error.

Adding epsilon_delta*(t+1) gives an almost-everywhere supersolution
for the actual delta process. The added function has zero collision
operator and kinetic derivative epsilon_delta. It is nonnegative on
the normalized time strip. Entropy makes the exceptional differential-
inequality set have zero occupation. Stopped jump calculus therefore
gives comparison from every point, including exceptional starting
points, since the single initial instant contributes no time integral.
Velocity exits retain their bounded nonnegative terminal values.
Spatial cutoffs outside the stop region alter no relevant generator.

The Hessian constant depends on the individual fixed function, but
epsilon_delta tends to zero before any uniform regularity estimate.
It never enters the final structural constant.

## RF5: exact limits, covering and class closure

For each fixed original g and comparison configuration, every delta
process has the same structural support and hitting lower bounds.
The receiving high set lies where G=g, and it is also a high set for
G_delta. Comparison and delta->0 therefore give the exact stack
inclusion for the original g. The open-box comparisons in the
expanding-radius chain pass to g in the same way; at each fixed
radius the chain is finite.

The revised RF5 obtains both deterministic inputs before using CB5:
the complete stack inclusion and the polynomial radius restriction.
The covering recurrence is thus applied without approximation errors.
It gives the half-measure lower bound and hence OS when the essential
source is below the structural threshold.

A kinetic dilation replaces b_j(r,theta) by b_j(R*r,theta) and composes
a_j with the base transformation. Both supremum norms are unchanged.
Galilean translation also only changes bases. The representation bound
is therefore preserved under every NB2 normalization. Tail clipping
changes the exterior source but not the kernel class. At each fixed
iteration step, its own classical error is sent to zero before moving
on; no uniform Hessian bounds or common limiting process are required.
NB2 gives the exact stated interior estimate with constants allowed
to depend on mathfrak L.

The unrestricted target supplies no such representation bound. This
audit does not certify the separate `factorization_norm_probe.md`
construction, which is not used in this proof. The positive partial
theorem itself neither proves nor refutes the full target in d=2,
d=3 or any other dimension.
