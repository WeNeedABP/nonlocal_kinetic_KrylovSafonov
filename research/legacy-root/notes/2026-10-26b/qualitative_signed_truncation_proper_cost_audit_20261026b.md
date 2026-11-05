# Independent audit of qualitative signed truncation and the proper-cost obstruction

Date: 2026-10-27. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed source: `qualitative_signed_truncation_proper_cost_20261026b.md`, frozen Git blob `1a622736c88f555a70c43ee4dca62766feb2fc0c` (QST).
Verdict: **NO_GAP_FOUND in the stated continuous, locally smooth, sub-sigma-growth proper-cost class.**

Provenance: I previously authored AST's quantitative homogeneous truncation argument and SBP's additive potential, and independently audited HAP, SCF and NHC. Before reading QST I had identified the possibility of replacing global velocity Holder continuity by compact receiving-value continuity plus a uniform tail split. I checked the author's completed proof rather than treating that observation as a proof of the written theorem.

## 1. Exact truncation identity and small marks

With coordinatewise truncation and original coordinate compensation, the action difference is exactly QST3. For sufficiently small eta, the omitted compensation is the prestate velocity derivative times the discarded difference e. Both full and truncated actions are well defined under the stated local regularity and sub-sigma growth.

On the small-small region, choose the fixed mark radius sufficiently small compared with the compact source set's separation from the origin. Both receiving points and their connecting velocity segments then remain in a single compact set off the origin. The bounded velocity Hessian gives the product of discarded-coordinate magnitudes and full-coordinate magnitudes stated in the source. Marginal second moments plus Cauchy yield a uniform `C_A eta^(1-sigma/2)` bound without joint central symmetry. This rate is positive for every sigma below two.

## 2. Middle marks use values, not receiving derivatives

On the fixed middle region, its joint mass is bounded by the sum of the two marginal tails above the lower mark radius. All receiving arguments stay in a fixed compact subset of the full phase plane, possibly containing the origin. Global continuity of G supplies a uniform modulus for its values there, which is the exact hypothesis needed. No smoothness at a receiving origin, homogeneity, or global velocity Holder estimate is used. The prestate gradient is bounded on the source compact, so its additional discarded-mark term tends to zero uniformly.

## 3. Uniform tails and the order of limits

The growth condition bounds the two receiving values by a constant times `1+|u|^beta+|w|^beta`, uniformly over the bounded source set and eta<=1. Each term restricted to a large mark in the other coordinate is controlled by the explicit cross-coordinate inequality in QST1. The marginal tail and beta-moment tail integrals are finite and decay as `L^(beta-sigma)` because beta<sigma. This estimate holds for every allowed joint plan, including singular ones.

The source compensation is bounded by `C_A eta` and multiplied by a joint tail mass of order `L^(-sigma)`. Hence first choosing L large and then eta small gives uniform convergence on the source compact. The proof does not assert an unavailable quantitative modulus for G on the middle receiving region. It is valid for signed G and for any positive beta below sigma, including beta>=1 when that range exists.

## 4. Established barrier and unequal-tail hazard

The transferred HAP barrier has the exact c_sigma normalization stated in QST2. Its comparison constants are independent of the radius and horizon, while its allowable cutoff threshold can depend on the fixed annulus. SCF's audited cap/finite-flight proof yields QST4 for arbitrary finite Borel controls; no rough limiting pair is used.

The unequal-tail inclusion in QST5 is correct and unchanged for eta<R. Before outer exit, a relative jump larger than 2R necessarily leaves the velocity interval of radius R. The killed-survival intensity is therefore bounded below uniformly while alive. The exponential survival estimate follows from the finite proposal compensator, with additional geometric exits only decreasing survival. The explicit left-limit statement correctly controls `P(tau_g>=T)`, including a possible deterministic continuous boundary exit at T.

## 5. Finite near-minimizers for a nonhomogeneous cost

The proof of weak compactness and objective continuity on the fixed padded-marginal coupling space does not use homogeneity. The integrand is continuous and has fixed-marginal uniformly integrable beta-power tails; every fixed candidate objective is continuous on the off-origin source compact. QST2 first turns the pointwise full infimum hypothesis into finite objectives at most d. Density plus the spare d then makes the first candidate at most 2d a Borel selector. Neither full-plan measurability nor attainment of the full infimum is assumed.

The resulting finite process falls within the uniform barrier theorem. The cutoff can be chosen after the inner radius, the desired objective error and the fixed outer radius, simultaneously satisfying all required bounds.

## 6. Properness supplies the outer payment

The function `a(R)=inf_(rho>=R)G` is eventually positive and tends to infinity by the explicit properness hypothesis. This is sufficient to choose the outer radius from the initial cost, without homogeneity or a prescribed origin value. Continuity makes the pre-stop supremum on the compact ball finite. A cap above that supremum and a(R) leaves pre-stop action unchanged except for decreasing receiving values and retains an outer-overshoot payment of at least a(R).

The bounded cap and local smoothness justify finite-flight Dynkin, giving QST9. Choose R first, T by the uniform hazard second, and d sufficiently small third; all can be fixed before the inner radius decreases. The selected finite controls then have outer failure probability at most one quarter and time failure probability at most one quarter. The complementary inner-hit probability is at least one half, contradicting the barrier's vanishing inner-radius upper bound. The order of cutoff choices is consistent throughout.

## 7. Scope

The proof excludes the stated nonnegative proper costs with sub-sigma growth and `C1_Y C2_W` regularity off the origin, even when their optimized action is only nonpositive. It genuinely removes the homogeneity and specified-origin-value restrictions of NHC. The contrast threshold remains existential at each fixed stable order, and no numerical threshold is proved.

This is an obstruction to the displayed globally proper coadapted cost strategy for a sufficiently unequal constant scalar marginal pair. It is not a counterexample to kinetic Holder regularity. Bounded, nonproper, time-dependent, enlarged-state, or otherwise outside-class methods remain outside its conclusion, as the source explicitly states.

