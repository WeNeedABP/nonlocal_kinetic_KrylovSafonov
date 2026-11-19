# Independent audit of the soft-tempered causal logarithmic kernel

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.
Candidate: STC32 version 1,
`../notes/alternative_soft_tempered_causal_log_kernel.md`,
Git blob **`b6bc8cd06a7b3428bcdbbf7f2278c0a88e8d29ce`**.

**Verdict: NO_GAP_FOUND in the stated independent-observer theorem.**
The proof retains all missing packet components, the complete causal
boundary generator, and every original stable physical mark. It does
not pay the live endpoint regret or prove the unrestricted target.

The complete candidate was read and reconstructed. Supporting sources
read completely were HTK32 at
`af04de376208212bdb2e8ad005a0bcff48378d9f`, its independent audit
`675e2a57cbcddf588b08eca9e2f4f81b5b6322be`, the complete TKH29 v2
source `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`, and the current
GSI32 source at the candidate's cited version. PEB32 was independently
proved in this window and its stated endpoint limitation is retained.

## Scaling and positive full Levy decomposition

Changing `s=h r`, `w=c h^(1/sigma)W` gives the intensity factor
`h c^(-sigma)h^(-1)=c^(-sigma)` and exactly the normalized measure
STC2. The position coordinate has the extra factor h. Thus the
displayed kinetic scales and the fixed intensity `t=b c^(-sigma)`
are correct at every positive h. No large-intensity premise is used.

On both selected slope bands, `1+u>=1/4`, so the lower bound STC4
holds pointwise in the actual slope/mark coordinates. For the dyadic
packet sum, after multiplication by `|w|^(d+sigma)`, the summands
are bounded by `C y_j^(d+sigma) exp(-B y_j^a0)` with
`y_j=2^j|w|`. The small-y part is geometric. The large-y part is
summable, and when |w|>=1 the strict margin B-B0 absorbs the polynomial
and leaves the required `exp(-B0|w|^a0)` factor. This proves domination
over the ENTIRE mark space. Choosing delta as stated leaves a positive
Levy remainder, whose whole independent convolution is kept.

The packet conditional variances sum because sigma<2. Symmetry gives
zero conditional means. Finiteness of their expected total variance
implies almost-sure finiteness of the conditional total variance, so
the conditional independent centered series converges in L2 and almost
surely. This justifies its infinite-activity use rather than replacing
the observer by a finite packet event.

## The first-good-level promotion includes all absent coarse packets

For each fixed count array with first good level j, one distinguished
mark from each separated slope band gives a full-dimensional density.
The determinant of the phase map is a nonzero power of `u1-u2`,
bounded away from zero. The inverse is uniformly bounded. The packet
profile's relative derivatives and its stretched-exponential shift
bound therefore give the conditional bounds in STC10 and the stated
fixed-order relative derivative bounds. Convolution by the remaining
marks and the independent Levy remainder preserves them.

I checked promotion at level j-1 with the other counts fixed. There
is one or two empty bins. Adding one mark to every empty bin changes
the first good level to j-1. Each changed count goes from 0 to 1,
so its exact Poisson probability ratio is its mean, with no factorial
loss. For large j the product is at least `c 2^(j sigma)`.
The new conditional law is the old law convolved with the one or two
added independent packets. Their natural scale is `2^(-(j-1))`;
with a fixed positive probability their total phase displacement is
at most `C 2^(-j)`. On this event the conditional STC10 shift price
is bounded uniformly in j. Thus the new density is bounded below by
a fixed multiple of the old density at the SAME phase point.

At most three empty-bin patterns produce a given promoted count pair.
Integrating over the unchanged counts proves STC11. This finite-bin
disintegration does not assign positive probability to an exact
infinite count array. In particular all events with one or both coarse
bins empty are included in the full density comparison.

Iteration gives the weighted pointwise mixture estimate STC12 for every
fixed derivative order. Separately, the absolute distinguished-density
bound `C_l 2^(j(2d+l))` times the super-geometrically small `P(J=j)`
gives uniform convergence of the densities and all fixed derivatives.
The positive J=0 component is positive everywhere. Hence the density
is genuinely smooth and strictly positive, and its relative derivative
bounds hold for its ordinary representative.

## Finite-level domination is the correct global translation argument

Choose J_* so the recurrence factor is at most 1/2 above it. The tail
is then bounded pointwise by the J_* contribution, giving
`p<=2 sum_(j<=J_*)F_j`. Every term in this FINITE sum has the common
stretched-exponential shift price at scale `2^(-J_*)`. Comparing the
sum at z and z+e proves STC15 for the FULL density in both directions.

This step is essential. Summing the conditional factors
`exp(C 2^(j a0)|e|^a0)` directly against a merely
`exp(-c j^2)` pointwise mixture tail would not be a legitimate proof.
The candidate uses finite-level domination instead and avoids that
divergent expression. No small-j recurrence is needed by this version.

Relative derivatives of orders one and two give a bounded logarithmic
Hessian. They supply the quadratic small-shift estimate; STC15 supplies
the `|e|^a0` large-shift estimate. The resulting paired logarithm is
absolutely integrable against every full stable row of order sigma
because a0<sigma<2. The physical change of variables contributes
`c^(-sigma)/h`, with exactly the radial costs
`1/(2-sigma)` and `1/(sigma-a0)`. Evenness is used only for the
paired generator; source--receiver exchange symmetry is not assumed.

## Exact causal derivative and boundary term

At fixed slope u, direct logarithmic differentiation of ell gives

    partial_h log ell = m/(h+u)-m/h
       +(a0/sigma)|w|^a0 c^(-a0)(h+u)^(-a0/sigma-1),
    partial_u log ell = m/(h+u)
       +(a0/sigma)|w|^a0 c^(-a0)(h+u)^(-a0/sigma-1).

Both are nonnegative on -h<u<0 and their difference is m/h.
The left endpoint tends to zero in the Levy test norm. Its worst
power is `s^(m+(2-sigma)/sigma)`, with integrable differentiated power
because its exponent is strictly positive. The right endpoint is
exactly the vertical birth row in STC20 and is not zero.

Slope integration by parts therefore gives the transport commutator,
the positive age derivative, and `C_h-A_h=(m/h)L_(M_h)` with the
stated signs. The decreasing-age diagonal retains `-B_h` explicitly.
The own-amplitude positive term is absent at m=0. The candidate
correctly does not treat increasing m as a free reserve independent
of all kernel constants.

The positive-floor generator identities are meaningful in L1.
Relative second derivatives handle small marks; normalization handles
large-mark second differences. The scaling derivative is in L1 since
the first moments of p are finite and its relative first derivatives
are bounded. Thus these are convolution identities of the actual
observer law, rather than formal symbol identities only.

## Own-noise moments and polynomial variant

The bounded-jump component has finite linear exponential moments by
its symmetric Levy cumulant and finite second moment. The outer
compound-Poisson measure has a finite small stretched-exponential
moment because its tempering dominates `eta |D_u w|^a0`. The inequality
`|sum z_j|^a0<=sum |z_j|^a0` is valid since a0<1 and proves the full
compound-Poisson moment. This gives STC23 without dropping any outer
mark. Its logarithmic noise cutoff has only an o(1) effect on the
native polynomial fine exponent; all other native face costs remain
separate as the source states.

For the polynomial variant, P>d+2 supplies packet second moments and
P>d+sigma+beta supplies large-mark domination. The same promotion and
finite-level argument yield a polynomial full-density translation
ratio. The condition beta>2-sigma gives finite second moments for the
true softened measure and the required left-boundary/L1 passage.
Its large logarithmic increments are `O(log(2+|e|))`, which are stable
integrable at every positive sigma. Its finite tail moment order is
not promoted to arbitrary fine exponents.

Finally, a moderate logarithmic shift bound is not a uniform relative
bound for the endpoint generator: its constants need not fit beneath
the endpoint tempering. The candidate explicitly preserves this
distinction and the true endpoint decision regret. The audited gain is
the all-order complete logarithmic clock and exact causal observer
construction, not an original-law density theorem or native closure.
