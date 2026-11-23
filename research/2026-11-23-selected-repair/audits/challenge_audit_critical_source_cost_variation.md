# Independent audit of CSV37

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Source: `../notes/potential_critical_source_cost_variation_reserve.md`.
Exact source blob: `35d922966e967f88af98e0150b25b2a4488691fb`.
Verdict: **NO_GAP_FOUND in the stated limiting inequality with an unpaid amplified cost debit**.

## Scope and provenance

I read the complete frozen note after auditing CBM37 at its exact source
blob. I contributed the common-cost cancellation observation and the
winning-source identity, as CSV expressly credits. This audit independently
checks the actual posterior passage, cone arithmetic, entropy bound, and
scope of the remaining cost. It does not claim that the debit is necessary
or that native unweighted source budgets pay it.

## Reconstructed points

The normalization of the exponentially weighted original prior leaves
only base atoms with zero rarity cost in its output experiment. Since
`0<=R^p<=1` and the rescaled score means remain in a fixed finite hull,
the other base atoms contribute vanishing mass and Fisher. The surviving
base posterior is its own distinct atom; the colored posterior chooses
the cost-minimizing atoms with the same Gaussian tie-cone rule as CBM.

For a winning colored source c, `H(c)<=beta_c` follows from the trial
colored source and the nonnegative base rate. Equality follows by testing
the surviving base point that it wins. A source that never wins has zero
limiting amplified weight. Thus C5 and the exact weight W_c are valid;
there is no replacement by the possibly exponentially small original
probability of c.

The actual limiting pair has cross at most the square root of its
incoming term. Hence it is nonnegative before the global cost estimate
is used. The lower bound `H>=m_0` and the trial colored source then give
C8 with its positive part. Adding a common colored cost changes all
rates equally, leaving each normalized pair and delta_c unchanged.

For the C9 cone proof, put z=|a|^2. On radii |a|/4 through |a|/2,
the gain is at least z/16. If delta<=z/64, its exponential subtraction
is at most one quarter of exp(z/16)-1. The stable mass is a constant
times z^(-sigma/2); the linear exponential lower bound for z<=1 and
the quadratic one for z>=1 each give a constant times z. If delta
exceeds z/64, nonnegativity proves the claimed lower bound with debit
64 times the chosen reserve constant. These steps hold for every
0<sigma<2 and every physical rank d.

The weighted deficit is exactly C11. Since beta_c<=phi_j on a winning
pair, concavity of x log(1/x), with x=exp(m_0-phi_j), gives C13 with
the stated sign and normalization. Its upper bound need not be small.
When all base rarity costs vanish, min phi equals the smallest finite
feature cost: the lower bound is immediate, and equality occurs at a
source realizing that cost. The binary specialization therefore recovers
CBM correctly.

## Scope retained

Fatou yields a uniform limiting constant for each fixed finite critical
configuration, not a uniform finite-p passage for a changing actual law.
The cost is under the amplified old Euler source measure. It cannot be
paid by an unweighted native height expectation without a new argument.
Special geometries, including RPS and the separate HLC periodic model,
can have additional positive reserve that this sufficient debit bound
does not use. No current obstruction, target counterexample, or native
regularity conclusion is inferred.
