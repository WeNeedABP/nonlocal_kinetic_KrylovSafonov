# Review of the all-order spatial derivative theorem

CANDIDATE_VERSION: complete ASD1–ASD6 in `all_sigma_spatial_derivatives.md`, frozen Git blob `142055b8bfbcb107983a4732a2078b671237db32`.

PROVENANCE: root proposed deleting the large jumps and restoring them through finite proposals. `/root/theorem_interface` identified the short-gap rescaling issue and proposed retaining any polynomial gap loss before recovering and scaling the full class. The author then supplied the explicit Volterra inverse and complete proof. The reviewer read and reconstructed the full frozen candidate, using the exact all-order weighted Fourier theorem CFO1.4 (`89101a60b6afba1373f5c74e6b8c69d73a740373`, separate audit `e1f3881c125b49de9600f0c2d4c68ed6b2ffe37e`). This is a separate-worker written review with the joint discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** for ASD1.1 in the stated position-independent common-baseline class, for every `0<sigma<2`. The deterministic positive weight is retained, and the initial probability need have no moments. No position-dependent or limiting-process conclusion is included.

## Deleted-tail Fourier estimate

After deleting jumps larger than one, the added constant lambda tail is an independent compound Poisson process of rate `q`. Its addition restores exactly the CFO hypotheses: the original deterministic baseline remains on the unit ball, the baseline outside is lambda, and the residual is nonnegative and vanishes below `min(delta,1)`.

Conditioning on the added tail gives the ordered-jump expansion of `exp(q(t-s))P^+` in terms of the small-jump propagators and insertions of `qJ`. The signed Volterra inverse in ASD2.2 is valid for these nonautonomous weighted propagators. On substituting the positive expansion, terms with a fixed positive number of insertions cancel by the binomial identity; ordered simplex integrals and bounded Markov factors make the rearrangement absolutely convergent. Thus no strong continuity on the bounded-Borel supremum-norm space is silently used.

Each product of `n+1` factors of `R` has norm at most `C^(n+1) exp((q-c|xi|^kappa)(t-s))`. Summing the remaining ordered `qJ` insertions gives the additional factor `exp(Cq(t-s))`, exactly the exponent in ASD2.3. Instantaneous jumps do not themselves add to the time-integrated weighted phase, so this argument applies unchanged to the stated Borel weights.

## Polynomial short-gap loss

All remaining jumps have size at most one. Evenness removes the finite-annulus drift, and the quadratic variation is bounded by `C Delta`; consequently the conditional L2 maximal excursion bound is uniform for every stable order below two. The centered block phase is at most a fixed multiple of `Delta` times that excursion, giving the second moment `C Delta^3` and the first moment `C Delta^(3/2)`. These facts justify operator-norm first differentiation and a Lipschitz derivative increment, without using a nonexistent large-jump moment.

The exact three-block conjugation preserves the deleted-tail Fourier decay. A derivative and its first difference use at most two factors, leaving an unchanged Fourier-decaying block. Bounding the remaining powers of `Delta` by one gives ASD3.3. Integrating a frequency polynomial of degree at most `j` against `exp(-c Delta |xi|^kappa)` costs at most `C_j Delta^(-(j+1)/kappa)` for `Delta<=1`; derivative and shift terms have no larger degree. Thus `K_j=(j+1)/kappa` suffices in ASD3.4.

The TV-valued inverse transform is legitimate by continuity and Bochner integrability. Integration by parts and the shift `pi/x` now give a `|x|^(-2)` tail because the first-derivative increment is Lipschitz. Integrating the tail and the bounded central part gives the finite polynomial loss ASD3.5. This is deliberately not asserted to be the intrinsic kinetic exponent for the truncated process.

## Restoring the actual full process

The entire configuration of independent upper proposals with `|w|>1` can be conditioned on: times, increments, and acceptance uniforms, not merely accepted jumps. Future small-noise increments remain independent under that conditioning. Between consecutive proposal times the actual transition is the small-jump one, and at a proposal the prescribed Borel acceptance map changes only velocity. Its pushforward is a Markov TV contraction and commutes with spatial translations.

The intervening small-jump transitions are likewise spatially translation invariant. Therefore a finite spatial derivative measure produced in one gap can be propagated through all later operators with no increase in TV. This commutation does not require Feller continuity in velocity. For example, it follows by first mollifying only in the spatial variable, using commutation with that convolution, and passing the distributional derivative with its uniform measure bound. Thus the Borel acceptance maps create no hidden differentiability requirement.

For a fixed proposal configuration a longest gap has length at least `1/(N+1)`. The law entering it is a probability, regardless of the sizes of earlier conditioned marks. Applying the derivative estimate to that gap and propagating forward gives `C_j(N+1)^K_j`. The total proposal count is Poisson with a fixed finite parameter, so its polynomial moments are finite. Averaging the distributional derivative bounds proves the full unit-time estimate. There is no multiplicative `2^N` loss and no moment assumption on any large mark.

Finally, kinetic scaling is applied only to the restored full stable-comparable class. Its bounds, deterministic baseline, weighted phase bounds, and positive residual cutoff are preserved. The spatial derivative contributes exactly `(t-s)^(-j(1+1/sigma))`. The estimate is uniform in every deterministic initial state, so mixing gives the arbitrary initial-law version. The candidate correctly keeps separate any subsequent auxiliary-time integrability restriction and does not infer an all-order flux bound from the derivative theorem alone.
