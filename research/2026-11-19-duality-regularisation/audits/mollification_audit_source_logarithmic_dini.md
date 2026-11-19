# Independent audit: logarithmic critical-Dini budget from curvature source

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.

CANDIDATE_VERSION: `../notes/root_logarithmic_dini_from_curvature_source.md`,
Git blob `a749e3ab9bd294653e0c1df1de3ae88b9f7b9329`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate and the
complete one-sided selector `dc05113153b9880f6b186273d927c896046d660e`.
Reopened the complete EAD source `c768eb6483a15983af4500de266b21f73296f129`
and matching audit `98eacc08d2872bed4f008be97ed77cd23c348f98` from pinned
repository e06c2ac8. Independently reconstructed the scalar radial split,
actual-source substitution, space-time Jensen inequality, and own-birth
log budget. The separate nonsmooth same-row source passage remains an
explicit input to this candidate.

SCOPE_CHECKED_AND_NOT_CHECKED: D1--D5 and the conditional application of
EAD to the actual law once the declared source/chain-rule premise holds.
No inverse endpoint comparison, terminal density, or source/common-mass
parameter closure is inferred.

VERDICT: **NO_GAP_FOUND in this scope.** Mathematical review, not formal
verification.

## 1. The scalar estimate includes all marks and has no artificial constant

For A<=1, the inequality `min(1,b)^2<=b` and the extra weight at most
one give a bound A, which is at most `2log(1+A)`. At A=0 both sides
vanish. For A>1 the radius `r=A^(-1/sigma)` is in (0,1). On its inner
ball the weighted integral is at most `r^sigma A=1`; on the annulus it
is bounded by the radial logarithmic mass; on the full exterior it is
bounded by the stable tail `|S^(d-1)|/sigma`. Since log(1+A)>=log2,
these constants are absorbed into C log(1+A). This proves D2 for
arbitrary measurable b without a radiality assumption.

## 2. The source carrier and logarithmic gain are exact

For the actual one-sided selector, its squared difference from the
upper baseline is bounded by `(u-ell)^2 min(1,b)^2` with precisely
`b=(delta^2 F)_+/(eF)`. The retained full curvature reserve bounds
`int b nu` by `R/(c_R eF)`. Thus D3 is pointwise at the SAME sender and
uses the actual row. It does not replace the original law with an
averaged coefficient or a posterior.

Normalize `dt dP_q` on [0,t0] by t0. Concavity of log then gives
D4 with `K_R/(c_R e_min t0)`, including the factor t0 outside the
logarithm. The argument remains valid if the pointwise reserve is
infinite on a null set, because its actual integral is bounded; the
finite K_R form follows by nonnegative truncation and monotone limits.

## 3. Exact own-birth improvement and its limits

The log chain rule has drift at most `a-R/F` after retaining the
additional nonnegative log dissipation. Its integrated inequality is

    E int R/F <= log F(0,Z0)-E log F(t0,Z_t0)+int a.

At an exact own zero birth these two deterministic bounds are
`beta log(ST)` and `beta log(S(T-t0))`. Their difference is exactly
`beta log(T/(T-t0))`; S cancels. This proves D5. The upper cap M is
irrelevant to this entrance calculation, but it remains relevant to
an arbitrary stopping restart. The candidate correctly does not use
D5 as the stronger restart-uniform BMO bound.

## 4. EAD is applied only in its declared occupation scope

The decomposition into the constant upper multiplier u and remainder
q-u is a bounded rank-one factor plus an even remainder. The ACTUAL
full row retains both positive stable bounds. D4 supplies EAD's
law-dependent critical square-Dini budget with its exact weight
`min(1,|w|^sigma)nu(dw)`, not merely a finite Levy-weight norm. Compact
entrances and the full upper stable bound supply the stated positive
sub-sigma moment. Thus the already audited EAD theorem gives the
phase-time occupation LlogL/UI conclusion for this same law after the
source premise is established.

The forecast coordinate change has determinant one at each time, so
it preserves the phase entropy integral. It does not turn a
phase-time assertion into a fixed-time endpoint assertion. EAD's
initial-time and horizon constants remain present, and no uniform
small-t0 claim is made for its base constant.

ISSUES: no material issue found. The actual-source logarithm is a
strictly sharper input than a global Hessian/precision budget, while
its use in a colour-transfer inequality remains a separate problem.
