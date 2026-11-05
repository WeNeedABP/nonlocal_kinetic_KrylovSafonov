# Independent audit of the corrected stable barrier's finite-cutoff interface

Date: 2026-10-27. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed source: `stable_corrected_barrier_finite_cutoff_interface_20261026b.md`, frozen Git blob `783f55d03b459b02dde3dcaebe1b2bd82d4bd86c` (SCF). The mathematical audit was first completed against `81af088e90db0c5001ec7af4d54d1b8dffc805b4`; the revision changes only the provenance sentence to distinguish the earlier tentative correction idea from its current development. No mathematical statement or proof changed.
Supporting source re-read fully: AST, `arbitrary_signed_coupling_sci_truncation_20261026b.md`, `b231c14ca0d80ace0d43e32e45cc720266733a35`.
Verdict: **NO_GAP_FOUND, conditional on the exact barrier hypotheses SCF1--SCF3.** This audit does not establish the missing arbitrary-coupling barrier inequality.

Provenance: before receiving the complete SCF note, I independently reconstructed the capping, finite-flight chain rule, crossing exclusion, and fixed-cutoff integrability argument and sent those checks to its author. I then read the complete source, including the new compact-coupling selection argument and strict-cost contradiction. The source openly records the shared development.

## 1. Exact finite law and compensation

The sum of the two truncated marginal masses bounds every admissible joint mass, including measures with coordinate-zero marks. Padding at the null-null point gives a common finite Poisson proposal rate. The recursive deterministic-flight/Borel-mark construction is a literal nonexplosive process; neither a limiting rough kinetic SDE nor a joint density is needed.

The raw-jump generator is correct. For each coordinate, the compensated linear term is integrated only over the bounded annulus between the cutoff and the compensation radius, whose even marginal integral is zero. This does not require finite first moments of the unbounded large jumps and does not presume symmetry of the difference-mark law.

## 2. Capping preserves the usable inequality and the inner payment

For `B>C_U ell^(-p)`, every pre-stop source has `U<B`. Thus `U_B` has exactly the original transport derivative and source value there; capping only decreases receiving values in the finite jump generator. On an inner landing, `U>=c_U ell^(-p)` while `B` is larger than that lower bound. Therefore the cap retains the complete inner-radius payment, even if the landing is the origin, where the unbounded barrier was assigned infinity.

The two comparison bounds also show that the capped function is continuous at the origin: it is constant in a whole sufficiently small neighborhood. No differentiability of the cap away from pre-stop states is required.

## 3. The spatial-axis cusp does not create an unpaid term

On each flight with fixed nonzero velocity, the change of variable `y=Y+tW` bounds the singular transport variation by an integral of `|y|^(-p/m)` over a bounded interval. Its exponent is strictly below one. This bound is uniform per flight on the stopped annulus; it does not require a lower bound for the flight velocity. The regular transport part is bounded on the annulus. Zero-velocity flights are constant and cause no exception.

At every fixed cutoff the proposal count has finite expectation. Consequently the sum of these transport variations is integrable, with a bound allowed to depend on the cutoff. The capped jump integrand is bounded and the proposal intensity is finite, giving a true stopped martingale. The pathwise chain rule plus expectation therefore proves SCF4 directly, without a uniform-in-cutoff cusp occupation bound.

Conditional on the preceding proposal state, a nonzero-velocity axis crossing has one prescribed time, whereas the next proposal waiting time is atomless. The countable union of such coincidence events is null. The process spends zero physical time on `Y=0` before stopping: a positive-duration zero-velocity flight there would already be inside the inner stop. Hence the generator inequality needed only off that slice holds at almost every integration time. There is no local-time contribution for this finite-flight absolutely continuous composition.

The resulting inner-hit estimate is uniform in the chosen control and in all sufficiently small cutoffs because it uses only the comparison constants and the generator sign. The intermediate variation estimate need not have that uniformity.

## 4. Pointwise full plans do give a Borel finite selector here

AST's truncation error is uniform over all full joint measures with the prescribed marginal upper bounds. Reflecting its relative-velocity convention leaves the estimate unchanged. At a fixed positive annulus, the error can be made smaller than one quarter of the strict margin simultaneously at every source point. This is a raw finite-difference process; AST's additional shared microscopic floor has zero relative action and is not needed in SCF.

The padded probability marginals in SCF4 are exactly correct: if a finite joint measure has total mass `L`, its coordinate-zero mass is `L-m_i`; adding null-null mass `M-L` makes it `M-m_i`. Fixed probability marginals make their coupling space tight and weakly closed, hence compact and metrizable. A countable dense subset exists.

The finite cost objective is weakly continuous on this compact coupling space. Its continuous integrand has at most beta-power growth, and the fixed marginals have finite beta moments because `beta<sigma`. Uniform integrability follows from those same fixed marginal moments; it is not inferred merely from a bounded beta moment over varying marginals. For each fixed candidate the objective is also continuous in the off-origin source on the annulus. Strict slack between `3c_G/4` and `c_G/2` lets density find a qualifying candidate, and the first-index rule is Borel. Thus the argument genuinely removes a missing full-plan measurability premise for this constant-marginal diagnostic.

## 5. Overshoots, time budget and contradiction

The cap for the positive cost is chosen above its supremum on the whole pre-stop ball. It preserves the negative pre-stop generator bound and still pays at least `a_G R^beta` on every outer overshoot. Its bounded finite jump action and smooth pre-stop transport justify the expected-cost inequality directly.

Because `beta<sigma`, the occupation payment is at least `R^(beta-sigma) E tau`. Choosing `R` first controls the outer probability, and then choosing the fixed `T` controls the probability `tau=T`, including all ties. Every remaining trajectory must have reached the inner radius strictly before both failures, giving the lower bound one half. The separately proved barrier estimate tends to zero as the inner radius decreases, uniformly over the cutoff and policy chosen after that radius. There is no limiting-process or compactness step concealed in this comparison.

## 6. Scope retained

The source is conditional on a positive corrected barrier satisfying SCF1--SCF3, including its inequality for EVERY truncated joint measure. The smooth additive potential alone does not supply that inequality, and its receiving integrability cannot be transferred to arbitrary difference atoms. Once the barrier input is independently established, SCF excludes the displayed homogeneous strictly negative coadapted cost strategy at that fixed marginal pair. It neither constructs a PDE counterexample nor refutes the repository's Holder target, and it makes no claim about nonstrict, nonhomogeneous or time-dependent costs outside the written hypotheses.

