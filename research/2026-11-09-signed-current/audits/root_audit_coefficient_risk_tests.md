# Audit: weighted-risk refit and instantaneous row switches

Date: 2026-11-09 UTC. Reviewer: `/root`.

CANDIDATE_VERSION: `notes/coefficient_risk_refit_and_time_switch_test.md`, Git blob `14c9dacc02e6e0e34e5cca846a994f94bd2bdc65`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of a complete auxiliary note. `/root/coefficient_potential` authored it; `/root` checked the conditional algebra, the signed-measure singleton test, the classical field example and the fine-face Gronwall argument. This is written review, not formal verification.

VERDICT: **NO_GAP_FOUND in the stated auxiliary and method-obstruction scopes.**

## Weighted posterior calculation

With a=E[K|O], the weighted optimal predictor v=E[KF|O]/a is well defined on a>0, while a=0 gives K=0 conditionally. Conditional Pythagoras gives Q=Q_opt+E[a(v-u)^2] exactly. Under a common finite observation channel, the derivative of an expectation with a moving predictor consists of the frozen-predictor channel action and its predictor derivative. For v the latter vanishes by weighted conditional orthogonality, and the linear increment term also vanishes. Thus Q_opt'=E integral K(Delta v)^2, rather than -T_K(u). For u the extra term is -2 integral Cov(F,K|O)(G_F-uG), with the density factors cancelling as in WPR3. Subtraction yields WPR6. All signs were reconstructed directly.

This does not align the physical mark diagonal or remove the refit when the calculation is brought back to the native predictor. The scope is an auxiliary channel with frozen F,K, not a physical-time derivative of rough coefficients.

## Row-switch obstruction

Evaluating T_hat d tau<=-dQ+bR d tau+dE on a singleton with no current, clock or error atom forces Delta Q<=0. A deterministic forward-time decrease of c(t) produces a positive backward-time jump in c(t)r_1 when r_1 is continuous and positive. The suggested smooth F(v)=(1+epsilon sin v)/2 with h=-L_cF is an admissible bounded classical field for the original target assumptions: the symmetric integral converges near zero by its O(w^2) difference and at infinity by boundedness. Discontinuity of the coefficient is absorbed by the bounded measurable source; no time derivative of c is present in the equation.

The actual field drift integral and expected bracket have no atom at that deterministic switch. The example therefore refutes the claimed atom-free differential inequality for that particular instantaneous coefficient-weighted potential. It is not a sharp native counterexample, and CRP's general permitted error measure could contain an expressly paid atom. The source correctly restricts its conclusion to a potential for which no coefficient-variation debit has been supplied. It also explicitly excludes a blanket refutation of potentials exploiting FPR's special folded row.

## Fine-trace refinement

The conditional closing proof needs Q>=0, the signed derivative inequality with structural integrable clocks, locally meaningful BV/endpoint representatives, and an averaged fine-face bound along a sequence. The global comparison Q<=C R is not used by the actual addition-and-Gronwall argument. Since R<=R+Q and h+b>=0, averaging the measure Gronwall bound and using TR1 yields coarse risk O(delta_alpha). A finite C_alpha in a bound Q<=C_alpha R^theta can establish the fine trace at each fixed alpha, because the copy floor is sent to zero first. It cannot make the derivative clocks or error constants depend on alpha.

This is a valid weakening of sufficient premises, not a constructed closing potential. The target remains unresolved.

Exact inherited versions inspected: CRP `3da9aa7a228c9cd3232f34c7d77ee283fad1c1c5`, OSW `ce20227dc1f4e70a3716d2e8e2d98ece2f1d6171`, VSW `83abcf0a852fb2d5de3db0c0ee7b8052f577771f`, and FOS `e59fbe5b3beaa2ae2de2892eb043fef18a75efb7`.
