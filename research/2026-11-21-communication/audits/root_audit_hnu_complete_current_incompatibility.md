# Independent audit of HFC36 version 2

21 November 2026. Reviewer: `/root`. Source reviewed in full:
`../notes/particle_hnu_complete_feature_compactness_incompatibility.md`,
Git blob **7f367f6deeef289bb0085154048f9ab82aefa361**. The review uses the
exact HNU35, RTM35 version 4, and FMC35 recovered version 3 interfaces
identified at the end of that source.

**Verdict: NO_GAP_FOUND for the incompatibility assertions as stated.**
This is an exclusion of an additional compact-support conclusion. It
does not invalidate HNU, RTM, FMC, or the original mathematical target.

The static part is a compactness argument with a continuous injective
moment map. The summably weighted complete feature family gives norm
continuity on probabilities supported on a fixed compact set. Disjoint
compact source supports therefore have disjoint compact moment images.
The squared-distance identity gives HFC4 with the stated factor. For
the uniform variant, the closed separated-support condition is stable
under product weak convergence; injectivity excludes a zero minimum.

For the dynamic part, the exterior test can be chosen smooth,
nonnegative, compact, identically zero near the entire purported source
compact, and positive on a fixed receiving velocity ball above its
spatial projection. Both its material derivative and its small-mark
compensator vanish at every source. Its nonzero source increments lie
in one finite annulus. The full residual row is bounded below by
`lambda/2`, so its ordinary drift is at least a strictly positive
constant depending on that compact and test.

Rewriting the actual target equation as HFC7 subtracts exactly the
shared baseline compensator. Its remaining drift and ordinary Poisson
sum are nonnegative. Consequently a target initialized at zero rises
at least linearly, while the putative compact-supported optimizing
moment remains zero. The quadratic mismatch lower bound HFC9 is
therefore valid before the live stop. At the complete-current level,
the same positive test directly contradicts a moment that stays zero;
no finite-stage limit or support theorem is needed for Section 4.
Countably many rational times on the live interval suffice to make
this an almost sure contradiction.

Version 2 fixes the finite-stage quantifier issue: all integer-box
exterior tests are included, with positive summable weights, BEFORE
the family and the proposed uniform compact bound are considered.
After K_M is given, the witness test is selected from that already
fixed family. It is not added to an experiment whose constants were
proved only for a smaller feature set. Its weight may be small but is
fixed and positive; the `sqrt(kappa)` contradiction still applies.
The source maximal budget and common center exit bound leave positive
probability of a fixed live interval. Stopping earlier at an actual
exit does not evade that argument.

Finally, the sign diagnosis in HFC12 is correct. The endpoint label
multiplier used in HNU has a favorable sign. A complete physical
multiplier does not: the exterior target is positive while its compact
moment is zero, so the coefficient of a positive exterior receiving
feature is negative. A small moment mismatch cannot justify discarding
its kappa times multiplier. This identifies an actual missing line in
the proposed transfer, rather than merely a lack of a current proof.
