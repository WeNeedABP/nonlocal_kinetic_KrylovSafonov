# Research checkpoint — 1 November 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; recovered head 1fdcb0814fed5887c27e7a7e84e37d566928c9f9; complete base tree 79f05d5a2cb0a71de8f432731026c5d47a6aa2ab (3493 recursive entries, not truncated). No local checkout or pre-existing files were present. Selected-source workspace: /workspace/scratch/9c1c5a2cc881/nonlocal_kinetic_KrylovSafonov. GitHub connector reads and complete-base-tree commits preserve every unmaterialized entry. Use expected-head non-force updates. No AGENTS.md occurs in the complete tree. GIT_SYNC: COMMIT_AND_PUSH.

EXECUTION_MODE: AUTO. OBSERVED START: 2026-11-01T18:46:29Z. FIXED DEADLINE: 2026-11-02T02:46:29Z. PROJECT_WINDOW_BUDGET: 8 hours including orientation, explicitly renewed by the user. Zurich times: 1 November 19:46:29 CET to 2 November 03:46:29 CET. Do not reset on resumption. Legacy four-hour wording is superseded by the explicit new eight-hour authorization. Actual active-work duration is not separately measured.

## Exact authoritative target

Source: launch_message.txt at recovered main; exact marked block follows.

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

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly over every stated measurable increment-even stable-comparable kernel and bounded classical solution. Negation requires one fixed parameter tuple for which every alpha in (0,1) and finite C fails. Do not add coefficient continuity, factorization, source-receiver symmetry, contrast, density, moment or geometry premises. Preserve the inherited classical interface and distinguish it from the merely continuous ancient sharp profile. Critical interfaces: actual original law; uniform structural constants; exact sources and both anchors; cutoff/alpha order; physical time and position; no frozen-prior substitution.

## Recovered state and active work

README.md is the established overview. The old checkpoint is preserved in research/2026-11-01-window/initial_checkpoint.md. Exact next gates: research/2026-10-30-second-window/root_final_continuation_obligations.md. The current index and exact inspected source bytes govern; historical summary sections retain their original dates.

RAC/RDG provide a matching labeled actual-law strip/current formulation. ZTD calculates coefficient one for zero-temperature diagonal conversion; FAD shows upper activity alone is insufficient. These are conditional reductions, not a solution. Root is reconstructing the exact source/current identity; independent workers pursue lower-small-jump contraction, the stable replacement of FAD, and a direct communication route.

NEXT_ACTION: derive a concrete lower-ellipticity gain, retaining the same conditional actual law, sources, endpoints, and spatial-observation limit. Success criterion: a strict signed entropy contraction or uniform C_R/h upper bound for the RDG labeled physical current. Alternative: actual scalar coercivity in one fixed readable cost class, with source costs paid.

No complete target proof or admissible counterexample has been obtained in this new window. No publication yet for this window.

## First substantive milestone — active window

Observed preparation clock: 2026-11-01T19:12:44.734351+00:00. The fixed deadline remains 2026-11-02T02:46:29Z; this is NOT an execution boundary.

New results: LRC inverse recent-density moments under the original adapted law; SRG singular finite receiver gauges with root reconstruction; TCP preserves a fixed divergent component and makes total source log-minus subleading (written proof, separate full audit not yet recorded); SDE/STE/HCG actual same-clock endpoint entropy bounds in their stated additive/conditionally Gaussian classes, with independent audits; APG actual Palm-endpoint KL gate and generic logarithmic ceiling; CPK compensated cross-scale excursion packing and OCK occupation-clock refinement. SN/LSN calibrate sharp full-path logarithmic and log-log thinning costs; they do not transfer lower bounds to endpoint entropy.

MFC supplies a finite-activity moving-future-clock deletion identity. The zero-temperature predictable incoming deficit vanishes, so it is not a new strict contraction by itself. At positive temperature a candidate stable-scale integrated Bregman inequality is being tested. Saved heat_bregman_probe.py/json are numerical diagnostics, not certificates. Arbitrary-prior and actual-pair hypotheses remain open.

NEXT_ACTION: establish or refute integrated reverse-Bregman coercivity for a common heat-observed pair with arbitrary prior, including finite-clock/cutoff/coarse-scale debts. If valid, reconstruct its actual moving-future-clock application and retain every terminal source. Alternative: APG uniform actual Palm-endpoint information under adaptive Gaussian innovations; or an upper return-mass bound contradicting CPK/OCK.

Workers have saved completed auxiliary notes. Root owns summary, checkpoint, exact target, and upstream publication. Research continues. No unrestricted proof or admissible target counterexample exists at this milestone.
