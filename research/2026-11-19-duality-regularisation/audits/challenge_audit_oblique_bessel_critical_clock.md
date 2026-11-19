# Independent audit: oblique Bessel scores and the critical shear clock

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate read in full: `../notes/duality_oblique_bessel_scores_and_critical_shear_clock.md`, blob `5c51a5f875dbea549353aca15a0fc4adcccf6376`.

**Verdict: NO_GAP_FOUND in the declared auxiliary, matrix-feasibility and instantaneous-prior scopes.** No evolving-law counterexample or original regularity obstruction is inferred.

## 1. Own-direction score and matrix calculations

For the Bessel Gamma mixture, orders `(d+1)/2` and `(d+3)/2` give respectively the radial kernels proportional to `exp(-sqrt(2m)|w|)` and `(1+sqrt(2m)|w|)exp(-sqrt(2m)|w|)`. Direct differentiation gives the stated bounded logarithmic first derivative and bounded relative second derivative. Positive extra convolution preserves both bounds. A translation in `E_l=(-l,1)` can be transferred directly to the one-dimensional-in-shear convolution variable, so no Euclidean normalization factor of `sqrt(1+l^2)` is missing. The quotient rule gives O3. Applying the own-direction bounds to both `z` and its actual vertically convolved carrier gives O4 with that carrier, without substituting an unrelated density.

I reconstructed O7 by differentiating `R=q_xx+2l q_xv+l^2 q_vv`, including the two terms from `l'=kappa`. The physical transport matrix contributes exactly their negatives after division by `2kappa`. O8 is therefore a negative genuine variance. Under the specifically declared bounded physical velocity-diffusion premise, domination on the vector `(1,l)` requires `R'<=C h^2`. Since `Q(h)->0`, integration gives `R<=C h^3`. The positive-semidefinite monotonicity of Q then controls the difference of `(1,2kappa h)` and `(1,kappa h)`, yielding `q_vv<=Ch`, followed by `q_xx<=Ch^3` and `|q_xv|<=Ch^2`. This is a valid necessary condition; it does not establish the premise for an original nonlocal flux.

## 2. Uniform two-shear relative entropy

The decomposition in O12 has spatial shift zero and velocity shift exactly W. The product kernel's logarithm is Lipschitz in both latent marks, so either orientation of the translation KL is bounded by a fixed multiple of `|W|`. The original Bessel mark has a finite first moment. Joint convexity (and convexity in the second density for the reverse orientation) plus projection then gives both terms in O13 for every finite prior, uniformly in h. A common observation is a further Markov projection and cannot increase those relative entropies.

The physical Fourier transport commutator with `J_l` is `partial_l J_l`; subtracting `kappa^(-1) partial_h` gives exactly the two coefficients in O14. They cannot vanish simultaneously for distinct shears. The note correctly makes no assertion that either residual is a positive Markov generator.

## 3. Exact fine-scale entropy diagnostic

The invertible map from the independent marks has determinant proportional to `h^d`, giving O15. Differentiating the dilation and integrating by parts yields

`-H'(h)=(d/h) int [k_h-log(1+k_h)]`.

The background entropy is finite because the density is bounded and integrable at each positive h. The change of variables in O17 is dominated by `k_1`, proving that the bracket integral tends to the unit mass. No ordinary entropy of an arbitrary prior is being assumed here.

The two own-direction vector fields span the vertical derivative with coefficients independent of h. First and pure second derivatives are bounded relatively by O1--O2. The mixed own-direction second derivative is also bounded relatively: in the explicit independent-mark product density it differentiates one factor once in each mark. Thus the claimed uniform relative vertical Hessian, and hence the uniform `D_v^2 log(1+k_h)`, follow without an unmentioned h-dependent constant. Transferring two derivatives to the logarithmic factor in the first variation gives the uniform vertical Hessian of U. Its supremum is only `O(1+|log h|)`. The full original stable integral is therefore bounded by an integrable quadratic core plus that logarithmic outer-tail bound. This verifies O18 for every `0<sigma<2`, including the orders for which a linear tail estimate would fail.

Free transport fixes the zero point prior, so its exact derivative of this functional is zero. Combining this with the negative auxiliary derivative gives the positive `d/(kappa h)(1-o(1))` term in O19. The statement is an instantaneous diagnostic. It does not say that an actual positive-age law can retain that point prior, and it leaves actual chronology or an additional signed functional as explicit possible repairs.

## Audit boundary

The note does establish the stated uniform carrier comparison and the unavoidable critical clock for this particular two-shear point-prior mechanism. It supplies no source-compatible physical fine-face estimate, no uniform original occupation estimate, and no contradiction of the saved theorem.
