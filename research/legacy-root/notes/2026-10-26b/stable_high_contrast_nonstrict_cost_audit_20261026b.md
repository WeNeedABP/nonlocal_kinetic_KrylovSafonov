# Independent audit of the fixed-order nonstrict coupling-cost obstruction

Date: 2026-10-27. Reviewer: `/root/clock_hessian/general_prior_passive`.
Reviewed source: `stable_high_contrast_nonstrict_cost_obstruction_20261026b.md`, Git blob `9a50b9d1c152b983cfec5f07ab24e2c48188fe0d` (NHC).
Verdict: **NO_GAP_FOUND in the stated scalar homogeneous-cost scope.** This is a fixed-stable-order obstruction to the displayed coadapted cost strategy, not a counterexample to the repository's Holder target.

Provenance: before reading NHC I independently verified the proposed unequal-tail killing hazard and its use with an almost-supermartingale cost. I then read the entire written source and checked its additional arbitrary-infimum and concave-power extensions. I authored SBP and independently audited the other two main inputs; those roles are recorded rather than described as blind independence.

## 1. Load-bearing input chain

SBP's weighted backward-kernel construction provides a positive potential and comparable negative source for every fixed stable order, with `0<p<min(1,sigma)`. HAP's three-region estimate and transport corrector provide an off-axis barrier uniform over arbitrary joint laws and their coordinate cutoffs. The normalization `U_c(Y,W)=U_unit(c_sigma Y,W)` multiplies the full generator by `c_sigma` and preserves all comparison and annular cutoff properties.

SCF's finite-rate construction and receiving cap handle the integrable spatial cusp and the exceptional axis without assuming a limiting rough process. The resulting bound `C(ell/rho0)^p` is uniform in control, outer radius, horizon and every sufficiently small cutoff; only the allowed cutoff threshold depends on the annulus. Thus NHC2 is exactly supported by the source chain, without an additional hidden stochastic regularity premise.

The corresponding independent audits are `stable_backward_kernel_potential_audit_20261026b.md` (`8dcfac13622efbf0628a7169e0fccf2f17696e66`), `all_joint_high_contrast_axis_perturbation_audit_20261026b.md` (`156e593c59bbfebef3a330eaf50576036a211349`), and `stable_corrected_barrier_finite_cutoff_audit_20261026b.md` (`a014ebb56245587c0d5d735d3736eeb6090e824b`).

## 2. Unequal-tail hazard and exact stopping events

For every joint measure with the stated truncated marginals and `eta<R`, the set `{|w|>3R, |u|<=R}` is contained in `{|u-w|>2R}`. Subtracting the full first-coordinate tail from the second-coordinate tail therefore gives exactly NHC3. The constant is positive when `epsilon<3^(-sigma)`, and the source fixes an explicit stricter inequality.

Before the outer geometric stop, `|W|<R`. A difference mark larger than `2R` consequently forces the receiving velocity outside the radius-R ball, hence forces outer exit independently of Y. This assertion is unchanged by joint atoms, adaptive choice of the mark kernel, or a difference law lacking central symmetry.

The finite proposal process permits the killed-indicator compensator calculation directly. Its jump killing intensity is at least `kappa R^(-sigma)` while alive; any continuous geometric boundary hit gives an additional nonpositive jump of the killed indicator. Multiplying by the deterministic exponential proves the stated survival bound. Taking the left limit in time bounds `P(tau_g>=T)` as well, so an atom at a deterministic continuous exit time is correctly included among time failures. No independence of successive exit attempts is used.

## 3. Nonstrict infima and actual finite near-minimizers

For a fixed positive annulus and exponent below both one and sigma, AST gives a uniform coordinate-truncation error over all admissible full joint plans. Since the infimum is nonpositive, a full plan with action at most `delta/4` exists at each source even if the infimum is unattained or the minimizing choice is not measurable. A single sufficiently small cutoff makes each such truncated objective at most `delta/2` uniformly over the source annulus.

The padded finite marginal pair is fixed. Its coupling space is weakly compact and metrizable, with a countable dense family. Continuity of the objective follows from its continuous integrand and uniform integrability supplied by those fixed marginal beta-moment tails; `beta<sigma` is the necessary tail condition here. Every candidate's objective is continuous in the off-origin source. Selecting the first candidate with objective strictly below delta is Borel and possible because of the spare delta/2. This constructs the finite process needed by the barrier estimate, rather than merely postulating a measurable full optimizer.

## 4. Capped cost and order of choices

The positive-cost cap lies strictly above the supremum on the whole pre-stop radius-R ball. It leaves source values and derivatives unchanged, decreases receiving values, and preserves an outer-landing payment of at least `a_G R^beta`, including arbitrarily large overshoots. Its finite jump martingale is integrable; its pre-stop transport is smooth and bounded on the annulus. The expected capped cost is therefore at most `G(z0)+delta T`.

The order of parameters in NHC5 is valid: first fix R using the initial cost, next fix T using the control-independent hazard, then fix delta using the outer-cost payment. Only after these are fixed is the inner radius decreased and the cutoff chosen small enough for both the barrier and the near-minimizer construction. The outer-stop event strictly before T has probability at most one quarter; the event with no geometric stop strictly before T has probability at most one quarter. Every other trajectory reaches the inner radius before the outer radius and before T. This gives the uniform lower bound one half, contradicting the small-inner-radius barrier estimate.

## 5. Extension to every positive exponent below sigma

For the remaining exponents, choose a concave power with `beta'=theta beta<min(1,sigma)`. Positivity of G off the origin makes its power `C1_Y C2_W` there; it retains the required homogeneity and two-sided comparison. The supporting-line inequality for the concave power controls each receiving value, while source transport and coordinate compensation obey the ordinary chain rule. This yields NHC7 for every joint law.

Both actions are well defined: local source Taylor expansion handles small marks, the receiving function is continuous even at the origin, and the positive growth exponents are below sigma for the large marginal tails. Taking arbitrarily accurate approximate infima at each fixed source transfers the nonpositive infimum to the smaller power. The preceding contradiction therefore applies throughout `0<beta<sigma`, without requiring attainment or a common selector for the two powers.

## 6. What the theorem does and does not establish

Choosing p as a fixed function of sigma makes the sufficiently high contrast threshold depend only on sigma. No numerical value for that threshold follows from the proof, and no specific contrast-two conclusion is justified. The result excludes a globally nonpositive smooth homogeneous positive-power coupling cost for the stated scalar constant marginal pair, including arbitrary joint mark dependence and pointwise optimizer choices.

It neither constructs an irregular solution nor disproves the universal Holder estimate. Local or time-dependent costs, enlarged-state or memory constructions, noncoadapted couplings, and analytic arguments remain outside the theorem. These limitations are correctly retained in the reviewed source.

