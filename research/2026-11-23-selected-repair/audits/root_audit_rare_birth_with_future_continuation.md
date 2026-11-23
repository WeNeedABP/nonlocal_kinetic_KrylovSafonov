# Independent audit of the rare-birth diagnostic and its future continuation

Date: 23 November 2026. Reviewer: `/root`.
Subjects:

- RBD37, `../notes/challenge_rare_birth_dynamic_obstruction.md`, exact corrected blob **d9ab9f132e4dc365cb444a3e6318f76b32475061**.
- RBF37, `../notes/challenge_rare_birth_future_continuation.md`, exact blob **f9431d04129a061d6cba2b26acdd4551a39ab117**.

**Verdict: NO_GAP_FOUND for their combined finite-state, fixed-observer diagnostic.** The claim of optimization over the complete extended horizon is for the positive-part objective. Unmultiplied raw optimization is asserted and checked only before the sign reversal. There is no native kinetic, full stable-floor, RTO-observer or target counterexample here.

## Corrections required during review

The first RBD version (`f3e8d325ede05e52bc99e203b1721e1e94df36e7`) did not adequately distinguish the height-design row k from a curvature-reserved reference. Its zero source under k does not pay an additional positive curvature reserve. The corrected version adds an interior reference strictly below k_+ at the positive-increment site and strictly above k_- at the negative-increment site. These intervals are nonempty by the stated strict margin for delta_src. The fields, actual a/b row and material derivative are unchanged. The exact first version is preserved under `versions/`.

The corrected RBD alone also left its literal future buffer extending beyond the proved history. RBF now continues the field ODE, actual row and interior reference to a fixed short interval after t_e. Its positive margins and negative signed gauge are checked there. This audit relies on that supplement; it does not silently assume an unconstructed source-free future.

## Root calibration, birth and budgets

The two-state reference probabilities and rates give
`pi_+ k_+ - pi_- k_- = -lambda eta`. The backprojection difference d_C is positive, so the stated J0 is negative. For the self-consistent source-test roots, the diagonal derivative is minus R plus bounded terms and the off-diagonal/decision derivatives are bounded. Equivalently the rescaled roots have an implicit-function limit `(C_+,C_-)` with invertible diagonal derivative. This justifies the uniform root expansion and its finite derivatives on a small fixed contrast neighbourhood.

The backward linear ODE preserves positivity on the pre-root interval and gives the exact original material derivative. At the + state, actual rate a is smaller than k_+, so its source plus delta_src times the positive height increment is nonpositive. At the - state the increment is negative and actual b exceeds k_- by more than delta_src, again giving the required sign. The separate interior reference satisfies the same stronger inequalities.

The injection formula is the explicit variation-of-constants solution of the actual a/b two-state semigroup with an exponentially depleting anchor source. Choosing w_L by R12 gives the target proportions exactly at t_e. For small fixed t_e it remains strictly in (0,1). Its rare mass is exactly `1-exp(-r0 tb/L)`, so L times that mass tends to r0 tb. Receiver own heights are O(L), while birth rates are O(1/L); the deterministic early source and curvature allowance is therefore uniformly bounded. The inactive cap is constant H within each graph block. The finite-model paired-source ledgers then give the asserted unscaled budgets with own-zero starts.

## Raw optimization and current sign

In the large-R limit, the rare source test is the zero-height test at the current contrast minus the evolved rescaled own height. Differentiating those two quantities gives R16. The conditional injection formula has a smooth extension at t=0; after rescaling by v=t/t_e, its coefficients and derivatives are uniform on each of the two fixed subintervals. At v=1 the source tests vanish exactly, so the remainder can be bounded after division by 1-v. At eta=0 the leading plus/minus margins have opposite strict signs, while d_C=0. Choose a sufficiently small positive eta, then small t_e, then large R,L. This gives the claimed strict signs throughout the pre-root interval. Finite-R/L errors are handled after these fixed choices; a numerical grid is not being used to infer the uniform signs.

The rare + raw flip increment is negative and its smallest feasible row is a. The rare - increment is positive and its largest feasible row is b. At the anchors, the two receiver source tests have opposite signs and all rows are source feasible by the early allowance. Thus their chosen b/a rows are raw maximizers as asserted. The common future shift changes every source test by the same additive baseline and positive scalar, so it does not change the raw receiving increments or their signs.

At t_e all rare source tests vanish. The complete physical raw current is therefore zero, leaving the original material contribution. Its leading term is
`(pi_+ k_+ - pi_- k_-) d_C = J0` per unit rare mass. No replacement of k by the optimizer is made. Multiplying by the rare mass gives a negative derivative of order 1/L, with the exact sign in R17.

## Future interval and shifted crossing

RBF's explicit ODE solution preserves positive rescaled own heights on a fixed short future interval, and its height difference retains its sign. The actual and reference source inequalities consequently persist with C=0 after birth. Smooth finite formulas give uniform C1 convergence on both sides of t_e. The limiting block derivative is J0<0, so a short fixed continuation has a negative unshifted gauge. Its shifted gauge is also negative, including the terminal point where the buffer vanishes. The positive-part objective is then zero, and the continued feasible a/b row is a valid optimizer for it.

On the pre-root post-birth interval, the literal buffer is `2 eta_src(S-t)`. The limit of L times the shifted gauge is exactly the expression in R19. Choosing eta_src after S and a fixed earlier positive point t_a retains a positive value at t_a, a negative value at t_e, and a uniformly negative derivative near the crossing. This proves the claimed genuine shifted crossing without prescribing an unsupported future cost.

The integrating-factor comparison across this fixed positive-age interval yields R21 after multiplying by L and using H=RL. It rules out a sublinear Psi(R)/H error with the stated fixed or sufficiently slow clocks for this diagnostic class. Its entrance value is itself O(1/L), not the native fixed positive coarse entrance.

## Numerical and native scope

The reviewer independently executed the six saved exact-formula instances without overwriting the committed output. Their complete JSON reproduced exactly, including zero sampled sign violations and the limiting per-rare-mass current near `-0.003288255315`. This is a reproducibility check of floating-point evaluations, not interval certification of the displayed decimal parameter set or a continuum argument.

The model uses disconnected color components, switched-off birth edges and a block-diagonal fixed observer. RBF repairs the future-horizon issue but supplies none of the missing stable kinetic geometry. NPG37 separately shows that an actual native RTO zero must approach zero observer age as H/R grows; the fixed-age crossing here therefore cannot be transferred to that native family. The diagnostic remains useful for identifying exactly why abstract source budgets and pointwise optimization alone do not supply the desired complete estimate.
