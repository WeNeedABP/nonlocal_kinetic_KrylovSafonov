# Independent audit of time-erased scalar occupation densities

Date: 2026-10-27. Reviewer: /root/near_local_audit.
Candidate: `time_erased_projection_density_20261027a.md`,
`2f18035b5d5d50bea2a50e4a7326f9326bd9c693` (TPD).
Result: NO_GAP_FOUND in TPD1--TPD5 under its stated existing-process,
pre-killing velocity-bound, and zero symmetric-drift hypotheses.

Read the full candidate, the full `velocity_slab.md` input
(`3f65b913c359299715b94c7002dc9d2f8d9a5619`), and the full TER input
(`e91b425bb6888dacfa0fdf22901543169ad655b8`). The SR8.1 surviving
velocity-pair energy input was already read in the full SR source and
is being used at exactly its stated scope. No rough-kernel process
existence theorem is inferred from these estimates.

## 1. The bounded martingale intervals and overshoots

Split only at actual velocity jumps with magnitude greater than one.
Their predictable rate is bounded, so their expected number before the
bounded stop is at most CT. On an interval starting at an alive such
jump, integrate just the compensated |j|<=1 jumps until the next large
jump or killing. The stochastic-interval integrand is predictable, and
the bounded small-jump second moment gives a square-integrable martingale
conditionally on the interval's starting sigma-field.

If the endpoint is a large jump, that small-jump martingale has no jump
there and its terminal value is the pre-large-jump velocity projection.
If a small jump causes killing, its overshoot is at most one. At an
endpoint without a jump, the left-limit velocity is bounded by the
pre-stop bound. Thus the full segment value W=e dot V-c, with the large
endpoint jump removed, stays within V_*+A+1. This is an actual stopped
martingale construction; it does not condition on absence of future
large jumps and does not require a moment of their sizes.

Starting after a large jump creates a new interval only when the path
remains alive, so its initial velocity is bounded. Conditional estimates
can therefore be summed by the tower property over the random intervals,
without an independence assumption between interval counts and paths.

## 2. Spatial multiplicity is genuinely controlled by upcrossings

The direct predictable trading argument gives expected completed
upcrossings of [0,epsilon] at most 2B/epsilon: each completed position
gains at least epsilon, while one unfinished position loses at most 2B.
A bounded predictable strategy has mean-zero gain against the stopped
square-integrable martingale. Finite strategy truncation followed by
monotone convergence justifies arbitrarily many potential crossings.
Reflection gives the corresponding downcrossings from 0 to -epsilon.

At a continuity point of W with W>=epsilon, the absolutely continuous
spatial path Z has a genuine local upward crossing of its level. Between
two successive strong upward crossings of the same level it must first
return from above that level to below it, so W is negative somewhere
between them. This supplies a completed velocity upcrossing before the
later strong crossing. The intervals between successive strong crossings
are disjoint, so those assignments do not reuse a velocity upcrossing.
The negative orientation is analogous. Segment endpoints and jumps of W
produce only countably many exceptional spatial levels on each path.
Fubini removes their effect for almost every deterministic level.

It follows that the expected regular-level multiplicity at speed at
least epsilon is bounded by C(1+T)B/epsilon. No monotonicity of the whole
position path, bounded variation of the small-jump velocity, or finite
number of small jumps has been assumed.

## 3. Coarea and the actual velocity slab

Before killing, Z is Lipschitz. The one-dimensional area formula with
weight 1/|Z'| on {|W|>=epsilon} is therefore applicable and gives exactly
the sum of reciprocal speeds in TPD3.1. Countably many jump times have
zero time measure; at other relevant points W is continuous and equals
the spatial derivative. The reciprocal-speed factor costs a second
1/epsilon. Tonelli gives C epsilon^(-2)|E| for the strong-speed part.

VS3 supplies the slow-speed cost C epsilon^kappa for the fixed projected
center c, retaining actual overshoots and requiring no initial spatial
density. Optimizing yields theta=kappa/(kappa+2). Sending epsilon to
zero for a null set proves absolute continuity, rather than presupposing
it in the argument. For its density f, the estimate on {f>lambda} gives
weak L^q with q=1/(1-theta)=1+kappa/2. The L^1 mass at small lambda and
the weak bound at large lambda yield every strong L^r, 1<r<q.

## 4. Deterministic fronts with bounded-variation speed

For W=e dot V-b(t), the trading gain contains the extra finite-variation
term -integral H db. Its absolute value is bounded by TV(b), so the
upcrossing debit acquires TV(b)/epsilon. Across the actual disjoint
intervals the variation can be charged once, or the weaker per-interval
charge is still bounded after using the expected interval count. Jumps
of deterministic b add only countably many excluded spatial levels and
do not invalidate the coarea step.

For every deterministic center b(t), the surviving velocity marginal
satisfies

    mu_t{|v-b(t)|<epsilon}^2
                      <=(2epsilon)^beta I_beta(mu_t).

The SR integrated pair-energy estimate and Cauchy--Schwarz in time give
C epsilon^(beta/2), without needing a fixed center. The resulting exponent
beta/(beta+4) and weak exponent 1+beta/4 are correct. This step would not
apply to a center chosen adaptively from the same sampled path, and the
candidate explicitly excludes that substitution.

## 5. Exact scope

TER's specified receivers follow fresh original laws conditional on
the source record, so the same stopped-process estimates can be applied
there with inherited structural velocity bounds. This complements its
time-erased common spatial lower measure with an upper-integrability
estimate, but it does not synchronize their observation clocks.

In higher dimension the conclusion is for scalar projections, not a
full spatial density. Even in one dimension it is time-erased density,
not density of (t,X_t) or of X at a fixed terminal time. The proof keeps
all adaptive small jumps and uses large jumps only as a decomposition
of the martingale argument. Its actual-law positive result is therefore
compatible with terminal focusing, singular joint spacetime measures,
and the unresolved same-clock overlap criterion.
