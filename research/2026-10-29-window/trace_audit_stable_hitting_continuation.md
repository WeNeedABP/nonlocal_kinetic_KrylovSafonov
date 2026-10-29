# Independent audit of the single-state-kernel hitting construction

Date: 2026-10-29. Reviewer: `/root/receiver_trace`.
Frozen source: `root_stable_singular_hitting_time.md`,
`02030a9e2c5e1eeaa7c97be22e67663623513bd3`.
Verdict: **NO_GAP_FOUND** in SHT2 and SHT4--6, at the exact stated
single-line hitting-time scope.

This is an independent audit of the new composition and global
continuation, not an independent audit of my own SEC source. SEC has
the separate coupling audit cited in SHT1. I also read the complete
current HME and RCG interfaces, the complete original PTC, and the
precise OLU3 controlled-law compactness argument.

## ASH1. Common carrier, product start and nonatoms

SEC's common carrier is independent of BOTH the earlier clock start
and the initial phase point. Therefore the random-clock mixture
`s0=X0`, `Y_(s0)=0`, `R_(s0)=1/V0` uses one `A_H` for every sample
of the stated original smooth independent product. The SEC initial
cone maximal bound is uniform on the compact initial velocity box
and elapsed clock time at most `H`.

HME's likelihood is a true martingale conditional on the initial
variables. Thus the reciprocal-coordinate mixture does not alter the
original joint initial product. Its deterministic L2 bound gives
the quantitative survival margin used in SHT2 after increasing the
first shell scale.

The nonatom assertion uses **PTC5**, not just the scalar velocity
theorem. For `Y_H` its affine kinetic projection has positive clock
`int_0^(H-s0)(H-s0-u)^sigma du`; the age is uniformly at least `H/2`.
Hence each initial conditional law is nonatomic. Mixture, an
equivalent finite-horizon likelihood, and restriction to the survival
event all preserve nonatoms. Restriction of the probability-one null
carrier preserves singular support without asserting a stable row
under future-event conditioning.

## ASH2. One globally defined Borel even row

The explicit SHT4 row is even in the ORIGINAL mark because `w` and
`-w` merely exchange its two profile terms. For each transformed
argument at most one disjoint shell is active, so the averaged
absolute perturbation is at most one. The smooth positive bounded
factor `g(v)` therefore gives fixed strictly positive global bounds.
On the live cone `g=v^3` and `chi=1`, so the row is exactly the RCG
inverse of HME's balanced reciprocal row.

The cutoff is supported away from `v=0`; defining the perturbation
as zero before dividing by `v` makes the outside region unambiguous.
At reciprocal poles the compact profile has the indicated zero
extension. Fine transformed shell supports satisfy
`|w|` comparable to `1/M_j`, uniformly on the fixed cutoff support.
The even centered difference of a compact smooth test is `O(w^2)`.
At Cauchy order the tail integral is consequently `O(sum M_j^(-1))`,
uniform in all states, exactly as SHT4.4 states. Finitely many earlier
shells do not affect tail convergence.

Every fixed head is continuous away from its deterministic spatial
sawtooth-reset levels. Uniform convergence of its test generators
therefore makes the complete generator continuous off the countable
set `D`. The transport contribution is bounded for compact smooth
phase tests. No phase derivative of the high-frequency row is taken.

## ASH3. Exact stopped prefix and elementary continuations

The approximants
`k_n=lambda0+1_(|w|>delta_n)(k-lambda0)` have an additive Cauchy
baseline and a nonnegative finite proposal intensity bounded by a
deterministic rate. Between proposals, the additive kinetic path is
explicit; state-dependent Borel thinning therefore constructs a
conservative measurable law from every stopping endpoint. Evenness
of the proposal row preserves zero symmetric-truncation drift.

The exact reciprocal prefix is retained before its natural stop
(first velocity-cone exit or first hit of the target level). Its
entire physical duration is bounded by `r_+ H`, including the actual
exit jump at its endpoint. Appending the finite-proposal law from
that endpoint gives the asserted actual predictable stable law.
The auxiliary future survival flag is not exposed to its filtration.

The generator discrepancy is confined to `|w|<=delta_n`; bounded
even centered differences give exactly `C_f delta_n` at `sigma=1`.
This bound is uniform before/after the stopping regime and needs no
regularity of `k` in its base variables.

## ASH4. Identify the global fixed state row after compactness

OLU3 applies to these original laws: the even bounded control space
is weak-star compact in the finite weighted mark measure, and its
test generator is jointly continuous in phase and control. Stable
maximal bounds and stopping-time increments supply tightness.
The preliminary barycenter limit has the same stable bounds and
zero symmetric drift; the uniform small-mark covariance bound
excludes a continuous velocity martingale. Thus original PTC can
be applied before the Borel state coefficient is identified.

For any absolutely continuous real path, its derivative vanishes
almost everywhere on a fixed level set. Since `X'=V` and PTC gives
zero physical-time occupation of `V=0`, every fixed level `X=c` has
zero occupation. Countability pays all reset planes in `D`. This
argument does not presume a phase or spatial density.

In the Skorokhod representation, position converges uniformly and
velocity at almost every time. Off `D` the fixed generator is
continuous; bounded convergence and the uniform discrepancy pass
its integrated martingale equation. Deterministic past evaluation
times can be chosen outside the fixed-time jump null sets, and the
standard bounded cylinder monotone-class passage retains the natural
past filtration. The carried future flag is never used as a past
test. The resulting marginal law therefore has the ONE state row
`k`, including all reentries into the velocity cone.

All approximating continuations exist for every physical horizon.
Diagonal compactness on growing finite horizons yields one global
law with the same row and initial data; the stable compact-containment
bounds rule out finite-time explosion. No global uniqueness premise
is used.

## ASH5. First-hit singular mass survives without a hit-map limit

The entire carried stopped position path, its stop time, and its
survival flag have one fixed joint distribution in every approximant.
They are tight as auxiliary coordinates. The equality between the
full and carried continuous positions through the carried stop
passes by uniform convergence, or by their integrated bounded
distance. Therefore on the carried survival event the limiting full
path stays strictly below `H` until the same stop and equals `H`
there. This proves equality with its first hitting time directly.

Position agreement also yields equality of velocity derivatives
almost everywhere before the hit. Cadlag versions agree at every
strictly earlier time. The repaired source then pays the endpoint:
the first hit of a level by continuous position is predictable,
announced by the hits of `H-1/m`; an actual jump compensator with
a `dt` density assigns no velocity jump to its predictable graph.
Apply this first to jumps larger than `1/l` and then take the union.
Thus the positive left-limit velocity also equals the hit velocity.

The fixed positive null-supported nonatomic prefix hitting measure
is consequently dominated by the limiting full-law first-hit measure.
This proves the stated singular nonatomic subprobability at a uniformly
transverse crossing from a smooth initial product.

The audit does not extend the conclusion to the crossing of TWO
independent actual populations. Nor does it provide a spatial
occupation tag, an original vanishing-energy classical sharp family,
or a failure of the exact Holder estimate. Those distinctions in
SHT7 remain necessary.
