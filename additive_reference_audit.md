# Separate audit of the fixed additive-reference extension

## Procedure Section 9 record

**CANDIDATE_VERSION:** `additive_reference_holder.md`, frozen Git blob `52bca3182baa9a51b2a881753d25ed247f6e2272`, read completely and hash-verified. The dependencies are SH1–SH6 at `4962c5331f142199a498714e2e0ec9a2bd78e2bb` and complete SCC1–SCC4 at `6b5f84f0efb856192bf0f1fa46554a55ecce124a`, already reconstructed by this reviewer in `small_contrast_independent_audit.md`, blob `4176efe66d8c2d2ed047a287c9c049930e76fc2f`. The source versions currently on disk have subsequent status-only edits; the mathematical dependency versions covered here are the frozen versions just identified.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate LLM reviewer `/root/small_contrast_independent_audit`, on 2026-10-24. This is a continuation of the earlier SH/SCC audit, not a pristine fresh-context review. The reviewer read the research procedure and exact target in the earlier audit, revisited the summary index, independently reconstructed the proposed fixed-reference change, then read the complete frozen extension. The author sent a pre-draft mathematical outline. Before freezing, the reviewer asked that joint Borel measurability of the duration-dependent density be stated explicitly; the author added the Fourier-inversion justification. That limited interface contribution is disclosed rather than presented as complete independence from the construction. The reviewer did not write or modify the proof file. No prior assessment, numerical experiment, outside expert certification, or formal proof assistant is used as evidence for the verdict.

**SCOPE_CHECKED_AND_NOT_CHECKED:** The complete fixed-reference partial theorem AR1–AR4, together with AR5's precise exclusion of the time-dependent-reference case. For every `d>=1`, `0<sigma=2s<2`, and fixed even Borel coefficient `k0(w)` satisfying `0<lambda0<=k0<=Lambda0`, the theorem applies to arbitrary measurable increment-even perturbations satisfying

\[
 |k(t,x,v,w)-k_0(w)|\leq\varepsilon\lambda_0,
 \qquad 0\leq\varepsilon\leq
 \varepsilon_*(d,\sigma,\Lambda_0/\lambda_0).
\]

The conclusion is the target-shaped Euclidean Holder estimate, uniform over all such fixed reference functions, in the explicit local `C1(t,x)/C2(v)` classical domain with compact-continuous derivatives and bounded measurable exterior velocity values. The right-hand norms are essential norms; constants depend only on `d,s,lambda0,Lambda0`. The reference can have arbitrary radial and angular variation. The theorem is not an arbitrary-contrast result for unrestricted base-dependent kernels. It asserts neither a merely measurable time-dependent reference theorem nor existence of a limiting rough infinite-activity perturbation process.

**VERDICT: NO_GAP_FOUND** in that exact fixed-reference scope.

**ISSUES:** No material gap found in the frozen candidate. The time-dependent reference issue identified in AR5 remains outside this audit's affirmative verdict. The particular choice at a zero second difference in AR4.3 is understood to be a fixed Borel even convention, such as `sgn(0)=0`, as required by the stated Borel-even selector construction.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** After a block of duration tau, the rescaled additive coefficient is `b_tau(w)=b(tau^(1/sigma)w)`, rather than one fixed homogeneous coefficient. The uniform lower/upper bounds suffice to prove a weighted density-gradient estimate and joint Borel measurability in tau. Therefore the duration-dependent maximal coupling still forms a measurable block kernel with the same contraction scaling. The second critical interface is continuity of the centered extremal operators for fixed `k0(w)`, which upgrades the essential-source inequalities before applying own-exit Dynkin identities.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The changed Fourier/density estimates are proved directly, with no application of an uninspected heat-kernel theorem. The additive reference exists by the symmetric Levy construction because its truncated second moment and large-jump rate are finite. The finite-proposal, standard Borel disintegration, own-exit stopping, and shrinking-block arguments use the audited SH/SCC statements only after all their changed inputs are checked below. No claim about a process avoiding exceptional source sets is assumed.

## 1. Scaling and the additive reference

The normalization `t'=lambda0 t`, `x'=lambda0 x` divides the coefficient and source by lambda0 and alters only structural comparison margins. Write `R=Lambda0/lambda0`; the normalized reference lies in `[1,R]`. The baseline `b=k0-epsilon` lies in `[1/2,R]` after restricting epsilon to at most one half. It is even and

\[
 \int (1\wedge |w|^2)b(w)|w|^{-d-\sigma}\,dw<\infty.
\]

Thus it defines an additive symmetric Levy process with no finite-annulus compensation drift. No regularity of b is necessary for this construction.

Under the velocity/time scaling `L_(tau u)/tau^(1/sigma)`, the transformed jump intensity is

\[
 \tau b(\tau^{1/\sigma}w)
       |\tau^{1/\sigma}w|^{-d-\sigma}
       \tau^{d/\sigma}\,dw
 =b(\tau^{1/\sigma}w)|w|^{-d-\sigma}\,dw.
\]

Scaling the integral of the velocity gives the stated spatial exponent `1+1/sigma`. Hence AR2.2 is exact, and `1/2<=b_tau<=R` uniformly for every positive duration. There is no assumption that these coefficients converge as tau decreases or that they give the same density.

## 2. Uniform density derivatives for a measurable coefficient family

For an arbitrary even `a in [1/2,R]`, the endpoint characteristic exponent is the integral in AR2.4. Positivity of the integrand gives the lower stable bound. The continuous homogeneous function `int_0^1 |eta +/- r xi|^sigma dr` is strictly positive on the Euclidean unit sphere, so the lower bound is uniform in the entire coefficient class.

Removing velocity marks larger than one subtracts an exponent bounded by `C R`. The retained endpoint marks have the form `(plus/minus r w,w)` with `|w|<=1`. The first frequency derivative of the retained exponent is bounded by `C R |zeta|`, using `|sin(zeta dot y)|<=|zeta||y|` and its finite second moment. Derivatives of order at least two are uniformly bounded by the corresponding finite bounded-mark moments. Every derivative of the retained characteristic function is therefore bounded by a polynomial times `C exp(-c|zeta|^sigma)`. It is uniformly Schwartz, as is its inverse Fourier transform.

The removed component is compound Poisson. Its expected cost moment is controlled by

\[
 C R\int_{|w|>1}
  (|w|^\gamma+|w|^{\gamma/(1+\sigma)})
  |w|^{-d-\sigma}\,dw<\infty,
\]

because `gamma<sigma`. The cost of a sum is at most the sum of its costs. Convolution with this law and translation subadditivity of the cost prove the weighted gradient estimate AR2.3, with constants independent of any radial or angular complexity in a.

For the family `a=b_tau`, the exponent is jointly Borel in tau and frequency by measurable parameter integration. Its exponential has an integrable frequency majorant independent of tau. Fourier inversion consequently gives a jointly Borel density `p_tau(z)`. Translations and kinetic scaling preserve this measurability. The explicit common-minimum/residual-product coupling is therefore a Borel kernel in the actual duration and endpoint shifts. This verifies the parameter interface needed for adaptively chosen block lengths; a separate density estimate for each tau alone would not have stated that interface.

The weighted derivative estimate bounds the cost of a density and its small translate by `C|h|`: the residual-product coupling costs no more than the cost-weighted integral of the absolute density difference, and the fundamental theorem of calculus gives the derivative bound. For two starting points at kinetic distance r and `tau=A r^sigma`, the normalized deterministic-center displacement is at most `C A^(-1/sigma)`. Both endpoints use the same duration-dependent density `p_tau`. Scaling the cost back yields `C(R) A^((gamma-1)/sigma)r^gamma`, exactly AR2.5. No spatial or velocity derivative of k0 occurs.

## 3. Actual processes and contraction

For each fixed delta the extra proposal intensity `2 epsilon 1_(|w|>=delta)nu(dw)` is finite. The acceptance probability belongs to `[0,1]` because `k_i-b` belongs to `[0,2epsilon]`. The epsilon-zero case is correctly separated. The explicit Borel interlacing with the additive reference path gives the actual finite-cutoff process, and the even accepted intensity cancels its finite-annulus drift.

Sharing the reference noise, the residual velocity is just the accepted finite jump sum. The large/small-jump argument depends on the residual intensity bound `2epsilon nu`, not on homogeneity of the reference. It therefore gives the same fractional supremum moments as SH2.1, independent of R and delta. Its position difference is the time integral of that residual. Using powers gamma and `gamma/(1+sigma)` proves AR3.2.

The metric triangle inequality combines the two actual/reference errors with AR2.5. First choose A large enough to make the reference term at most one quarter, using `gamma<1`; then choose a positive epsilon threshold to make the perturbation term at most one quarter. A depends only on `d,sigma,R`, and epsilon can be chosen uniformly below a threshold depending on the same parameters. This proves the claimed constant dependencies, including uniformity as epsilon tends to zero.

The actual/reference joint path laws are Borel kernels in the initial state, absolute time and duration. The general additive baseline has the same standard Borel cadlag path space as the stable baseline. Therefore the SCC4 conditional-path construction applies: coupling reference endpoints and sampling their conditional actual paths retains each complete actual marginal. Within-block coadaptedness is neither asserted nor obtained. The full process intensity is bounded by `(R+1/2)nu`, which suffices for the same stable-type maximal and smooth Lyapunov estimates used in SH3. Those estimates do not require a homogeneous Levy law.

## 4. Essential norms and the centered extremal comparison

The exterior clipping and compact velocity cutoff work as in the prior audit. Interior continuity bounds every interior solution value by the essential norm M. Fubini preserves the collision equation almost everywhere after clipping. The receiving velocities modified by the cutoff remain separated from comparison bases, so the tail error is at most `C(R+1)M`.

At each increment, maximizing the second-difference integral over `[k0(w)-epsilon,k0(w)+epsilon]` gives

\[
 \mathcal M_0^\pm G
 =L_0G\mathbin{\pm}\frac{\varepsilon}{2}
                         \int|\delta_w^2G|\nu(dw).
\]

This equality uses no regularity of k0. The coefficient k0 is fixed as the base varies. For base points in a compact comparison region, the integrands vary continuously and are bounded by `C_G|w|^2` near zero and a fixed bounded tail elsewhere. Dominated convergence makes both centered extremal operators continuous in the base variables. Since TG is continuous too, the almost-everywhere inequalities with the essential source bound hold everywhere.

The explicit selectors `k0 +/- epsilon sgn(delta_w^2G)` are Borel and even, after fixing a convention at zero. They remain inside the prescribed interval, and their residual above b lies between zero and `2epsilon`. Replacing them by b below delta changes the operator by at most

\[
 C\varepsilon\sup|D_v^2G|
       \int_{|w|<\delta}|w|^{2-d-\sigma}\,dw
 \leq C_G\varepsilon\delta^{2-\sigma}.
\]

This verifies the exact finite-cutoff process class and the uniformly small operator error used for the one-sided pointwise backward comparisons. The fixed-reference continuity here is decisive: the proof does not need any assertion that a finite-cutoff path avoids arbitrary Lebesgue-null exceptional source sets.

## 5. Transfer of the remaining SH interfaces

All uses of SH3–SH6 are accounted for by the proved inputs above. For clarity, the transfer does not replace any missing hypothesis by an analogy:

1. The contraction for two possibly different extremal kernels supplies summability of the expected powers of endpoint distances. With `tau_n=A r_n^sigma` and `gamma<sigma`, it bounds total expected planned time and distance/time termination probabilities.
2. The full marginal path law, stable upper bound, and smooth potential generator bound supply each marginal's own-exit Dynkin identity. Adding those identities and splitting ambient failure from survival gives the nonnegative-potential telescope and the ambient failure bound. No joint within-block stopping theorem is invoked.
3. The full-process fractional maximal bound makes block velocity suprema summable on an infinite successful chain; bounded ambient velocities control positions. The two limiting endpoints agree at a common time within the closed interior allowance.
4. AR4.5 gives the two opposite one-sided comparisons. Stopping each marginal at its own exit, charging failed branches by `2M`, and telescoping synchronized endpoints is exactly the previously checked SH5 argument. Compact uniform continuity removes the remaining difference on an infinite successful chain.
5. For fixed G and fixed geometry, the delta error tends to zero. Derivative norms appear only in that vanishing error, not in contraction or localization constants. There is no limit of rough stochastic processes or of solutions.
6. The one-process time comparison uses only the same pointwise inequalities, own-exit bound, and fractional maximal estimates. Its position moment is bounded by `C h^(gamma/(1+sigma))+C h^(gamma/sigma)`, so the same Euclidean exponent `alpha=gamma/(1+sigma)` follows. Fixed-margin coverings and normalization have only the permitted structural dependence.

The fixed-reference theorem thus follows from the changed inputs and the fully audited SH/SCC chain. AR5 correctly identifies that a merely measurable time-dependent k0 would remove the continuity argument in the fourth section of this review; no such extension is established by the frozen candidate or certified here.
