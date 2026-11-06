# Research checkpoint — organization handoff, 5 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED.

## Current task and provenance

This checkpoint organizes existing research. No new mathematical proof is claimed and no new timed research window was started. The last recorded research window, 4 November 2026, is closed. Earlier “ACTIVE” text is preserved as execution history.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov.
SOURCE_MAIN_COMMIT: 3a339cb02ff17627835fc1773b24c6b6ffbb56cd.
LATEST_PRESERVED_RESEARCH_COMMIT: 63db8e10ba659bfc621ec38b95b4eaa33ad7ee22.

The latter is two commits ahead of main and adds 76 files without changing any inherited source. The organization retains all 5,229 files and archives the exact previous root navigation. Read [provenance](docs/research/PROVENANCE.md) for scope and the known pre-existing partial numerical archive.

## Read next

[SUMMARY.md](SUMMARY.md) → [current state](docs/research/CURRENT_STATE.md) → [open obligations](docs/research/OPEN_PROBLEMS.md) → the exact proof and matching audit. The [results](docs/research/RESULTS.md), [approach ledger](docs/research/APPROACHES.md), [claim records](docs/research/claims.json), and [catalog](docs/research/catalog/README.md) prevent rediscovery and scope drift.

## Supported progress and unresolved gates

- **Primary native route:** FLR supplies synchronized finite-locus structure; LPB improves its source; CFE initializes the same actual receiving fiber; FCE supplies genuine finite contacts for each color. **Source-controlled finite-height spatial overlap of their contact projections is still open.** RTD/RTP pay specified receiving transport gaps, but not a general expansion-to-gap implication.
- **Actual-law alternative:** JSE/OEG supply exact envelope laws and a common decoder directly on OEG's new laws. Full-tail common occupation and compatible horizon/onset costs remain open. UDR and MOC retain their exact comparison and observation scopes. ODS has already identified the limitation of the current parameter estimates.
- **Signed-core alternative:** CSL/YCD retain coefficient-curvature covariance and possible singular initial-fiber trace loss. Positive-time compactness does not pay either defect.
- **Already recorded proper classes:** near-local order, small contrast, Hilbert-factor and other controlled-complexity kernels, specified geometric/solution classes, and additive-reference classes. Exact premises and audit versions are in the results ledger.

NEXT_RESEARCH_ACTION_IF_AUTHORIZED: OPEN-1, a finite-height native propagation/overlap theorem with fixed-parameter order and genuine contact projections.

SUPPORTING_TEST: OPEN-2, relate general endpoint-coverage loss to payable receiving work.

ALTERNATIVES: OPEN-3, a compatible full-tail actual-law bridge; OPEN-4, the complete signed core response.

FINAL_GATE: OPEN-6, full target normalization and quantifier audit only after a sufficient mathematical gate is closed.

## Non-repetition guardrails

Do not infer overlap from separate contact existence, endpoint tubes, weak path convergence, or generic convexification. Do not condition freely on a variable infinite inner path. Do not turn a class-dependent diffusion onset into a uniform cutoff estimate. Do not cancel positive copy heat, forget actual receiving tails or post-exit values, or substitute a method counterexample for a fixed-tuple classical counterexample.

The [approach ledger](docs/research/APPROACHES.md) records the concrete failure and reopening condition for each family. Written scoped audit evidence is not formal verification.

## Exact target

The following marked block is verbatim from the original launch. The readable contract and precise negation are in [TARGET.md](docs/research/TARGET.md).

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

## Physical organization handoff — 5 November 2026

The mathematical handoff and exact target above are unchanged. The repository root now holds six entry files. Former root notes and audits live under `research/legacy-root/notes/`, checkpoints under `research/legacy-root/checkpoints/`, historical session records under `research/legacy-root/session-records/`, and computational artifacts under `experiments/legacy-root/`. Existing dated research windows retain their internal layout.

The [cleanup manifest](docs/research/migration-2026-11-05/README.md) accounts for all 5,267 pre-cleanup files at `8a4de38661f3fbb25ac5ae613f63a1bc90751685`. Use `python tools/repository_layout.py locate <old-path>` for old names; use the original-layout export for historical link or execution context. This organizational work did not reopen the research window, change a proof, or rerun experiments.
