# Research checkpoint — 2 November 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; NEW authorized eight-hour window ACTIVE.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; initial head e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332. The complete remote tree has 3993 entries and is not truncated. No AGENTS.md or OVERVIEW.md occurs in it. README.md is the established concise overview. No pre-existing local checkout or task files were present. Ordinary Git clone fails because the execution proxy is unavailable; the GitHub connector is working. Relevant files are materialized in /workspace/scratch/e2f507e26b69/nonlocal_kinetic_KrylovSafonov. Publication will use complete-base-tree commits and non-force expected-head ref updates, preserving unmaterialized and unrelated files. GIT_SYNC: COMMIT_AND_PUSH.

EXECUTION_MODE: AUTO. OBSERVED START: 2026-11-02T08:37:06Z. FIXED DEADLINE: 2026-11-02T16:37:06Z. PROJECT_WINDOW_BUDGET: 8 hours including orientation, explicitly newly authorized by the user. Zurich: 2 November 09:37:06 CET to 17:37:06 CET. The explicit eight-hour header and new-window authorization govern over the legacy four-hour wording. Do not reset this deadline on resumption. Active-work duration is not separately measured.

The previous completed window and its recovery are preserved verbatim in research/2026-11-02-window/initial_checkpoint.md and initial_readme.md, and remain in Git history. The current launch renews the research window, not any mathematical claim.

## Exact authoritative target

Source: launch_message.txt at initial main. Exact marked block follows.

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

## Contract

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly over every stated measurable increment-even stable-comparable kernel and bounded classical solution. Negation requires one fixed tuple (d,s,lambda,Lambda) for which every alpha in (0,1) and every finite C fails. No source-receiver symmetry, continuity, factorization, contrast, density or moment premise may be added. Critical interfaces are the original chronological law, structural uniformity, source history and both endpoints, legitimate cutoff/limit order, physical position/time, and the classical-solution interface.

## Current mathematical state

The unrestricted target remains unresolved. The inherited near_local_exact_target_corollary_20261026b.md establishes the exact target for s sufficiently close to one, for each fixed d,lambda,Lambda; this window inspected its precise statement but did not repeat the entire previously audited dependency chain. The earlier overview had omitted this partial theorem; README now records it.

New-window results and audit locations are indexed in research/2026-11-02-window/SOURCE_INDEX.md:
- MSM1--6: a checked all-dimensional positive density component for deterministic additive even rows and Borel velocity-only altered transport, proved with 3d selected jump times. Independent audit: direct_audit_multidimensional_switching_minorization.md. State-dependent residuals, spatial feedback and local stopping are excluded from this auxiliary theorem.
- SMH1--8: checked small-mass Gaussian Fisher/heat comparisons; exact shifted-age prior order; a signed removal cost O(log H/(H ell)); a static example proving the general small-mass logarithm sharp. Root audits retain all cap, independence and sign qualifications.
- LSC1--7: independently checked fixed-terminal lag-strip comparison of the actual terminal fine-age and physical coarse-age Student currents, with all source/death and boundary costs. It is a current DIFFERENCE, not the missing fine physical current bound.
- PAC1--7: exact shift-closed Pareto kernel identities and a written chronology comparison. Its elementary weighted age telescope has fine entropy coefficient ONE. The full application remains separately auditable and is not a target proof.
- RSP1--12: checked proper-class source-Palm crossing estimates, short-age rank variation and a quantitative receiving weak trace; ordinary graph substitution at post-source singular ranks remains unjustified.
- QSR: actual finite-moment quantile/source initial-response identities and a graph-sensitive variance formula; an order-one graph increment must occur over vanishing rank motion under whole monokineticity. This is a compatibility constraint, not a contradiction.
- SRS1--6: checked actual classical residual compression for sigma<1 and the sharp divergence threshold at sigma=1. The solutions are uniformly Lipschitz, so this only refutes an overextended auxiliary no-compression claim.
- LTC/STC: checked scalar two-mark and three-mark density components, subsumed in part by MSM, with their proper coefficient and transport scopes retained.

## Exact open obligations

1. Actual entropy route: the exact balance retains F/h with coefficient ONE. A signed integrated full-phase Student covariance-shear upper bound C_R/h at vanishing spatial blur remains unproved. Doob/physical differences, coarse bounds, Pareto translation and age integration do not independently provide it.
2. Rank route: transfer an ordinary-time Borel graph identity to the actual receiving rank-motion measure, or supply a sufficient renormalization/entropy chain rule. Source-Palm endpoint displacement and quantile response do not themselves bound receiving concentration.
3. Direct classical route: close the shared-solution initial/meeting-face geometry with the actual receiving residual. New independent-channel components do not permit arbitrary spatial/history feedback.
4. A negative resolution still needs an admissible classical sequence for ONE fixed structural tuple defeating every Holder exponent. The high-contrast hitting law and static/auxiliary countercalibrations do not meet that contract.

## Active execution and continuation

LAST_MILESTONE_CLOCK: 2026-11-02T09:09:56Z, 32 minutes 50 seconds after observed start. The fixed deadline remains 2026-11-02T16:37:06Z. This is an ACTIVE checkpoint, not an execution boundary. Continue substantive research; do not reset or extend the clock.

Root coordinates exact target fidelity, audits and publication. Workers signed_current, rank_source and direct_contact continue the corresponding mathematical obligations. Root alone edits README and checkpoint. New research is under research/2026-11-02-window/.

NEXT_ACTION: test whether actual source structure improves the sharp general entropy-removal cost; independently reconstruct the quantile/source receiving interface and seek a paid receiving-rank distortion or chain rule; test the common-contact geometry against spatial feedback.

PUBLICATION_STATUS: the first material milestone is prepared from task-owned files. Publish using the current complete remote base tree and a non-force expected-head update; preserve all unmaterialized entries. The resulting commit and verified branch head will be recorded in the next checkpoint update. Initial remote head was e3d2e7ceba76a8ce17dcc7085ccbfe18f2f09332; no unrelated edits were found in the initially empty local workspace.
