# Independent audit of RHT35 original receiving-height tightness

20 November 2026. Reviewer: `/root`.

Exact source reviewed:
`notes/original_annular_receiving_height_weak_l1.md`, Git blob
`6a98126e77b478a1beadaa36677060c8c5c270ba`.

**Verdict: NO_GAP_FOUND in the explicitly stated finite-mark-channel,
given-original-law scope.** This is a written mathematical review, not
formal verification. The unrestricted target remains open.

## Checks

1. For a nonnegative original height with `(D+L)F<=A-B`, nonnegative
   terminal values and the stated stopped jump formula give both
   `E F(t wedge tau)<=Q` and `E integral_0^tau B<=Q`. These use the true
   exit value. No height-level stopping or new source law is introduced.
2. The proposed smooth concave truncation exists. Its chain remainder
   is positive, and at `F_source<=R/4`, `F_recv>=R` it is at least `R/2`.
   Its integrated full-row remainder therefore costs at most Q. The
   compensated small-mark calculation is legitimate under the finite-stage
   classical/localization assumptions already stated in R1.
3. Splitting by the source-height threshold, the high-source contribution
   is at most `Lambda nu(A) (4/R) integral E[1_(t<tau)F(t,Z_t)]dt`.
   This is bounded by `4 Lambda nu(A) T Q/R`. Adding the truncation
   contribution gives R10 with its displayed constants. The stable mass
   of the selected mark channel must be finite; the note retains that
   requirement and the resulting deterioration near the zero mark.
4. Integrating `min(M_A,C_A/R)` by layer cake at the crossing
   `R=C_A/M_A` gives exactly `C_A^p M_A^(1-p)/(1-p)` for `0<p<1`.
   It does not give a first moment, as the note explicitly observes.
5. The logarithmic remainder is `r-1-log r`; the inequality
   `r-1-log r>=r/2-log 2` follows by minimizing `r/2-1-log r`
   at r=2. Dropping the nonnegative B term, retaining the actual
   denominator, and using a nonnegative terminal logarithm yields R14.
6. For the separately scoped compactness corollary, bounded coefficients
   yield domination of the limiting marked measures by
   `lambda mu tensor nu` and `Lambda mu tensor nu` against continuous
   nonnegative tests. No limiting evaluation of the rough coefficient is
   asserted. The genuine joint lower trace permits continuous minorants
   on each receiving compact; generalized lower semicontinuity then
   transfers the p-moment bound. An annular and compact exhaustion gives
   finiteness at Lebesgue-almost every receiver velocity on the SAME
   original spatial occupation.
7. If two nonnegative extended heights have disjoint finite-height sets,
   a nonzero common component of their spatial occupations would make
   both heights finite at almost every velocity on that component.
   This contradiction establishes the stated mutual singularity only.

## Limits of the conclusion

The result supplies receiving-height tightness and a legitimate lower
trace on finite original mark channels. It supplies neither a spatial
density nor a positive common component between different cohorts.
Integrated bounds do not automatically provide a crossing-time trace.
The published proof is correctly explicit about these unresolved uses.

