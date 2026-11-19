# Independent audit of high-order common-logit population variation

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.

Reviewed source: `notes/root_high_order_common_logit_variation.md`,
HLV31 v1, Git blob `cc27fd4d5c83ee2927dff995a2a3446d0384419f`.

**Verdict: NO_GAP_FOUND in the stated scalar, sigma>1, REGULAR
population-generator scope.** The result does not include the actual
removal measure or the full literal common-logit material test, and
does not establish an integrated spatial-current sign.

## 1. Full absolute generator bound with linear growth

I read HLV31 completely and checked the exact FSO31 v3 input and the
EGM31 v1 upper bound, which I independently audited in this window.
Differentiating the exact kinetic scaling gives a factor `1/r` times
a constant plus the scaled position/velocity dotted with bounded
relative first derivatives of K_1. This proves HLV4 with its necessary
linear growth, without importing the false constant relative bound.

For small scaled marks, the relative second derivative and translation
comparability control the absolute paired increment. For large marks,
nonnegativity bounds its negative part by twice the sending kernel.
The complete negative integral is therefore `C K_r/r`. Combining it
with the SIGNED exact age derivative via `P+N<=|P-N|+2N` proves HLV6.
Every positive incoming gain and every stable tail is retained.

On the fixed positive age interval, the scaling matrix and its inverse
have bounded norms. An arbitrary bounded even sender row can thus be
estimated by the absolute paired integral, giving HLV7 without a
derivative of q.

## 2. Conditional first moment and the exact exponent

In the scalar kinetic dimension, EGM gives the fixed-age upper kernel
power `2+sigma`, while the fixed tagged core and the two-mark lower
bound give denominator power `2+2sigma`. Put `Y=1+|y|`.
The inner conditional first moment at `|zeta|<=2Y` is at most `2Y`.
On the outer part, the beta moment gives

    integral |zeta|K_r(y-zeta)dmu_i
          <=C integral_(|zeta|>2Y)|zeta|^(-1-sigma)dmu_i
          <=C Y^(-1-sigma-beta).

Dividing by the lower population bound gives exactly
`Y^(1+sigma-beta)=Y^gamma`. The assumptions imply
`1<gamma<beta<sigma`, so this also absorbs the inner term and proves
HLV10. Convolution of HLV7 then gives HLV2.

The threshold is essential to this argument: choosing
`beta>(1+sigma)/2` and `beta<sigma` is possible exactly when sigma>1.
The proof does not silently use a first moment at lower orders.

## 3. Common scores and native error payment

Both positive binary mixtures retain the same core lower bound and
beta-moment bound. Applying HLV2 to each mixture gives the common
logit variation bound uniformly down to zero label noise. This is
not a matching-tag quotient cancellation.

Since gamma<sigma, the full stable observer has a gamma moment.
Backprojection of `(1+|y|)^gamma` is bounded by a constant times
`(1+|z|)^gamma`. This proves HLV12 and then HLV3 for either original
tag carrying the common score. The explicit derivative of an adaptive
positive noise floor is separate and has the stated `C kappa/r`
bound under `|r delta'|<=kappa delta`.

For the actual raw decoder, RSD pays the compact error, and the
original beta moment pays the outer gamma-weighted error by
`C M^(gamma-beta)`. This reconstructs HLV13 and its positive exponent
`2beta-1-sigma`. The cutoff is analytical and does not alter the law.

## 4. Limits retained

All constants may depend on the fixed positive age floor. A slow
outer diagonal is therefore legal after the fixed-stage classical
passage, but no polynomial age rate is asserted. The estimate applies
to A_i dt, not to the true removal measure; the latter is not an
instance of the kernel generator estimate merely because its total
mass is small. HLV correctly leaves that boundary obligation separate.

The periodized full common-logit test in PES31 uses a different
observer and separate finite-stage compactness. It does not enlarge
HLV's unperiodized scope or erase its removal qualification.
