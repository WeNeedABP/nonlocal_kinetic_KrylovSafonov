# Independent review of the small-contrast Holder candidate

## Procedure Section 9 record

**CANDIDATE_VERSION:** Main proof `small_contrast_holder.md`, final frozen Git blob `4962c5331f142199a498714e2e0ec9a2bd78e2bb`. Supporting one-block proof `small_contrast_coupling_lemma.md`, frozen blob `6b5f84f0efb856192bf0f1fa46554a55ecce124a`.

The initial main proof read in full was blob `732d6b3a6798ded3124db26be2ec2b5f68fc8253`. During review the author inserted the positive Fourier normalization constant, giving `3afe70be7d9c4b1738b373eeb6031afa254798fd`, and then changed the infinite-chain time conclusion from `<T0` to `<=T0`, giving the final version above. The initial companion blob was `a98ad2eb0e4310a9a2034527c70b771f146feafc`; its only revision fixes a literal tab in a displayed subscript. I verified these exact change sets by reversing each replacement in the final bytes and recomputing the Git blob SHA-1 hashes. No other source change is included in this audit.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separately instantiated LLM reviewer `/root/small_contrast_independent_audit`, conducting written mathematical reconstruction on 2026-10-24. I did not author either candidate. I read `SUMMARY.md` first, the complete exact target and current checkpoint, the complete research procedure, both complete candidate files, and the changes above. This was not a pristine fresh-context packet: the required summary/checkpoint contained earlier research verdicts, the parent later reported its own preliminary assessment, and the author reported a separate focused review. Those assessments are not evidence for this verdict. I asked the author for the time-bound precision and version clarification. There was no theorem-proving assistant, numerical certificate, or outside expert review. The only executed computation material to this audit was source-version verification.

**SCOPE_CHECKED_AND_NOT_CHECKED:** SH1–SH6 in the main candidate and the complete SCC1–SCC4 one-block lemma in the companion at their frozen hashes above, including its measurable full-path gluing and precise filtration limitation, for every `d>=1`, `0<sigma=2s<2`, and sufficiently small structural contrast

\[
 (1-\varepsilon)a_0|w|^{-d-\sigma}\leq K(z,w)
 \leq(1+\varepsilon)a_0|w|^{-d-\sigma},
 \qquad 0\leq\varepsilon\leq\varepsilon_*(d,\sigma).
\]

The kernel is increment-even and may have arbitrary measurable dependence on the base, radius and direction. The solution domain checked is the explicitly stated local `C1(t,x)/C2(v)` classical domain, with derivatives continuous on compact interior sets and bounded measurable exterior velocity data. The estimate uses the essential norms of the solution and source. This is a proper-subclass, target-shaped Holder theorem. It does **not** establish the target for unrestricted ellipticity contrast, does not cover an interpretation of classical solutions permitting merely conditionally convergent principal values without this local regularity, and does not construct a limiting process for the original rough kernel.

**VERDICT: NO_GAP_FOUND** for the final frozen partial theorem in precisely that scope.

**ISSUES:** Two nonmaterial precision corrections were made and checked. In SH2.3 the raw Levy measure's Fourier exponent has a positive factor `c_(d,sigma)`; inserting it changes none of the estimates. In SH3 an infinite successful chain guarantees `sum tau_n<=T0`, not necessarily strict inequality. Equality causes no problem because the entire closed time allowance and the ambient closure are strictly inside the comparison region. The companion's tab correction is typographical. I found no remaining material gap; this is the result of written LLM scrutiny, not formal verification.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The non-coadapted path coupling is used only through conditional full marginal path laws at block starts. Each marginal is stopped at its own exit. The two own-exit identities give a potential inequality whose nonnegative surviving potential telescopes, charging all ambient failures by the sum of planned block durations. The same branch splitting telescopes the two extremal comparison inequalities. No optional-stopping assertion in the joint within-block filtration is needed. The detailed reconstruction appears below.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The density estimate is proved directly, so no uninspected stable heat-kernel theorem is required. The basic probabilistic ingredients are compensated Poisson construction, the square-integrable martingale maximal inequality, conditional distributions on standard Borel spaces, and the jump formula for bounded smooth tests. Their application hypotheses are checked below. The proof of the essential-norm repair was reconstructed directly; I did not treat a prior CB7 audit label as a substitute for that proof. The broader research procedure and summaries are context, not mathematical evidence.

## 1. Normalization, metrics, and exact parameter dependence

Under `t'=a0 t`, `x'=a0 x`, `v'=v`, both transport derivatives acquire the factor `1/a0`, so the normalized coefficient is `K/a0` and the source is `h/a0`. The transformed domain has fixed positive time/space margins depending only on `a0`; reversing this transformation therefore has the allowed dependence. With `gamma=min(1,sigma)/2`, both

\[
 d_*(z,z')=|v-v'|+|x-x'|^{1/(1+\sigma)},
 \qquad c(z,z')=d_*(z,z')^\gamma
\]

are metrics by subadditivity of powers at most one. The cost is translation invariant and homogeneous of degree gamma for kinetic scaling. In particular `gamma<sigma` and `gamma<1` are both available where the proof later needs them.

The contraction choices have the correct order: first choose `A` depending only on `d,sigma,gamma`, using the negative exponent `(gamma-1)/sigma`; then choose a positive `epsilon_*` so that the perturbation term is small. All choices can be uniform over `0<=epsilon<=epsilon_*`. The additional dependence on `a0` arises only from normalization and fixed localization margins.

## 2. Actual/free coupling and the weighted reference density

For fixed delta, the residual proposal intensity is finite. Interlacing independent stable baseline increments with the finite proposal times gives an actual process for every fixed Borel coefficient field. Acceptance uses the pre-jump state; hence it is predictable. Evenness cancels each finite-annulus first-moment compensator. This verifies the drift convention without assuming any first moment of the large tail. The construction is Borel in the initial state, absolute starting time and positive duration. It also gives the individual process restart property used for the own-path jump identities.

For the residual velocity difference `R`, jumps larger than `u` have probability at most `C epsilon tau u^(-sigma)` before time tau. Jumps of size at most `u` form a compensated martingale with expected quadratic variation at most `C epsilon tau u^(2-sigma)`. Before the first larger jump, this martingale equals the residual sum. The maximal inequality therefore proves the stated tail. Integrating

\[
 p\int_0^\infty u^{p-1}
       \min\{1,C\varepsilon\tau u^{-\sigma}\}\,du
\]

gives `C_p(epsilon tau)^(p/sigma)` for every `0<p<sigma`, uniformly in delta. The positional discrepancy is at most `tau sup|R|`. Applying the two moment estimates with `p=gamma` and `p=gamma/(1+sigma)` gives

\[
 \mathbb E c(Z_\tau,Z_\tau^0)
 \leq C\tau^{\gamma/\sigma}
       \varepsilon^{\gamma/[\sigma(1+\sigma)]}.
\]

This calculation does not assume independence between the accepted residual jumps and the stable baseline.

For the free density, positivity and homogeneity of

\[
 \int_0^1|\eta+r\xi|^\sigma\,dr
\]

give its lower bound by a positive multiple of `|(xi,eta)|^sigma`: vanishing on the unit sphere would require the entire affine function `eta+r xi` to vanish. Removing marks with `|w|>1` changes the exponent by a bounded quantity. The bounded-mark exponent is smooth; its first derivative is bounded by `C|zeta|` using sine cancellation, and every derivative of order at least two is bounded by a finite bounded-mark moment. Derivatives of its characteristic function thus have polynomial factors times exponential decay. The characteristic function, its inverse Fourier transform `q`, and the derivatives of `q` are Schwartz, uniformly for `ell in [1/2,1]`.

The removed endpoint marks are `(r w,w)`, with `r in [0,1]`. Their cost is bounded by `|w|^gamma+|w|^(gamma/(1+sigma))`, integrable on `|w|>1` because `gamma<sigma`. Subadditivity bounds the cost moment of the compound Poisson sum. Convolving `q` with this probability law gives

\[
 \int (1+c(z,0))|\nabla p_\ell(z)|\,dz\leq C.
\]

For completeness, if `a=(p-p_h)_+`, `b=(p_h-p)_+` have common mass `m`, coupling the residuals by `a(z)b(z')/m` costs at most `int c(z,0)(a+b)(z) dz`, by the metric triangle inequality. The common part costs zero. Integrating the density derivative along the shift yields cost `C|h|` for `|h|<=1`, with the cost weight handled by translation subadditivity. This verifies the weighted maximal coupling rather than confusing a Wasserstein bound with a total-variation bound.

At `tau=A r^sigma`, kinetic normalization makes the translation of the free endpoint centers at most `C A^(-1/sigma)`. Scaling the cost back produces `C A^((gamma-1)/sigma)r^gamma`. Adding the two actual/free discrepancies through the metric triangle inequality gives precisely SH2.5.

## 3. Measurable full-path gluing

The fixed rescaled block-path space is a standard Borel Skorokhod space; position paths are a measurable continuous-path component. For each starting parameter, the actual/free construction supplies a probability law on actual paths and free endpoints. The joint laws are Borel kernels in the starting parameters, since the finite-proposal recursion, path evaluation and time integration are Borel.

Jointly measurable disintegration can be seen explicitly by conditioning on refining countable endpoint partitions. For a countable determining family of bounded continuous path functions, conditional expectations are ratios of measurable joint probabilities on partition cells. Their almost-sure martingale limits determine the conditional path distribution. The set of vectors representing a probability distribution is Borel, using the standard Borel embedding of the space of probability measures; assign an arbitrary fixed path off that set. For each starting parameter, the exceptional endpoint set has zero mass for its own endpoint marginal. This suffices even when that parameter is the random state at the next block start.

Sample the free endpoints from the explicit maximal coupling, then sample actual paths from these two conditional kernels. Each actual/free marginal is exactly its original joint law, so both actual marginal path laws and all three terms in the cost triangle inequality have the required values. Applying this Borel kernel anew at each block boundary gives the stated conditional marginal laws given the entire completed-block history. It makes no claim of coadaptedness inside the next block, and none is needed below.

## 4. Shrinking blocks and own-exit localization

Let `A_n` denote arrival at stage n before applying that stage's termination tests. On every surviving launched branch, the endpoint contraction and deletion of nonnegative failed branches imply

\[
 \mathbb E[1_{A_n}r_n^\gamma]\leq\vartheta^n r_0^\gamma.
\]

At stages with `r_n<rho`, `tau_n=A r_n^sigma<=A rho^(sigma-gamma)r_n^gamma`; set tau to zero at a distance termination and retain the planned tau at a time termination. Summation proves SH3.2. Summing Markov bounds gives the distance-failure probability. A time termination means launched durations plus its last planned duration reach T0, so Markov's inequality for the total planned time gives its probability bound. No estimate uses a nonexistent block at a distance termination.

For ambient exits, condition on the complete block-start history and let each marginal stop at its own first exit or its own full block duration. Its full conditional path law is the actual one, so Dynkin's formula gives

\[
 \mathbb E\Phi(Z_i(\sigma_i))\leq\Phi(z_i)+C_\Phi\tau_n.
\]

The generator bound follows from bounded ambient velocity, bounded spatial derivatives, bounded function values, and bounded second velocity derivatives. On the union of the two exit events, the sum of the two stopped potentials is at least one; on the complement it is exactly the sum at the next synchronized endpoints. Adding the two individual identities therefore proves SH3.3. Multiplication by the stage-arrival indicator and summation telescopes the surviving potential. Potentials at distance/time terminations are nonnegative and can be dropped. Initial potential is zero. Thus the ambient-failure probability is at most `2 C_Phi` times expected launched duration, bounded by SH3.2.

This argument does not stop either marginal at the other's exit and does not assert a martingale property after conditioning on the within-block failure event. It applies individual stopped identities first, and only then splits their expectations into events. This is the key non-coadaptedness check.

On an infinite nonfailed chain, Tonelli gives summability of `r_n^gamma` and hence convergence to zero. The same large/small-jump estimate for the full coefficient yields expected block velocity supremum to power gamma bounded by `C A^(gamma/sigma)r_n^gamma`. Those powers are summable almost surely. Since `gamma<1`, the block velocity suprema themselves are summable as well, proving convergence of the velocity endpoints. Bounded ambient velocities and total time at most T0 give convergence of the spatial endpoints. The pair distance vanishes, so the limits coincide. The closed ambient and time allowance remain strictly interior, including the possible equality of total time with T0. No process construction at the accumulation time is used.

## 5. Essential norms, extremal selectors and cutoff removal

Interior continuity gives `|f|<=M` at every interior point. Clipping exterior values to `[-M,M]` changes f on a product-null set; by Fubini it changes collision integrals for almost every `(t,x)` on no receiving-velocity set of positive measure. Multiplication by a smooth velocity cutoff supported strictly inside B1 produces a globally bounded, velocity-smooth `G`, with `|G|<=M` everywhere. On the fixed base-velocity comparison region all altered receiving values are separated from the base, so their collision contribution is bounded by `C Lambda M`.

Consequently the extremal inequalities hold almost everywhere with `H0=H+C Lambda M`. The cutoff G and its local derivatives are continuous on compact comparison sets. For small increments the uniform second-difference bound is `C_G|w|^2`; for large increments it is `4M`. These give dominated continuity of both extremal operators. Together with continuity of TG, this promotes the inequalities to every comparison base, removing any exceptional-source-set issue before a stochastic identity is applied.

The sign of the second difference gives exact even Borel maximizing/minimizing coefficient fields. Replacing them by ell below delta changes their operators by at most `C_G delta^(2-sigma)`, uniformly on the fixed compact comparison region. Their global extension and finite-proposal construction are therefore within SH2. A smooth spatial/time test cutoff can be placed outside the closure of the stopping region; velocity jumps do not alter spatial or time coordinates, so this does not change the relevant collision value at a pre-exit base.

Backward Dynkin's formula has generator `-T+L`. Thus the upper inequality gives `G(start)<=E G(own stop)+(H0+e_delta)tau`, while the lower inequality gives the reverse one-sided comparison. The two processes may have different extremal kernels, which was explicitly allowed in SH2.

Split their expected stopped difference into the ambient-failure event and its complement. The former is bounded by `2M`, even though the own stopping times differ; the latter is the next synchronized endpoint difference. Distance/time termination costs at most `2M` as well. This proves the finite-stage telescope. A successful meeting contributes zero. On an infinite nonfailed chain, the endpoint difference tends to zero by the already established convergence and uniform continuity of this fixed G on the compact comparison closure. Bounded convergence removes the remaining endpoint term. The source and failure bounds then prove the equal-time estimate.

Crucially, delta tends to zero only after fixing G and the comparison geometry. The derivative-dependent constant `C_G` occurs only in `e_delta`, which vanishes. The contraction, localization and probability constants are uniform in delta and do not depend on derivatives or radial complexity of the original coefficient. No rough-process limit or convergence of solutions is being assumed.

## 6. Time estimate and final conclusion

For one backward comparison of duration h, the same own-exit potential gives exit probability at most `Ch`. The global finite-cutoff process has `E sup|V-v|^p<=C h^(p/sigma)`. For `a=gamma/(1+sigma)`, integration of the velocity gives

\[
 \mathbb E|X_h-x|^a
 \leq C h^a+C h^{a+a/\sigma}
 =C h^a+C h^{\gamma/\sigma},
\]

and `E|V_h-v|^gamma<=C h^(gamma/sigma)`. Initial velocities are in a fixed bounded set. On no exit, the endpoint lies in a slightly larger compact interior set where the equal-time estimate has already been obtained. On exit, charge `2M`. The two extremal one-sided comparisons, followed by delta removal, yield the time modulus `C(M+H)h^a`; all other powers above are at least a for `0<h<=1`.

Fixed-margin coverings and boundedness handle distant point pairs. Combining time and equal-time spatial/velocity estimates yields the Euclidean exponent `alpha=gamma/(1+sigma)` and the stated norm bound with allowed constants. This completes the reviewed small-contrast implication. The arbitrary-contrast research target remains unresolved by these files.
