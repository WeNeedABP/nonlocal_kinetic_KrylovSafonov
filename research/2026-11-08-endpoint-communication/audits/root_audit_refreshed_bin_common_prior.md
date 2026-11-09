# Root audit: refreshed source bins use one weighted prior

Date: 2026-11-09 UTC. Reviewer: `/root`.

Reviewed the complete RBP source, `notes/multiplicative_source_bin_refresh_and_common_prior_birth.md`, frozen blob `d7a570f3b791ba9b1b64ef2cd39a20800e3eaa11`, including its stated EAS/FAR/MAS scope. The root had discussed the ordinary-versus-weighted tensor mismatch and requested a common-prior construction, but did not derive this marked-bin protocol. This written review is scoped to its actual statements.

## Checks

1. The aggregate event mark has mean at most one and a uniform p moment. The stopped jump formula for `W^p`, using `(1+x)^p-1-px <= C_p x^p`, gives the stated Gronwall bound for `1<p<=2`. Uniform integrability then makes the positive product likelihood a true martingale, including conditionally on the immutable tag. It changes the selected physical intensity by exactly `f h`.
2. Classifying actual selected events into ordinary and added parts gives the displayed joint generator. The original row does not read the auxiliary labels. Consequently each outgoing bin is formed from the SAME unlabelled weighted history population, while the incoming partner in bin j is `d rho_j`. Individual bin tag masses can change; only their sum is conserved.
3. On the no-added-event subpopulation the likelihood product cancels the product of classification probabilities exactly. The remaining exponential is at least `exp(-F_0)`. This proves the pointwise joint bin/tag/phase floor, rather than merely a marginal variation statement. Homogeneity and coordinatewise monotonicity of binary risk give the coarse-risk floor.
4. The total tagged-mass cancellation gives the source error difference after summing bins. Since the true incoming partner is dominated by the live population, the upper source cost is `f r`, and the negative term retains both literal birth risk and its actual receiving refit. The directed and logarithmic equations use the original frozen-bin bulk row. A complete physical row with a frozen bin would miss the explicit postreceiver label-update correction.
5. The revealed spatial source is generally NONZERO. Its exact incoming and outgoing measures are retained in RBP17--19. Hiding the bin removes that source only in the unlabelled projection. For fixed additive probability kernels, conditioning on the incoming observation and bin gives the exact nonpositive phase and spatial reset squares. No such common-channel sign is asserted for a general history-dependent source.
6. The normalized birth theorems require a common prior across bins at each parameter value, not a prior independent of copy time. RBP supplies precisely that condition. Its native decoder transfer uses the bounded error and Hölder's inequality, with exponent `1-1/p`; it does not transfer an unbounded curvature clock by that argument. Global current realization is restricted to the separately stated moment/output-cutoff hypotheses.

## Verdict and limit

**NO GAP FOUND in RBP's stated marked-law construction and information identities.** The gain is a common weighted prior for all actual revealed births, a true no-added-event floor, and an exact paid source/refit ledger. The added spatial label source is a real cost. Neither positive-age score propagation nor an upper bound for the live covariance current is established. Infinite-clock terminal labels are outside this finite-clock theorem and must not be inferred from MQC's unlabelled terminal likelihood alone.

