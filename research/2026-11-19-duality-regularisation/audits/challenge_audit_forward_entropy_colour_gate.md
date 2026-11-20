# Independent audit: source-paid forward entropy two-colour gate

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read in full: `../notes/duality_forward_entropy_two_colour_gate.md`, blob `f75446b77b73a807eee2b1c1e868a60b06a9bf1a`.

**Verdict: NO_GAP_FOUND in E1--E11 in their declared same-law and conditional-gate scopes.** The order-b entropy threshold is valid and sharp given only the stated reference overlap information. No successful native parameter choice is supplied.

## Binary testing inequality and sharpness

For disjoint own-colour sets, a common reference submeasure of mass b gives `p_0+p_1>=b` for the two reference complementary-set probabilities. Data processing gives each binary KL in the correct forward orientation. Joint convexity combines them at their averages. The derivative in the second argument is positive above the first argument, so replacing the average reference error by b/2 is valid when the total actual error is below b. The derivative in the first argument is negative in this same region, which justifies using an upper bound on the actual error. All endpoint conventions agree with the limiting binary formula.

The four-point example has common mass exactly b, disjoint own sets of reference mass `1-b/2`, and constant likelihood on each own/complementary part. Both data processing and joint convexity are equalities. It verifies the stated sharpness and the zero-error threshold `-2log(1-b/2)=b+O(b^2)`.

## Actual forward path entropy and reserve payment

For the one-sided selected row, the full preterminal L1 difference from the upper reference has a deterministic finite bound. The logarithmic likelihood is absolutely integrable under the actual law. Taking its actual-law expectation gives exactly `int[q log(q/u)-q+u]`, so E3 is an equality for the phase-path law from the same entrance. Finite-annulus passage does not change the row or discard a receiver.

Taylor's formula around u, using `q>=ell`, gives E4. The one-sided selector then bounds the squared difference by `Delta^2 D_+/(eF)`, and the actual retained reserve bounds `int D_+` by R/c_R. This proves E5 with its displayed constant. The same-law logarithmic source, already independently audited, gives E6. At the exact own birth and the preterminal positive floor, its endpoint difference is precisely `beta log(T/(T-t0))`; neither the global cap logarithm nor a new starting-state supremum is needed. Approximate classical births retain their literal error before the j-first limit.

## Preterminal application and remaining tradeoff

The output entropy is bounded by the path entropy through data processing. The low sets in E8 are the actual separate-envelope sublevels on that same output time. Combining this with E1 proves E8--E9 without constructing an actual common submeasure and without asserting a terminal density. The source/retention bounds must still refer to these same selected laws and sets.

For `t0=theta T`, the minimum of the selector parameter is `e0(1-theta)^k`. Dividing the retained source bound by that minimum gives exactly the two terms in E11, including the exponent `e0^(-sigma/2)` on the rounding contribution. The increase of rounding error when e0 is enlarged remains present in the retention side. The newer sublinear source bound can improve that side, but does not by itself make the strict binary-entropy gate hold.

This audit covers the candidate's self-contained probability and new source-interface calculations. Its historical EFO/DBC comparison is retained as provenance, not enlarged into a new unrestricted communication theorem.
