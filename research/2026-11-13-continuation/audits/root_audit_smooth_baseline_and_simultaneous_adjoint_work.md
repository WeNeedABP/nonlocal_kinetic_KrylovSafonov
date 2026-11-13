# Independent audit of the smooth-baseline adjoint construction

Date: 2026-11-13 UTC. Auditor: `/root`; author: `/root/smooth_baseline`.

CANDIDATE_VERSION: MBA version 1, [source](../notes/smooth_finite_activity_baseline_and_simultaneous_adjoint_work.md), Git blob `8a54c4ffc99ad05eb74a10a4a251311700104f64`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: A distinct executing root agent read the complete frozen candidate and reconstructed its principal estimates. This is an ordinary written mathematical review, not formal verification and not an external expert certification. The author was told to keep this exact version frozen.

SCOPE_CHECKED_AND_NOT_CHECKED: MBA1–29 conditional on the explicitly listed inherited CPB classical inputs, range envelope and stable maximal-moment estimates. The new small-core replacement, smoothing, classical Duhamel construction, actual-law spatial initialization and subsequent U-paying control were checked. This audit does not independently re-prove the entire ancient-field reduction from the exact target, establish a uniform density lower bound, prove GAC8/LFB22, or solve the target.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope.**

## 1. Sources actually inspected

The complete candidate was read. The following exact inherited sources and their relevant arguments were also inspected:

- CPB, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`, `9c264371414cff9e6206dfe9c9abb6c36147c00d`: pointwise original-row comparison, true-exit estimates, folded clock, raw/clipped work and fixed-alpha classical limit.
- RRP v2, `research/2026-11-10-transport/notes/pointwise_folded_comparison_uniform_row_perturbations.md`, `af4902ae2fb3a7182a5275638cf8fa503bb8298c`, with its identified audit `2bc2ff726f8528f99720c5a74737627548100c76`: the one cumulative perturbation margin.
- PFA v2, `research/2026-11-10-transport/notes/pointwise_filtered_reset_acceleration_and_receiver_collapse.md`, `36da1038718b26d65ff5dad1977973196bf6fbf5`, Sections 3–5; matching audit `86d374c3cfbb9d0d9a2f898f46af47c1a2add81b`: even-driver maximal moments, paired clipping remainders, actual product receiver and sublinear unweighted fidelity.
- PAV v2, `research/2026-11-10-transport/notes/parked_adjoint_test_simultaneous_folded_work.md`, `52b011282d61255913dd81785f63349c1400fd46`, and complete matching audit `1b03f7754b215e56be5cf3dafa57e8f72fc24354`: conditional adjoint fold and the two missing premises.

Source hashes identify the retrieved upstream bytes; they are not themselves evidence of mathematical validity.

## 2. The small-core modification preserves the correct loss

At a fixed classical index, write `D=delta_w^2 H_W` and `R=s delta_w^2 W-D>=0`. Direct expansion gives

    (qhat+b-k*)D-k*R
      =(qhat+b-k*)s delta_w^2 W-(qhat+b)R.

This is the crucial small-mark identity. The coefficient of the fold remainder is negative because the actual new row stays above `3lambda/8`. The only unfavorable term is controlled by the raw classical second difference. For the full fixed-j velocity Hessian,

    integral_(|w|<rho) |delta_w^2 W| |w|^(-d-sigma) dw
      <=C ||D_v^2 W||_infinity rho^(2-sigma).

Since `sigma<2`, rho can be selected after W to make this error arbitrarily small. Adding a structural multiple of that same raw small-core integral pays the omitted core part of `A_W`. There is no assertion that the folded cusp has a quadratic second difference.

On the complement, the phase/time Lipschitz bound for the original folded selector is uniform in marks once `|w|>=rho`: the denominator `epsilon_W(t)r(w)` has a strictly positive floor on the fixed strip. A positive phase/time mollifier preserves increment evenness and the coefficient interval and can approximate within `lambda/8`. The later perturbation spends at most another `lambda/8`; the total remains in the single RRP margin. The construction never resets the margin after changing its center.

The resulting error is pointwise, before integrating on any law. Hence CPB's native argument applies directly to each actual modified law. It is not a change-of-occupation estimate. The inherited upper row bound and sharp range envelope still pay actual overshoots and exit probabilities. PFA's clipping argument supplies `A_f` and the full clipped bracket on this same law.

## 3. Finite-activity Duhamel construction

The modified baseline is a constant stable row `q0=lambda/2` plus a nonnegative kernel supported on `|w|>=rho`. Its total proposal rate is finite. Phase and time derivatives of its coefficient are bounded to every fixed order because they come from convolution; the full mark tail has finite mass. Therefore the operator `B_t` is bounded on each `C_b^k`, with constants permitted to depend on the fixed construction.

For the constant kinetic semigroup,

    S_t F(x,v)=E F(x+t v+J_t,v+L_t),

differentiating the affine initial-state dependence gives the asserted bounded `C_b^k` operator norm. The successive Duhamel integrals run over an ordered simplex of volume `(Theta-t)^n/n!`; exponential growth of the product of fixed operator norms is consequently summable. The sum and all fixed phase derivatives converge uniformly. Stochastic continuity and bounded tails give the needed local time continuity. No global strong continuity on `C_b^k` is used.

### Most fragile step reconstructed: the local generator

For the integrated stable noise, `J_h` has scale `h^(1+1/sigma)`. The interval

    sigma/(1+sigma)<p<min(1,sigma)

is nonempty for every `0<sigma<2`. Boundedness and a common spatial Lipschitz bound imply

    |F_h(x+h v+J_h,v+L_h)-F_h(x+h v,v+L_h)|
      <=C |J_h|^p.

Its expectation is `O(h^(p(1+1/sigma)))=o(h)`. Correlation between `J_h` and `L_h` does not affect this pointwise bound. Thus no first velocity moment is required.

The deterministic shift contributes `v dot grad_x F` locally in v. The pure stable term is treated by its bounded centered-increment generator formula. Uniform `C_b^3` bounds give a uniform generator bound and local equicontinuity; the tail outside a large velocity mark ball is uniformly small, and the local convergence of second derivatives handles bounded marks. This yields MBA18 for the time-varying family `F_h=U(t+h)`.

Substituting this result in the short-time mild identity gives a locally continuous right time derivative equal to `-v dot grad_x U-L_qhat U`. The continuous-right-derivative criterion on compact time intervals then gives the ordinary classical time derivative. Neither the unbounded drift generator nor a stable variable without a first moment is interchanged illegally with a global supremum norm.

The explicit finite-proposal construction identifies the Duhamel solution with the Markov terminal value. Localize the jump formula, cancel the entire drift, and remove localization using the bounded solution and nonexplosive paths. This proves `0<=U<=1` everywhere, including every receiving velocity and true-exit state. Global integrability of the separate drift `v dot grad_x U` is unnecessary.

## 4. Initialization is on the correct baseline law

The fixed Student product subkernel can be reserved under every row in the stated coefficient interval. The elementary inequality `|y-v|<=C<v><y>` and its reflected version justify MBA22 with a sufficiently small structural constant.

For the bit I and clipped field f, the sum of the two receiver errors is exactly

    2|f_v-I|+(1-2I)delta_w^2 f.

This bounds the product receiver error by the actual phase error and `A_f` on the same baseline occupation. Before exit these are paid by MBA3; after exit the bounded field costs only the genuine exit probability. Removing the incoming factor `g0(v)` with a cutoff L gives

    C[L^(d+sigma)D+L^(-beta)].

The optimizer gives the stated exponent `kappa=beta/(d+sigma+beta)`. The note correctly retains a nonnegative explicit error bound inside this power and does not substitute a different Doob law's linear spatial error.

The integral over `[T1,T2]` supplies at least one deterministic terminal time with the stated error. The fixed-j spatial decoder is globally Lipschitz, so its positive spatial mollification approximates uniformly, stays in `[0,1]`, and has all bounded spatial derivatives. Conditional Jensen at the unchanged initial tagged distribution gives the initial U error. The common transition law, independent of the initial tag given its state, is exactly what this step needs.

The phrase “product law, common to I=0,1” in Section 1 is read in its explicitly inherited CPB sense: the tagged spatial input has the common velocity/product structure and uses one generator. It does not mean identical color-conditioned phase laws, which would be incompatible with the nontrivial near-bit input. Clarifying this phrase in a future version would improve readability; the proof explicitly refers to CPB's actual prescribed tagged law and does not use the stronger, contradictory reading.

## 5. The later U-control and full native estimates

The second cutoff is chosen after the individual U Hessian is known. Its even control has size at most `lambda/8` and vanishes below delta, so an explicit truncated-stable-plus-finite-proposal construction supplies a single actual tag-independent law.

Using the supporting slope p of `min(U,1-U)`, write `R_U=p delta_w^2 U-D_U>=0`. The baseline equation cancels p times the U generator, leaving the negative baseline remainder and the controlled term `bD_U/2`. The bounded smooth sign gives

    bD_U<=-eta|D_U|+eta epsilon_U r(w).

Away from the cusp, `|delta_w^2 U|<=|D_U|+R_U`. At the cusp take p=0; then `R_U` is the sum of the absolute receiving displacements, which also dominates the raw centered difference. The full raw small-core deficit is at most `C||D_v^2 U||delta^(2-sigma)`. Hence the source's second cutoff order and coercivity are correct.

The terminal folded height is nonnegative even at a true exit, because U is globally in `[0,1]`. Stopped expectation therefore pays the full `A_U` integral on the new law. The identity `(T+L_qnew)U=L_bU` pays its drift variation, while the exact baseline equation separately bounds `|TU|` and `|L_qnew U|` by `A_U`. The binary affinity identity pays label fidelity; the bounded square identity pays the complete martingale bracket, including the exit jump. The stated factor 3 is a harmless upper bound.

## 6. Conclusion and exact limit of this review

MBA supplies the two missing premises of the prior PAV probe for a deliberately modified baseline: a legitimate classical backward value and actual original-baseline spatial initialization. Its constants in the native estimates are structural; its construction scales and derivative bounds need not be uniform. All limiting orders and true receivers stay explicit.

This does not prove smoothing of the unchanged rough folded kernel, uniform overlap for the modified kernel class, spatial occupation uniform integrability, a literal Borel normal trace, or the actual heterogeneous-current bound. A positive density at every fixed cutoff would still be insufficient if its lower bound deteriorated with those cutoffs. The unrestricted target remains unresolved.
