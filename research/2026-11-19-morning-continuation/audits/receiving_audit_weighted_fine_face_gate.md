# Independent audit of WFG32 version 1

Date: 2026-11-19 UTC. Auditor: /root/receiving.
Source: ../notes/alternative_powered_observer_weighted_fine_face_gate.md
Frozen source blob: 9630d52138cd87b9581de51005c828a85d4621e0.
Verdict: **NO_GAP_FOUND in the stated parameter-ledger scope**.
This is written scrutiny, not formal verification.

## 1. Provenance and additive regime

WFG32 explicitly credits APD32 for the compatible additive schedule,
product obstruction and age-weight product rule. I checked its
normalization at the coarse age H: a_f=a_H exp(-RC), with
R=epsilon/alpha and C=alpha log(H/h_f). Substituting
C=A^theta and R=c A/C gives every limit in WFG4.

The fixed-number horizon dilation statement has exponent
-C+N(log kappa)/R, which tends to minus infinity. It uses no estimate
uniform in an unbounded number of dilations or in a natural inverse
kernel scale. The true kinetic spatial width is appropriately referred
back to APD32 rather than replaced by the velocity width alone.

## 2. Product and full positive logarithmic costs

The formula alpha/(epsilon a_f)=(C/a_H)exp(x)/x is exact, with
x=epsilon C/alpha. Its lower bound follows from the minimum at x=1
and diverges whenever C tends to infinity. The same conclusion for
the full inverse-amplitude logarithmic integral follows immediately
from monotonicity of a. The exact power-family integral in WFG6 is
also correct.

These are costs of the specified estimates. They do not assert that
an actual signed current must incur those costs.

## 3. The additional inverse-weighted face obstruction

Under WFG7, R tends to infinity. The condition alpha/a_f tending to
zero implies, for all sufficiently small alpha,
RC<=A+log a_H, and therefore RC<=A+O(1).
Since both R and C tend to infinity, C=o(A), R=o(A), and log R=o(A).

Thus the exponent in WFG8 tends to positive infinity, while a_H^(-1)
is bounded below by a_*^(-1). The exponent in WFG9 equals
A-o(A) and also tends to infinity. The two claimed divergences follow.

The conclusion concerns the particular UNPREFACTORED geometric
expression used as a fine-face rate. It is not a lower bound for
the actual posterior risk, which might satisfy a stronger estimate.
The source explicitly preserves that distinction and does not exclude
an additional native prefactor.

## 4. Risk weight and exact debit

The product rule for D=partial_t-partial_h gives
D(aR_0)=a D R_0-a'R_0, with the unfavorable sign stated.
Along one age/physical characteristic its debit is bounded by
[a(H)-a(h_f)]/4 because binary conditional variance is at most 1/4.
If it is subsequently averaged over additional horizons or physical
times, their actual weights must accompany that bound.

The debit can be of that order for a true posterior experiment:
an immutable fair bit independent of the phase remains unobservable,
so R_0=1/4 at every age. This example only checks the weight bookkeeping;
it has no native endpoint-fidelity premise.

No source or weight cancellation is established by the parameter
calculation. WFG32 correctly leaves the actual history rectangle,
its native signed current and all boundary rates as further obligations.
