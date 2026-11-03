# Independent audit of the repeated-source singular network

Date: 3 November 2026. Auditor: `/root/trace_geometry`.
Candidate: `entropy_repeated_transverse_source_singular_network.md`,
blob `e85dea10ae3a6dd1c2cbff40ea3ad3c2d25d2b1b`.
Verdict: **NO_GAP_FOUND** in RSN1--5 as a counterexample to the stated
ABSTRACT normal-current/source implication. It is expressly outside
the original even stable martingale class.

## Reconstructed construction and boundaries

The rational time intervals are disjoint and ordered because their
successive gap exceeds `7 ell 2^(-n)/16`. The sum of the two endpoint
position errors is at most `5 ell 4^(-n)/4000`. Thus each segment slope
differs from its cone center by at most `C 2^(-n)/1000`, with an absolute
C smaller than the one needed for the strict cone width. Rational
endpoints give rational slopes and intercepts. The interpolated error
divided by elapsed birth age tends to zero. This proves both continuity
of position and the prescribed right velocity at birth.

Successive velocity differences have summable total variation, since
each is bounded by the sum of the two errors from the same cone center.
The infinitely many junctions accumulate only from the RIGHT at birth,
where the velocities converge to that center. Assigning each junction
its following velocity gives a cadlag path. Extension to the block end
and the next block adds only a bounded jump. A finite source-clock count
therefore leaves finite pathwise total variation on every finite horizon.

The first-admissible-rational choices are Borel: each admissibility
condition is Borel in the birth data, and the enumeration is countable.
The entire planned block depends only on those data. Neither future
clock times nor future states are consulted. Both Poisson clocks thus
retain their original rate-q compensators in the actual filtration.

For `Y_i=1_(C=i)`, an N_i event changes the indicator by `1-Y_i`,
and an N_(1-i) event changes it by `-Y_i`. The drift is exactly
`q(1-2Y_i)`. Position is continuous at every event, so the ordinary
product with `phi(t,X)` gives

    Div(p_i,j_i)=q mu-2q p_i.

Self-resets cancel in this equation while remaining actual births and
deaths of the source life. Internal velocity junctions leave position
and the state indicator continuous and introduce no additional term.
Finite mass, bounded speed, and the displayed finite divergence give
local normality. If tests meet the physical endpoints, the same product
formula supplies the original initial and terminal measures.

All positive-age segments in state i lie on one of the countably many
lines of E_i. The exceptional block/source times have zero occupation.
The two line families have disjoint slope intervals, so their pairwise
intersections form a countable set. Every individual spacetime point has
zero occupation because the time marginal is Lebesgue measure. Hence
`p_0` and `p_1` are mutually singular, and their sum is supported on the
Lebesgue-null union of lines. Repetition and the positive survival
probability at every actual birth are as stated.

This verifies the claimed purely singular exchange system, including
the source on the whole original base and its chronology. Its planned
predictable finite-variation velocity jumps violate the original row
assumptions. The receipt draws no conclusion about whether the full
stable compensator or the original physical sharp profile can supply
the still missing communication argument.
