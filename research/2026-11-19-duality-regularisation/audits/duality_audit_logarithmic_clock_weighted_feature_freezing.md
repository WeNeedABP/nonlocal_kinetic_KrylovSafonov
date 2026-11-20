# Audit: source freezing under the actual logarithmic clock carrier

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

Candidate: `../notes/challenge_logarithmic_clock_weighted_feature_freezing.md`, exact blob `7550048d9589a9076fed0208ce08f53d25b799b0`.

Scope: the complete argument L1–L17, its raw-clock counterexample, and its stated full-mark/conditioning limits. Result: **NO_GAP_FOUND in the declared actual-history scope**. This is an independent mathematical review, not formal verification or a resolution of the unrestricted target.

## Inputs and conventions checked

The reviewer read the complete candidate and the complete coherent-feature source `duality_characteristic_square_root_features_and_once_paid_current.md`, blob `56f9d01231e3a51fda00c6efa620b396ecaf9e06`. The previously reviewed polynomial-observer source, blob `7553bcb849a8ea7e2692c7c854558ac8c62280f9`, supplies precisely `log(1+kappa q s)/s`; the carrier is not the raw clock mark `q`. The actual marked-history and Stein-realization sources SLC `0ac7846692123919dd33a0fde7ac3a9e86608b18` and SDR `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4` were read in full in this window. The native ZDH `5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78` and ODP `9edd85a43b8cd33bbb186cfeefc1c6de509875ac` sources were likewise read in full.

The original-law source assumptions L3 and the optional reverse-capacity premise L6 are explicit. No source inequality is asserted after revealing the future clock. The auxiliary Gaussian-mixture mark is revealed with the actual current mark, independently of the original future given that mark; this is sufficient for the honest optional-time conditioning used in L12.

## Reconstructed estimates

1. **Raw clock failure.** At the first mark in `[1,2]`, the bounded adapted source ramp contributes its full mass to a future source window once `r>=epsilon`. The candidate's lower bound L2 follows from that one term. The variant triggered by the first mark above one can have infinite mark-weighted expectation. Both are method counterexamples, and neither is presented as a native classical-profile counterexample.

2. **Source and root-jump moments.** Boundedness of both features gives the conditional future source potential `E[A_H-A_v|F_v]<=2+2cH`. Iterating the reverse Stieltjes identity for a continuous increasing process gives the factorial integer bounds; interpolation preserves a single factor `E A_H`. For the native absolutely continuous source, conditioning inside its predictable density is legitimate. The optional root-jump process has jumps at most two. Its conditional future expectation is bounded by the same source potential, so level stopping with an overshoot of at most two gives geometric tails after the first crossing. The first crossing and the subthreshold contribution are both controlled by its first moment. This proves L7 without an unjustified equivalence between optional and predictable moments.

3. **All clock sizes.** On a time interval of length `h`, the rescaling `q -> kappa_h q` has intensity independent of `h`, because `h kappa_h^alpha` is constant. Small marks have an exponential moment for the sum of `F(q)`, since `F(q)=O(q)`. Large marks have a Poisson count, and the sum of their logarithms has an exponential tail. Therefore the block sum of `F(q)` has the stated stretched-exponential tail `exp(-c sqrt(x))`. A union bound over `O(1+T/h)` blocks yields an `Lp` rolling maximum of order `log^2(2+T/h)`. Compensation gives total expected weight `O(T/h)`. No positive moment of the stable clock itself appears.

4. **Source window chronology.** Each source increment is counted only by marks in the immediately preceding interval of length at most `2h`, giving the pathwise bound L11. At the completed current mark, conditional root increment control follows from the lower drift of the square root and the original feature decomposition. Applying this first to finite selections of actual marks and then taking monotone limits retains the original law. Hölder uses the source/clock moment bounds and does not presume that source and clock are independent. The same argument with the optional root-jump process pays the pre/post-current correction L14.

5. **Complete-clock projections.** L15 is conditional Jensen under the complete-clock disintegration. It is used before returning to the unconditioned actual law. The current mark and its fraction weight are measurable under that disintegration, so multiplication by the nonnegative weight is legal. Only after averaging does the proof invoke the honest original source filtration. This order avoids the forbidden inference that the native source inequality survives conditioning on the future clock.

6. **Band scaling and carrier.** On `h<=r<=2h`, the Student width `ell_h=h^(1+1/sigma)` gives `r^2/ell_h^2<=C h^(-1/alpha)`. Integrating the fraction weight is thus dominated by `F(kappa_h q)`. The squared-root estimate has size `delta_A^(1/p) log^2(2+T/h)+cT`, while the total comparison measure has mass `O(T/h)`. Cauchy–Schwarz, followed by the band length `h`, gives exactly the factor `sqrt(Th)` in L17. Squaring the bounded conditional roots loses at most a factor two. Common observation channels contract the resulting `L1` difference; homogeneous Brier and the stated `E_2` risk have bounded first variations.

## Surviving limits

The result pays the replacement of coherent future-target features by the **actual pre-current native features**, under the declared logarithmic Student history weight. It does not pay the remaining history risk, prove a positive communication face, turn full-phase separation into spatial separation, or remove observer-width derivatives when joining different rectangles.

The dyadic error is summable because it is `sqrt(h)` times a logarithm. An additional factor `h^(-gamma)` preserves this conclusion only for `gamma<1/2`; no arbitrary power-clock transfer is licensed. A signed-source or killed-cohort extension requires its own source ledger. The optional root-jump premise is not automatic for arbitrary bounded features, but it is explicitly provided by the native reverse capacity in this application.
