# Research checkpoint — native overlap continuation, 5 November 2026

PROJECT_STATE_AND_TARGET_VERSION: ACTIVE RESEARCH; exact Target v1 UNRESOLVED.

## Execution and repository

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov.
SOURCE_MAIN_COMMIT: 8a4de38661f3fbb25ac5ae613f63a1bc90751685.
WORKING_BRANCH: research/2026-11-05-native-overlap; upstream origin/research/2026-11-05-native-overlap.
GIT_SYNC: COMMIT_AND_PUSH, authorized by current launch; no force updates.
OBSERVED_START: 2026-11-05 20:48:53 UTC (21:48:53 Europe/Zurich).
FIXED_DEADLINE: 2026-11-06 06:48:53 UTC (07:48:53 Europe/Zurich).
PROJECT_WINDOW_BUDGET: NEW 10 hours including orientation; this explicit value controls over later four-hour wording. Preserve this deadline across resumptions.
ACTUAL_MODE: active interactive execution with tools and actual workers; no end-of-window handoff.
LAST_OBSERVED_CLOCK: 2026-11-05 21:40:09 UTC, elapsed 51 minutes 16 seconds from the fixed start.
PUBLISHED_MILESTONE_1: b93ceaa68b314bea64e36961b26708a4cd81d870; remote readback verified, all 5,263 inherited non-navigation files unchanged.
CURRENT_PUBLICATION: second audited milestone prepared; consult actual branch HEAD for its resulting commit.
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

## Audited progress and exact remaining obligations

The current directory’s README and SOURCE_INDEX record exact source/audit versions. All results below are auxiliary, conditional on the preserved native failure reduction; none resolves the original estimate.

- MTP: the same original native rows and full receivers admit source C/(2+t), with logarithmic cumulative source after the native limit at each fixed horizon.
- LNC: an integrated logarithmic near-collision bound holds on actual NET/RTP selected paths. Isolated crossings remain possible.
- GMT: simultaneous global minimum fibers at common almost-everywhere times; same-epigraph identification of the minima; full positive defect measure A/(2+t) dt-Dm, including singular downward losses.
- SPC/GBR: normalized phase-power confinement and arbitrarily late fixed good blocks with bounded total defect and uniformly bounded selected height relative to the minima. The actual minimum increments telescope before the native limit.
- CML: the barrier’s retained negative transport pays every minimizing phase location at common good times. Both families initialize on one common absolute receiving velocity ball, with natural-scale compact centers. Their actual selected ledger retains both receiving curvature and pressure.
- MDS: a fixed mass multiplier L gives shifted-minimum upper growth coefficient epsilon_L=O(L^-sigma). Retaining exact barrier credit yields physical relative-level separation. The rescaled logarithm still loses log L+(1/sigma)log(2+t), and downward minimum variation is not assumed small.
- KJN: actual conservative full-tail jump laws with fixed ellipticity and the same smooth positive density obstruct the specified fine-Gaussian covariance telescope. This is not a target counterexample and has no fixed coarse observation.
- KJC: adding one fixed transported coarse Gaussian velocity observation to that entire KJN family bounds its logarithmic loss by C(h_*^(1/sigma)+sum rho_j), uniformly in N. The exact shell resonance has summable width. This family-specific result supplies no general occupation theorem.

MAIN_UNPAID_OBLIGATION: prove a source-paid interaction or coverage theorem for the CML/GBR uniformly confined, common-ball, bounded-relative-height selected families. The original source must pay any new paths or receiving-image expansion. Do not import an arbitrary convexified inclusion’s endpoints, or assign ordinary-time receiving bounds to isolated collision traces.

NEXT_EXECUTABLE_ACTION: test whether failed finite-height coverage forces a debit in CML19 beyond the available curvature/pressure budget; in parallel test repeated actual selected rendezvous against MDS physical separation. The actual-law alternative now asks for a coarse-observation estimate with a native-paid mixing norm, rather than one depending on smooth-density derivatives.

## Active work and preservation

Root owns checkpoint/navigation/publication and whole-target audit. Worker native_overlap studies physical-separation interaction; receiving_pressure studies general source payment of branching; kjn_audit studies coarse observation beyond the constructed smooth-density family. Prior setup work established verified sparse Git access.

New source notes and version-specific audits are in research/2026-11-05-native-overlap/. Exact initial navigation is preserved there. Historical source files remain unchanged. A new explicitly dated catalog snapshot will cover the newly published milestone; the older catalog remains a frozen historical inventory. The fixed deadline above has not been extended.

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

