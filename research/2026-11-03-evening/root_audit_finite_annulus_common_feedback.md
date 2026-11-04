# Independent audit of the finite-annulus common-feedback bridge

Date: 2026-11-04. Auditor: `/root`.

**Verdict:** CFB is a valid auxiliary theorem under its stated finite-annulus hypothesis. Its closing inequality is proved; the sharp-family input needed to make its right-hand side small remains unproved.

## Frozen source and audit scope

Read completely and checked independently:

`defect_finite_annulus_common_feedback_bridge.md`, Git blob
`1117cb9c7606cb67a7e2d1c282634a66c776588b`.

The actual MRA and BMA constructions were previously independently audited. CFB uses their deterministic additive baseline plus a bounded, nonnegative remainder on one finite-measure annulus. It does not claim a general Markov-mimicking theorem for all rough stable rows.

## Checks of the construction

1. **Joint conditional rows.** Conditional expectation on the finite measure `dt dP 1_S nu(dw)` produces Borel rows with the required bounds. Reflection symmetrization is legitimate because the old row and the reference mark measure are even. Values on conditional null sets can be filled with the baseline without imposing a common version on unobserved populations.

2. **Literal tagwise processes.** An independent rate-`M=B nu(S)` proposal process and the additive baseline construct the Borel state-dependent row by finite recursion. Rejected proposals leave the state unchanged. All velocity truncation corrections from the finite even remainder cancel. This gives uniqueness for this bounded perturbation, not for arbitrary infinite-activity state dependence.

3. **Marginal preservation.** The old law and the constructed tagwise law both satisfy CFB5. For smooth bounded terminal tests the baseline material identity cancels its infinite-activity term; the remaining operator has norm at most `2M`. Localizing the transport term uses bounded tests and pathwise local velocity boundedness, not a global first stable moment. Terminal stochastic continuity and bounded convergence give the limit. Equality against smooth compact tests identifies a finite measure, so the resulting kernel-measure identity extends to bounded Borel tests. Total-variation Gronwall then gives equality of every one-time tagged marginal. No equality of the old and mimicked path laws is inferred.

4. **Direction and normalization of entropy.** The finite-annulus likelihood is in the direction `P^m || P^c`, with unchanged joint initial tag/phase law. The compensator ratio is bounded above and below, and the changed set has finite activity. The entropy is therefore the old-population integral in CFB8. Evenness cancels the drift correction. The arithmetic conditional mean minimizes the common-row likelihood cost pointwise. Taylor's formula for `a log a`, whose second derivative is `1/a`, gives both constants in CFB9. Thus the exact ambiguity-weighted row action, rather than an unobserved population, is charged.

5. **Endpoint comparison.** Pinsker with `TV=sup_A` gives CFB12. The terminal error is a single joint `[0,1]` test, so its transfer costs at most that TV. For equal initial tag masses, the conditional terminal gap equals `1-2e`; its comparison with the common law costs `2 TV`, as displayed in CFB19.

## Independent smoothing check

For the constant isotropic stable baseline, write the velocity as Brownian motion subordinated by a positive `sigma/2`-stable clock. Conditional on this clock, the endpoint pair is Gaussian with covariance proportional to the Stieltjes integral of the rank-one matrices associated with `(1-u,1)`.

The two physical intervals `[0,1/4]` and `[3/4,1]` are separated. For any two times in these intervals, the sum of the two rank-one matrices has a uniform positive lower eigenvalue. Integrating their product-normalized clock measures therefore bounds the total covariance below by a fixed constant times the minimum of the two clock increments. Every negative moment of either increment is finite, by its Laplace transform. Averaging the Gaussian derivative estimate proves integrability of the phase-density derivatives. Kinetic scaling, including the initial shear, gives CFB15. Adding independent deterministic baseline remainder cannot increase TV.

Before the first *potential* extra proposal, the process is exactly this additive baseline. Conditioning on that independent exponential time gives CFB16 even when the later backward payoff is only Borel. Its range stays in `[0,1]`. The integral of `M exp(-Ms)s^(-gamma/sigma)` is finite for `gamma<sigma` and equals a fixed gamma-function constant times `M^(gamma/sigma)`. This verifies CFB17 without silently applying a classical-solution estimate to a rough backward expectation.

## Quantitative boundary retained

BMA gives `M <= C kappa^(-sigma/(2-sigma))`. Its currently available noisy-risk transfer has additive error `C kappa a^(-2)`. Keeping that error bounded already forces `log(1/a) <= (1/2)log(1/kappa)+O(1)`. The inherited trace estimate decays only as a power of this logarithm. Consequently CFB22 is not a small guaranteed bound.

This comparison concerns available upper estimates. It does **not** prove a positive lower bound for the actual action, rule out a better coupling, or refute the target. A new estimate of CFB10, including its actual mark dependence, remains the concrete unresolved input. The unrestricted exact problem is not resolved by this audit.
