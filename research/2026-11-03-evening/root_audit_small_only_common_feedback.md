# Independent audit of small-only completion and polynomial communication

Date: 2026-11-04. Auditor: `/root`.

**Verdict:** no gap found in SOC's actual construction, finite-remainder common-feedback criterion, or polynomial compact-anchor communication bound. The action required to close its inequality is not proved small.

Complete source read and reconstructed:

`defect_small_only_common_feedback_criterion.md`, Git blob
`c274ec695a3ad2cf10e5ba8ce1dc1e40117c3f38`.

## 1. Small-only completion and weak fidelity

The added noise is built from an independent Poisson measure with intensity `Lambda-k_old` on `|w|<=r`. The old process never reads the new randomness. Thus the causal joint law has the exact displayed even multiplier, with the original stable interval retained. Its added small martingale is centered conditional on the entire old history, a statement used only for analysis after construction.

The conditional second moment is `O(T r^(2-sigma))`; integrating velocity to position gives the `T^3` position error. For each retained bit, the binary loss of a common `[0,1]` terminal test is linear in that test. Conditional Taylor expansion therefore cancels the first-order term exactly and gives SOC5. The same expansion of the Gaussian density, followed by its Hessian L1 bound, gives the tagged observed-law TV estimate. It does not give a quadratic pathwise absolute test difference.

## 2. The finite-measure extension of CFB

CFB's proof needs a finite measure of changed marks and bounded row ratios, not a bounded Euclidean annulus. On `S_r={|w|>r}`, the bounded remainder operator still has norm at most `2M_r`; the proposal process still has finitely many proposals. Each mark is finite almost surely, so its heavy tail causes neither finite-time explosion nor a need for a first velocity moment. The finite-truncation drift correction vanishes by evenness.

The tagwise conditional rows therefore have literal finite-proposal Markov realizations. CFB's Duhamel identity and TV Gronwall preserve the completed law's one-time tagged marginals. The common arithmetic mixture is realized in the same way. The exact likelihood cost is integrated on the completed population `Q^r`, and its two-sided comparison with `A_r` has constants `1/(2Lambda)` and `1/(2lambda)`. This checks the direction, occupation, and normalization of SOC11--12.

## 3. Reconstruction of the additive common component

The baseline has deterministic even increments and contains the selected constant symmetric stable channel independently of its remainder. Choose its annulus with radii of order `1/s`. Two selected jumps in separated intervals of lengths comparable to s have rate factors of order `s^sigma`, giving event mass of order `s^(2+2sigma)`.

For clarity, write `a_j=(s-t_j)/s`. The proposed intervals give `a_1 in [3/4,7/8]` and `a_2 in [1/8,1/4]`. Ignoring the uniformly small perturbations, the inverse equations at the target center `x=A e_1/2`, `v=A e_1/s` have

`s w_1 = A(1/2-a_2)/(a_1-a_2)e_1`,
`s w_2 = A(a_1-1/2)/(a_1-a_2)e_1`.

Both coefficients lie between fixed positive multiples of A (indeed between `2A/5` and `3A/5` at the extreme allowed times). Choosing A large relative to the initial compact set, and then fixed small endpoint/remainder margins, keeps both inverse marks strictly inside one common selected annulus. This verifies the uniform containment asserted in SOC15 for every permitted starting phase.

The independent remainder has velocity supremum at most a fixed small multiple of `1/s` with probability at least one half, by the full stable maximal bound. Its position displacement is correspondingly small. No tail has been omitted.

The Jacobian in `2d` phase dimensions is `|t_2-t_1|^d`, comparable to `s^d`. The two mark densities contribute `s^(2d+2sigma)`, the two time integrals contribute `s^2`, and division by the Jacobian gives the common phase density `c s^(d+2+2sigma)`. The target rectangle has volume comparable to `s^(-d)`. Its common mass is therefore exactly of order `s^(2+2sigma)`, independent of d in the power. The measure can be chosen with a deterministic density lower bound on that rectangle, common to all initial phases in the fixed compact set.

## 4. First-proposal mixture and endpoint overlap

For large M, the first potential proposal falls in `[1/(2M),1/M]` with fixed positive probability. Before it, the process is exactly the additive baseline. At each such time its common component has mass at least `c M^(-2-2sigma)`. Sending that component through the same accept/reject kernel and the same later common-feedback transition preserves its mass. Integrating over the same first-proposal-time distribution gives a common endpoint component.

For bounded M, one may instead condition on no proposal up to a fixed sufficiently short baseline time and then continue from the common component. This has a fixed positive probability. Combining the cases proves SOC16. It applies to arbitrary initial probabilities in the compact set because the baseline submeasure was common to every initial phase, rather than chosen separately for each pair.

Substituting `M_r<=C r^(-sigma)` gives SOC17. The exponent is only a proved lower estimate; no optimality is asserted. A common `[0,1]` terminal test has balanced binary loss at least half the overlap. SOC5 and Pinsker then give the exact compact-anchor inequality SOC18.

## 5. Unpaid premise and the AFC distinction

The available Gaussian observed-risk transfer pays only

`R_r <= C[omega(log(1/a))+r^(2-sigma)a^(-2)]`.

Its logarithmic first term does not survive the crude action multiplier `r^(-sigma)`. This is a failed guaranteed upper estimate, not a lower estimate of the actual small-only action. The same action is the remaining premise for both the close-anchor and compact-anchor criteria.

AFC's actual divergent-action example adds far jumps. SOC adds none, so AFC is not a counterexample to a future small-only action estimate. SOC also needs no Hilbert-factor approximation, which removes an unnecessary premise from this particular continuation route. The exact unrestricted target remains unresolved.
