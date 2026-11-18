# SC-RCT30-A1 — Independent audit of actual reset traces and the finite-activity diagnostic

Date: 2026-11-18. Auditor: `/root/repository_identity`.
Status: **NO_GAP_FOUND in the stated identity and explicitly restricted calibration.**

The source reviewed is RCT30 v1, `aa5af821c4becb0a935b30dc90bfc8d924253014`, `communication_reset_trace_cadlag_representative_and_label_scope.md`, together with RCU30 v1, `988de9b1070187afb02e2716e7f0484f55284b7d`, and the previously checked NRS reset interface.

## 1. Exact trace identity

For a bounded Borel F and continuous adapted X, the composition F(t,X_t) is predictable. A bounded adapted cadlag M has predictable left-limit process M_(t-), and the two representatives M_t and M_(t-) differ on a countable set of times on each path. Therefore the stated dt-times-probability equality implies F(t,X_t)=M_(t-) at ordinary time. Applying the original marked compensator to this bounded predictable discrepancy gives equality at every genuine flagged reset, including its actual source position X_T. The receiving restriction is handled by its actual mark, not by a future event.

The ordinary-time representative may then replace the future integrand on every one of the finitely many selected actual segments. Right continuity at T and positivity of the exit time from C show that each normalized segment integral converges to |M_T-M_(T-)|^q. Bounded M and finite expected reset count give the required dominated convergence for every fixed q>0. This proves the identity, with the correct left limit at birth and right value after the reset. No martingale property is used.

For a square-integrable martingale, the q=2 sum is precisely its selected-reset jump energy and is bounded by its expected quadratic variation. The immutable color has the constant representative I and consequently zero trace already. This statement supplies no trace for a different Borel normal field.

## 2. Compatible finite-activity kinetic calibration

In the displayed process, the mean of the fresh uniform velocity is zero, so the deterministic between-mark drift V dt cancels the compensator drift -V dt exactly. Thus V is the compensated reset martingale. On the stated finite horizon it is bounded by exp(T_*), and its bracket density is exactly 1/3+V_(t-)^2. The kinetic position remains within T_* exp(T_*)<1/2 of its initial sign point. Hence the two immutable labels are genuinely separated at every time, and the stated fractional-moment observation bound implies a finite complete logarithmic-width Brier integral.

The normal n_x=1_{x in {-1,1}}, n_0=0 is nonzero on the positive ordinary occupation before the first reset. After the first reset, fresh velocity is nonzero almost surely; on each of the finitely many between-reset intervals, X is strictly monotone. Thus visits to either special position have zero ordinary duration, proving the annihilation relation. Predictable compensation then also excludes later reset births at those special points.

The bounded cadlag ordinary-time representative of that normal is 1_{t<T_first}. It jumps from one to zero at the first reset, while the predictable Borel birth value remains one. Selecting the fresh velocity in C0 contributes exactly eta(C0), and the first-reset density is exp(-t)dt. Therefore the trace is eta(C0) integral_a^b exp(-t)dt, strictly positive. Since all velocities stay inside C, no unaccounted exit truncation appears.

This is a compatible same-path descendant family whose normalized densities cannot satisfy RCU's UI premise, because that premise would force the proved normal trace to vanish. It is stronger than an abstract conditional-count array, but it lacks the infinite small-mark stable lower bound and the exact increment-even stable generator required by the repository target.

## Verdict

The zero-jump cadlag representative is a valid sufficient field-specific trace condition. The actual immutable-bit trace is already zero and cannot be counted again as a normal-field trace. The finite-activity example verifies that fresh Poisson resets, bounded kinetic velocity martingales, positive bracket density, and the stated label-width property alone do not close that gap. The complete stable small-mark evolution remains the essential missing input; no target counterexample or unrestricted no-segregation theorem follows.
