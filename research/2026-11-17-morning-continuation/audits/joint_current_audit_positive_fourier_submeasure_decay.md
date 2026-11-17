# Independent audit of positive Fourier-submeasure decay

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Verdict: **NO_GAP_FOUND** in PSF27 v1's explicitly positive-phase scope.

Frozen candidate:
`../notes/alternative_positive_fourier_submeasure_decay_from_native_small_balls.md`,
blob **8c9710c09b76c2cca3ea147c1394f57ec44c30e2**.
The complete source was read and its weighted estimates reconstructed.
I also checked the exact TPD26 scalar theorem and projection section, and
NML's product-start likelihood/moment hypotheses. I authored PFM/VFM, so
this is an independent audit of PSF's new weighted application and power,
not an independent authorship claim for those input phase identities.

## 1. The shifted-center rational estimates are valid

The explicit scaled rational derivatives satisfy the displayed bound
`|f_delta^(j)(u)|<=C_j delta^(-1-j) min(1,(delta/|u|)^(1+j))` for j=0,1,2.
The center interval, dyadic annuli up to radius one, and exterior region
are each paid by the actual scalar small-ball estimate. Since beta<1,
all three geometric sums converge, giving PSF5 uniformly in the center.

The difference bounds PSF6 follow from the integral first- and second-
derivative remainders and that SAME uniform-center estimate. A shift of
the argument is only a change of the test center. It does not translate
or alter the physical law or its coefficient. The alternative bounds by
two or four copies of the zero-derivative norm pay the large increment
part of the minima. All expectations are under the unchanged mu_t.

## 2. The actual average generator retains every mark

For small marks the paired original-even natural formula splits into a
centered f difference plus two products of a linear ground-ratio difference
and a first f difference. The first contribution integrates to
`C delta^(beta-1-sigma)`: at marks below delta use the second-derivative
bound, and above delta use the bounded L1 difference. The ground corrections
integrate to the two quantities in PSF10, both no larger than that displayed
power for every fixed sigma in (0,2). The logarithm at sigma=1 is retained
before being bounded. The transformed row is never declared even.

The large-receiver estimate PSF11 is correct pointwise. On bounded incoming
v the lower bound for g(v) pays the reciprocal. For large v, marks within
|v|/2 have a bounded ground ratio; outside that radius the mark power
cancels the reciprocal ground and leaves a multiple of g(v'). The scalar
projections of the truncated stable tail and of g are bounded densities
with finite mass, uniformly in the incoming translation and direction.
Thus PSF12 is a receiving-KERNEL estimate, not an assumed density of the
actual law.

A unit interval around the test pole has receiving integral at most
`C[1+log(1/delta)]`; outside it |f|<=1 and the finite total receiving rate
pays the tail. The departure contribution uses the actual L1 estimate
PSF5. The power delta^(beta-1), since beta<1, absorbs the logarithm and is
itself no larger than the main power. This proves PSF7 with all large
receivers, including those returning from arbitrarily large velocities.

No coefficient regularity is used in taking the expected absolute value:
q is bounded at its actual sender before the deterministic test estimates
are integrated. These calculations therefore apply to the full native row.

## 3. Exact phase identity and both decay regimes

For a fixed delta, the scaled f is a bounded C2 test and `r f=h+c f` is
bounded for each fixed center c. The PFM sine test and the common rational-
center null set give PSF14. Its left side is nonnegative precisely because
the complete Fourier velocity measure alpha is positive. No lower comparison
of alpha with mu_V is used; the automatic upper bound alpha<=mu_V suffices.

The mass within the delta slab is at most C delta^beta. Outside it, h is
at least one half. Combining this with the actual average generator cost
proves PSF15. At `delta=k^(-1/(1+sigma))`, both terms have order
`k^(-beta/(1+sigma))`, with the correct exponent and coefficient powers.

The unscaled f gives instead `delta^beta+C/(k delta^2)`, whose optimized
power is beta/(2+beta). It can be the stronger bound when sigma>1+beta.
The two-parameter formula PSF16c is also correct: the cost has terms
`a^(beta-1-sigma)` and `a^(beta+1-sigma)/rho^2`. When the second exponent
is nonnegative, balancing at a comparable to rho recovers the scaled
regime; when it is negative both costs decrease toward a=1. Thus recording
`gamma_*=beta/min(1+sigma,2+beta)` accurately keeps the better available
bound without claiming universal optimality.

The Euclidean spatial cutoff order in PSF Section 4 is valid. First fix a
compact velocity cutoff, then remove a spatial cutoff, so its transport
boundary has a bounded velocity factor. Only afterward remove the velocity
cutoff using bounded `r f` and the complete generator bound. This avoids an
unpaid transverse first velocity moment at that abstract stage.

## 4. Original product source and positive-age hypotheses

TPD26 gives its original-row scalar small-ball power for arbitrary actual
predictable even coefficients and initial laws. Orthogonal projection of the
full original row multiplies both scalar ellipticity endpoints by the same
constant and preserves evenness and the zero symmetric-truncation drift.
The positive scalar exponent used in PSF therefore matches that theorem.

NML's likelihood at a TRUE product birth is
`(g(V_t)/a) exp(-integral L_qg/g)`. The incoming ground has canceled against
the changed receiver. The bounded terminal weight and bounded potential give
a uniform upper domination on each fixed maximum horizon. PSF uses that
domination only for nonnegative small-ball events. It does not transfer
Fourier cancellation through a positive measure inequality.

The estimate is uniform on original birth fibers with elapsed age in a fixed
[a0,H]. Conditioning on the original color leaves that product receiver and
the actual predictable coefficient assumptions unchanged. Mixing those SAME
fibers then retains the estimate. No later realized velocity, favorable
future event, or new source selection is conditioned upon. These are the
required native restrictions, not optional normalizations.

Finally, native p>1 velocity moments give uniform integrability, and actual
stochastic continuity at deterministic times makes the derivative of the
spatial characteristic function continuous. Its scalar phase is locally C1
where nonzero. Under the complete positive Fourier-measure premise, this is
exactly the phase needed in the sine test. Zero coefficients need no phase
choice for the asserted bound.

## 5. Supported conclusion and live gate

PSF proves a pointwise positive-age power for a spatial mode whose ENTIRE
velocity coefficient has one positive scalar phase. It improves the test
cost using the actual velocity marginal and does not assume a full phase
density. NFT's general complex-coefficient L2-time estimate is a different
statement. Neither positivity of one scalar characteristic number nor the
native spatial bit implies PSF's positive measure premise.

The candidate correctly leaves the signed/imaginary phase defect and any
dense common-frequency block estimate unresolved. No raw-position covariance
floor, common two-color occupation, or unrestricted Holder estimate follows
from this audit.
