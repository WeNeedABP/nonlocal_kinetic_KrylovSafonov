# Independent audit of the natural-weight occupation exponent

Date: 2026-11-04. Auditor: `/root/defect`.
Source: `comm_weighted_occupation_exponent_optimality.md` (WOT),
Git blob `e3c310a9c85bea6aa8f1c3c0e4ea5420dd9b6511`.
Verdict: **NO_GAP_FOUND in the generic actual-law upper estimate and
its stated optimality scope.**

The source was read in full. The relevant lower comparison was also
checked directly in WCD (`comm_weighted_complete_crossing_debt.md`,
blob `9c510d0b8d43dafac3c1d0989647a310a2057c11`) and OJD
(`root_one_jump_spatial_domination.md`, blob
`1ae2662f9af83a633d39a78b2e6177c4411e6ba3`).

## 1. The conditional excursion estimate

At any actual stopping time rho, split future velocity marks at a
fixed fraction of a threshold R. The expected large count is at most
`C h R^(-sigma)`. The compensated small part has conditional bracket
at most `C h R^(2-sigma)`, and conditional Doob gives the same
threshold probability. On the no-large-mark event, that small
martingale equals the velocity increment; its moment estimate was
not conditioned on the no-large-mark event. Finite annular drift
corrections vanish by evenness. This proves WOT2 without a large-tail
first moment, Markov restart assumption, or change of law.

## 2. High current velocity and the true return excursion

Put `R=d_0/(4h)`. Entry of X_t into B requires the time integral of
V to have magnitude at least d_0, so its past velocity supremum is
at least 4R. On the portion with `|V_t|>=R`, the weight is at most
`R^(-1-sigma)` and the initial maximal estimate costs
`C h R^(-sigma)`. This gives WOT4 exactly, including for R<1 where
the resulting upper bound may simply be larger than one.

On the portion with `|V_t|<R`, let tau be the actual first entrance
into `|V|>=2R`. The entry event guarantees tau<=t and
`|V_tau|>=2R`. Right continuity gives the latter value at the first
entrance; the stronger past excursion to 4R ensures this entrance
exists on the event in question. Returning to the stated current
velocity therefore requires a subsequent velocity change of at
least R. Conditional WOT2 at tau costs `C h R^(-sigma)`, while
the probability of having reached tau by t costs a second such
factor from the initial estimate. The event `tau<=t` is measurable
at that stopping time, so multiplication and averaging are valid.
No independence of the excursions is asserted.

The weight on this low-current portion is at most one. Integrating
the two contributions in t gives

\[
 C[h^2R^{-1-2\sigma}+h^3R^{-2\sigma}]
       =C_{d_0}h^{3+2\sigma},
\]

as claimed. Every estimate concerns the same actual predictable law.

## 3. Matching lower power and scope

OJD's unchanged-law one-selected-jump event has probability at least
`c h L^(-sigma)` with `L=C_0/h`. Its final monotone path covers at
least half the tested set and has speed at most 3L, so its occupation
is at least `|E|/(6L)`. The original velocity weight on that SAME
segment is at least `c L^(-1-sigma)`. Their product is exactly
`c h^(3+2sigma)|E|`, which is WCD4. No reweighted process is needed
for this comparison.

The constant additive stable process from a deterministic point away
from B satisfies both the upper assumptions and the lower compact-
start assumptions. Taking a nondegenerate B, any generic positive
lower estimate with exponent smaller than `3+2sigma` would contradict
the verified upper estimate for small h. This proves optimality at
the stated generic scope. It does not rule out improvement using
additional sharp-profile structure, and neither this upper calibration
nor its start carries the complete normalized two-anchor failure
package.
