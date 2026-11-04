# Independent audit of the actual common-feedback action calibration

Date: 2026-11-04. Auditor: `/root`.

**Verdict:** no gap found in AFC's stated auxiliary countercalibration. It proves divergence of the exact action for these actual completion approximants. It does not refute the unrestricted Holder target or exclude a better, profile-aware approximation.

Complete source read and reconstructed:

`defect_common_feedback_action_budget_calibration.md`, Git blob
`e85ea67738e8a1b4ae55550677c0cb249216bdde`.

## 1. Original profile, law, and budgets

The same smooth function c has flat values zero and one near the two initial velocity anchors. Its original row `kappa(v)=1+c(v)` is one common deterministic state feedback. Bounded first and second derivatives, together with the bounded range, pay the complete stable jump energy and absolute centered curvature uniformly. Thus `h=-kappa L_nu c` is bounded and the global classical equation is exact.

The symmetric stable SDE with coefficient `kappa^(1/sigma)` has a globally Lipschitz bounded coefficient. Small-noise L2 construction and finite large-jump interlacing apply. Scaling its symmetric Levy measure gives precisely `kappa(v)nu`; the finite truncation drift correction vanishes by symmetry. The original maximal-tail and flat-core estimates use only the stable upper bound.

The common-profile source variation, bracket, raw curvature and wrong-color expectation are bounded by `C T` on the original law. The wrong-color estimate follows by applying the jump formula to the bounded function `|c-I|`, which is linear in c for a fixed bit. These are fixed short-horizon budgets, not a normalized alpha-to-zero failure package.

## 2. Actual completion and its convergence

Retaining every old jump and adding missing intensity on the small and far ranges gives the displayed row exactly. The old law never reads the newly added randomness. Hence conditioning on the entire old history is legitimate for analyzing the added Poisson integrals after their causal construction. The small added martingale is centered, and the added far channel is conditionally independent of it.

On the event of no added far jump, the completed phase difference is the integral of that centered small martingale and its terminal value. Its bracket pays the quadratic Taylor remainder. The conditional independence of the far-count event preserves the vanishing linear term. Thus both path convergence in probability and the stated bounded-C2 weak error hold. The rank-two source/increment factors have a bound depending on the one fixed K, not on r or R.

## 3. The full-phase shared submeasure

The deterministic `(K-2)` part of the added far channel is independent of the old history. Given that history and the added small path, exactly one common far jump at time s and mark w maps to

`(x,v)=(x_0+(t-s)w, v_0+w)`.

The absolute Jacobian is `|w|`. On the old flat-core event and the added-small event, `|x_0|<=3t` and `|v_0|<=3`. Every point in the stated common slanted rectangle has its inverse mark between fixed multiples of R and its inverse time in `[t/4,3t/4]`, for R sufficiently large uniformly in `t in [T/2,T]`.

The exactly-one-jump density includes the correct Poisson survival factor; the independent residual far survival is bounded below conditionally on the old history. Both good-history probabilities have fixed positive lower bounds. This proves the common subdensity `g_t=c K R^(-2-sigma)` for each tag. The area calculation `|D_t|=7tR^2/6` is correct. This is a genuine two-dimensional phase submeasure, not merely overlapping velocity marginals.

## 4. Contamination and conditional rows

On the common rectangle, a completed velocity of size at least 3R requires an old velocity above R, an added small displacement above R, or at least one added far jump. The first and third terms of AFC17 use their actual maximal/second-moment estimates. For the middle term, conditioning on the old history bounds the added far probability by `C K t R^(-sigma)` and retains the old wrong-core indicator; its original mean is `O(t)`. No upper transition-density estimate is needed.

Dividing by the common lower mass gives exactly `C/K+C t+C(r/R)^(2-sigma)`. Choosing K first, T second, and r,R afterward makes the contamination a small fraction of that lower mass. If desired, T can also be chosen small compared with `1/K` to make the completed law's own profile budgets small.

On the absolutely continuous portions of the two tagged measures, removing the set where the summed bad density exceeds `eta g_t` costs at most the bad mass divided by eta. The retained region has at least half the common Lebesgue mass. There, each tag's conditional old scalar row is within eta of its respective flat value, so the conditional rows differ by at least `1-2eta`.

Singular portions do not invalidate this argument: one works on the absolutely continuous part of `dt mu_i`, outside its Lebesgue-null singular carrier, and integrates a nonnegative action. The conditional expectations are needed only on that joint occupation. On the retained part, `rho_0 rho_1/(rho_0+rho_1)>=g_t/2`.

## 5. Divergence and exact limitation

Integrating the common mass over `t in [T/2,T]` gives a factor comparable to `K T^2 R^(-sigma)`. The finite-annulus stable mass is at least `c r^(-sigma)`. Their product proves the actual lower bound

`A_(r,R) >= c K T^2 r^(-sigma) R^(-sigma)`.

For `r=R^(-m)`, `m>1`, this diverges while both approximation errors vanish. CFB's two-sided Jensen-gap comparison consequently makes its minimal old-to-common path KL diverge as well, with K fixed. This is an actual lower bound, not a failed attempt to make an upper bound small.

The calibration rules out an action bound depending only on the listed fixed original budgets for every such completion. It leaves open better approximation choices and direct signed-defect arguments. In particular the original row is already common and scalar, so using it directly costs no replacement entropy. No sharp normalized family, fixed-horizon zero-exponent counterexample, or failure of the established scalar Holder theorem is claimed.
