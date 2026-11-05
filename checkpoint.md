# Research checkpoint — native overlap continuation, 5 November 2026

PROJECT_STATE_AND_TARGET_VERSION: ACTIVE RESEARCH; exact Target v1 UNRESOLVED.

## Execution and repository

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov.
SOURCE_MAIN_COMMIT: 8a4de38661f3fbb25ac5ae613f63a1bc90751685.
WORKING_BRANCH: research/2026-11-05-native-overlap; upstream origin/main.
GIT_SYNC: COMMIT_AND_PUSH, authorized by current launch; no force updates.
OBSERVED_START: 2026-11-05 20:48:53 UTC (21:48:53 Europe/Zurich).
FIXED_DEADLINE: 2026-11-06 06:48:53 UTC (07:48:53 Europe/Zurich).
PROJECT_WINDOW_BUDGET: NEW 10 hours including orientation; this explicit value controls over later four-hour wording. Preserve this deadline across resumptions.
ACTUAL_MODE: interactive execution with tools, computation and independent workers.
ACCESS: authenticated GitHub connector; direct Git clone lacks credentials; authentic sparse checkout reconstructed from verified Git objects.
PREVIOUS_CHECKPOINT: research/2026-11-05-native-overlap/initial_checkpoint.md.

## Authoritative target and contract

The complete marked target below is verbatim from launch_message.txt (blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50) and the inherited checkpoint. Readable scope: docs/research/TARGET.md.

Prove the Euclidean interior Hölder estimate for every fixed d>=1, s in (0,1), and 0<lambda<=Lambda, uniformly over all measurable increment-even stable-comparable kernels and bounded classical solutions with bounded forcing. Constants depend only on this tuple. Do not add coefficient regularity or source-receiver symmetry.

Negation: ONE fixed permitted tuple for which every alpha in (0,1) and finite C is defeated by an admissible bounded classical example. Contrast-dependent exponent ceilings and process-only counterexamples are insufficient.

Critical interfaces: actual full receiving tails and true exits; same row/law/profile; native diagonal and finite height; allowed constant dependencies; Euclidean norm in final assembly.

## Recovered state and immediate mathematics

Primary gate OPEN-1: source-controlled spatial overlap of genuine finite lower-contact projections. FLR/LPB/CFE/FCE provide synchronized native extended lsc limits, separated finite sublevels, bounded decaying source, actual fiber initialization, and separate contacts. Read each exact statement and matching audit before reuse; none proves overlap.

Supporting gate OPEN-2: pay loss of endpoint coverage using original receiving work. RTD/RTP currently cover specified gaps only. OPEN-3 actual full-tail law overlap and OPEN-4 exact signed covariance/trace remain alternatives.

NEXT_ACTION: formulate and test finite-height propagation on a buffered compact with steering parameters fixed before the native limit. Determine whether lower-contact receiving integrability forces a spatial set with interior or a common projection. Do not infer this from endpoint tubes or arbitrary convexification; divergent steering height does not close the gate.

## New supported result and active obligations

MTP: the merged time–phase barrier gives the globally decaying source `C/(2+t)` for the same native positive limit class. Proof: `research/2026-11-05-native-overlap/notes/native_overlap_merged_time_phase_barrier.md`, blob `b44b21627a56a54f3dcba9c6a8ce1b21124ad63b`. Root independent reconstruction: `research/2026-11-05-native-overlap/audits/root_audit_merged_time_phase_barrier.md`, blob `94ea913f5a6aa9c976bdedf4d62247590dcb7277`, NO_GAP_FOUND in the scoped auxiliary result. The limiting source budget is logarithmic at each fixed horizon; growing-horizon diagonals remain separate.

LNC: audited source-paid logarithmic near-collision bound for actual NET/RTP paths; `notes/root_logarithmic_near_collision_budget.md`, blob `328b3ae71a3e28ce788c4cd4611d394df500bdce`. Independent audit: `audits/receiving_geometry_audit_logarithmic_near_collision.md`, NO_GAP_FOUND in its stated scope. It does not exclude isolated crossings. Native-minimum synchronization and a relative-minimum source ledger are being derived. The source improvement alone does not remove ODS's exponential deleted-tail cost.

## Workers and artifacts

Parent owns checkpoint/navigation and final target audit. Workers native_overlap and receiving_geometry handle distinct mathematical subproblems. Worker repository_setup completed verified sparse Git access and is now testing an actual-law covariance-telescope obstruction against the Hao–Zhang transfer route.

Root README.md is the established concise overview. New work belongs in research/2026-11-05-native-overlap/. The MTP auxiliary result above is audited; the exact target remains unresolved. Historical checkpoints and source bytes remain preserved. First milestone publication is being prepared.

## Exact target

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

