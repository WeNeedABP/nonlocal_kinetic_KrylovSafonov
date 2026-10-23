# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Active research; target v1; unresolved. Exact target retained below.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; local checkout unavailable (read-only placeholder .git); GitHub repository lukasniebel/nonlocal_kinetic_KrylovSafonov, default branch main; GIT_SYNC COMMIT_AND_PUSH via GitHub API if necessary.

## EXACT_TARGET

<TARGET_PROBLEM_BEGIN>

```latex
Fix $d\geq 1$, $s\in(0,1)$, and $0<\lambda\leq\Lambda$.
Write $B_r=\{z\in\mathbb{R}^d:|z|<r\}$ and set
\[
&#x20;   D=[0,1]\times B_1\times\mathbb{R}^d,
&#x20;   \qquad
&#x20;   Q=(0,1]\times B_1\times B_1.
\]
Let $K(t,x,v,v')\geq 0$ be a measurable kernel satisfying
\[
&#x20;   K(t,x,v,v+w)=K(t,x,v,v-w)
\]
for every $(t,x,v)\in Q$ and $w\in\mathbb{R}^d\setminus\{0\}$,
together with the ellipticity bounds
\[
&#x20;   \lambda |v'-v|^{-d-2s}
&#x20;   \leq K(t,x,v,v')
&#x20;   \leq \Lambda |v'-v|^{-d-2s}
\]
for every $(t,x,v)\in Q$ and $v'\neq v$.
No continuity or small-oscillation assumption is imposed on the
dependence of the kernel on $(t,x,v)$.

Suppose that $f:D\to\mathbb{R}$ is bounded and is a classical solution of
\[
&#x20;   \partial_t f(t,x,v)+v\cdot\nabla_x f(t,x,v)
&#x20;   =
&#x20;   \operatorname{P.V.}\!\int_{\mathbb{R}^d}
&#x20;   \bigl(f(t,x,v')-f(t,x,v)\bigr)
&#x20;   K(t,x,v,v')\,\mathrm{d}v'
&#x20;   +h(t,x,v)
&#x20;   \qquad\text{in }Q,
\]
where $h\in L^\infty(Q)$ and the principal value is taken at $v'=v$.

Do there exist constants $\alpha\in(0,1)$ and $C<\infty$,
depending only on $d,s,\lambda,\Lambda$, such that every such solution
satisfies
\[
&#x20;   \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
&#x20;   \leq C\left(
&#x20;       \|f\|_{L^\infty(D)}
&#x20;       +\|h\|_{L^\infty(Q)}
&#x20;   \right)?
\]
Establish or refute this estimate uniformly over all kernels satisfying
the stated hypotheses.
```

<TARGET_PROBLEM_END>

## CONTRACT

Task: establish a uniform Euclidean interior Holder estimate for every bounded classical solution and every measurable, increment-even kernel with the stated two-sided bounds. Constants may depend only on d,s,lambda,Lambda. Negation: for some fixed admissible d,s,lambda,Lambda, for every alpha in (0,1) and every finite C there is an admissible kernel and bounded classical solution with bounded source violating the displayed estimate. Critical interfaces: increment-evenness does not imply symmetry in (v,v'); velocity-only regularization must transfer to x,t; bounds and equation hold only for |v|<1 and |x|<1, but f is bounded at all velocities.

## EXECUTION

Interactive execution with actual tools and independent workers available. Observed start 2026-10-23T12:11:42Z (14:11:42 Europe/Zurich). Authorized cap 3 hours, deadline 2026-10-23T15:11:42Z. No background continuation is assumed; actual boundary and timestamps will be recorded.

## CHECKED_RESULTS

ER1: exact extremal sandwich and converse measurable-kernel realization for bounded smooth functions; extremal_reduction.md. ER2: exact Galilean/fractional scaling. ER3: smooth kernels with nonuniform transpose cancellation. CP1: any valid Euclidean exponent must be at most 2s/(1+2s); counterexample_probe.md. CP2: constant-kernel transported modes decay exponentially. CP3: a single admissible step coefficient has unbounded transpose cancellation. These are written calculations self-checked by their authors; independent review pending.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

Full estimate remains unresolved. Missing: uniform kinetic oscillation reduction for extremal inequalities, or a counterexample eliminating every positive exponent at fixed parameters. Available divergence-form theorems require additional cancellation. A newly inspected local second-order measurable-coefficient result does not directly apply to jumps.

## ACTIVE_ROUTES

Main route: derive a nonlocal kinetic measure-to-point/occupation lemma for the exact extremal class. Alternative: construct coefficient-designed high-frequency profiles satisfying the sandwich. Last result: explicit converse realizes every smooth sandwich profile by an admissible kernel.

## REJECTED_OR_PARKED_ROUTES

Naive divergence-form application fails the cancellation interface (ER3/CP3); freely transported constant-kernel plane waves are damped (CP2). Two forced jumps plus a small residual displacement gives open-set accessibility, not arbitrary-measurable-set hitting.

## ARTIFACTS_AND_ACTUAL_WORKER_STATE

checkpoint.md created first; launch_message.txt and procedure saved next. Research: extremal_reduction.md, counterexample_probe.md, source_checks.md (being extended), proof_route.md and nonlocal_bridge.md (workers developing). Actual workers: proof_route, counterexample_probe, theorem_interface, nonlocal_bridge. Only root edits this checkpoint and SUMMARY. Local .git placeholder prevents ordinary local git operations; GitHub API can commit an explicit task-file tree while preserving existing repository files.

## NEXT_ACTION

Derive a uniform stopped occupation estimate for stable-like kinetic jump processes, testing the weighted entropy comparison at the exact shear directions. Success would supply the missing measure lemma; failure must identify a precise mathematical obstruction.

## ALTERNATIVE_ACTION

Try nonseparable bounded smooth profiles satisfying the extremal sandwich at shrinking scales, using ER1 converse to realize any successful profile by a kernel.

