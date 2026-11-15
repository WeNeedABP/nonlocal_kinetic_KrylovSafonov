# Audit: small-contrast spatial-density stability and compact-cohort overlap

Date: 2026-11-15 UTC.
Reviewer: /root/independent_route.
Reviewed SDS v1:
notes/lag_small_contrast_spatial_density_stability_and_compact_cohort_overlap.md,
blob 574ce9067a7d6892efd72e3b8fcb3f2365dd518d.

Verdict: **CHECKED / NO_GAP_FOUND in the stated small-contrast fixed-envelope scope.**

## Provenance and review boundary

I coauthored CFR, authored AFC, and audited CFE's extension interface.
This review is therefore a fresh reconstruction of SDS's new
nonzero-order stability and baseline-overlap argument, conditional
on those explicitly inherited results. It is not a new independent
audit of my own prior Fourier-column proof. My separate COR argument
uses ball reachability and output Holder columns, rather than SDS's
perturbative comparison; it is not an input to this review.

I read the entire frozen SDS blob and reconstructed the estimates.

## Checks

1. In the actual finite-activity expansion the K=0 term is the full
constant-row law from the SAME initial measure. Removing exactly
that term leaves the sum over K>=1. The independent row bound
W_K<=a_0^(-K) gives the pointwise O(kappa M) difference bound at
every frequency. No cancellation, phase-density representation,
or initial velocity moment is being presumed.

2. CFR's complete block bound can be summed from K=1 rather than
zero. With the stipulated structural reserve r<=1/2, the sum of
(K+1)^B r^K is O(r), so the integrated absolute-Fourier block
bound retains a linear kappa factor. Both its L1_t and pointwise
L-infinity_t bounds contain that same factor. Scalar interpolation
therefore gives O(kappa), not merely O(kappa^(1/q)).
The weighted dyadic summation and low-frequency bound are exactly
in the stated AFC range.

3. MTS fixed-frequency actual-law convergence passes the difference
from the unchanged baseline and both bounds by Fatou. The argument
does not sum the frequency-growing coupling error or silently use
a full-activity formal Dyson expansion.

4. A physical time shift changes zeta_j to zeta_j-s xi_j and leaves
the fixed positive envelopes intact. A finite dyadic age cover
of [h,H], followed by the triangle inequality and Fubini, gives
the literal source-time mixture estimate SDS6. Births are not
moved to a common time; both comparison laws use the same birth
measure.

5. The stable spatial symbol is a_0 tau^(1+sigma)/(1+sigma).
The subordinator Levy density in SDS8 has Laplace exponent
lambda^(sigma/2): integration by parts yields the Gamma
normalization. Its small-jump first integral and large-jump rate
are finite, and the Laplace transform at infinity proves strict
positivity. Gaussian subordination and scaling then give a
strictly positive compact lower bound without any truncation of
the stable tails. This argument is self-contained and is
uniform on compact positive lag intervals.

6. The min-function comparison in SDS10 is correct for
unnormalized positive cohorts. It exposes the additional smallness
depending on compact geometry, lag strip and mass ratio rather
than identifying it with the universal CFR threshold.

7. The original-even large/small jump split gives the stated
uniform velocity tail without requiring a full-tail first
moment. Removing only the endpoint observation |V_t|>R loses
at most its integrated mass, and the compact lower ground bound
preserves the remaining spatial overlap. The final common spatial
decoder inequality is the exact minimization
ab/(a+b)>=min(a,b)/2.

## Native scope clarification

SDS's final generic warning against replacing a phase field by a
spatial decoder is correct. For the SPECIFIC saved native family,
however, the required common spatial decoder is already supplied
by NLA9, blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
NCM1, blob 31486bd63d25acf9b11c776f089dc4fd977e7c5e, supplies
compact positive birth mass for each color. NLA7 compares the
natural prefix law on the fixed horizon to endpoint g weighting.

Thus the exact conditional native application should identify
GSM's membership in the uniform small-contrast fixed-envelope class
as the remaining gate. No such membership follows from its
smoothness. In particular GSM1 uses a nonlinear folded selector
with amplitude Lambda/2 around (Lambda+lambda)/2; even when the
original ellipticity contrast is small, that formula supplies
neither the required small amplitude nor a fixed Fourier envelope.
This is a scope refinement, not a gap in SDS's stated theorem.

The author has been notified and plans a separate source-scope
addendum; the frozen SDS v1 mathematical proof remains unchanged.

This audit is newly saved through the GitHub connector after the
executor became unavailable.
