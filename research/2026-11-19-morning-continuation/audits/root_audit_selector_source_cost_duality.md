# Root review of SSD32

Date: 19 November 2026 UTC. Reviewer: `/root`.
Source: `../notes/native_selector_source_cost_duality.md`, Git blob
`010a56aa1695bc9784d20d47b721096bec866468`.
Verdict: **NO_GAP_FOUND in the scalar optimization and certificate scope.**
This review does not turn a lower bound on an upper-bound functional
into a lower bound on the actual native cost.

The complete proof was read. The scalar minimization was recomputed:
the positive stationary point of `x^-2+y x` is `(2/y)^(1/3)`, and its
value meets the zero-profile value one at `y=2/(3 sqrt(3))`. With
u=-log r, the source weight is exactly exp(-(1-sigma)u). Integrating
the two branches gives the crossing contribution `3/(2(1-sigma))`.
The maximizing dual multiplier is `1/((1-sigma)B)` in the small-source
branch. Direct substitution of SSD7 gives its declared source and
the finite inner Dini contribution `1/(2(1-sigma))`. The no-threshold
branch is `27/(8(1-sigma)^3 B^2)` and agrees at the transition.

Positive smooth approximations of the relaxed zero part can approach
the infimum while retaining the source constraint by a small adjustment
of the positive inner profile. No attainment by a strictly positive
profile is needed or claimed at the relaxed threshold.

The native parameter implications are necessary comparisons of the
stated certificates. The first term of the contact-distance condition
alone gives `b>=4H exp(2L)`. Combining this with the regularizer's
literal source contribution gives SSD11, including its elapsed-time
factor. The upper common-mass estimate is restricted to the unit spatial
gap geometry. The fixed baseline source C_0 is retained in SSD13.
The factor `1/(kappa-sigma)` in the power regularizer has not been
dropped in any parameter limit.

Finally, for a common row in an interval of width Lambda, the excess
over the sign-minimizing source row is at most
`theta Lambda A_U/2` under the stated blend. Thus
`theta<=lambda/(8 Lambda)` spends only `lambda A_U/16`; the original
contact curvature reserve is not spent again. Feedback-law existence
and the signed risk gain are correctly left open.
