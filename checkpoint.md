# Research checkpoint — active continuation, 10 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; active substantive research in the newly authorized window.

## Repository and execution

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; local root `/workspace/scratch/f986a9116040/nonlocal_kin_krylov`.
- Observed upstream branch: `main`, head `37ab354a2f503457eb4a375cb8c360be4b3418cf`, full tree `ceb06fd58cfec770d02cd6f7976833f3bea6a62d`.
- No pre-existing local checkout or unrelated working changes were present. GitHub connector access is available; direct clone lacked credentials. The exact sparse checkout has been reconstructed with the full base tree and original commit identity preserved.
- GIT_SYNC: ordinary task-owned commits and non-force pushes authorized by this launch.
- NEW authorized PROJECT_WINDOW_BUDGET: **8 hours**; this explicit value governs the repeated four-hour prose in the launch.
- Observed start: **2026-11-10 06:34:19 UTC** (**07:34:19 Europe/Zurich**).
- Fixed deadline: **2026-11-10 14:34:19 UTC** (**15:34:19 Europe/Zurich**). Preserve this deadline across resumptions of this run.
- Actual mode: interactive tools, observed clock, and real parallel workers. No background continuation after a final response is claimed.
- Previous window and all previous proof/data bytes remain frozen. Original navigation is archived in `research/2026-11-10-transport/inherited/`.

## Contract and authoritative source

Exact authority: marked block of `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`, identical to `docs/research/TARGET.md` and the retained block below.

For every fixed `(d,s,lambda,Lambda)`, the desired assertion is the existence of one positive uniform Euclidean Hölder exponent and finite constant for all the specified classical solutions and measurable increment-even stable-comparable kernels. Its negation requires one fixed tuple for which every positive exponent and every finite constant fail. Retain the global velocity sup norm, full receiving tails, true exits, bounded source, actual classical hypotheses, and the distinction between increment evenness and source–receiver symmetry. No extra regularity or small contrast premise is authorized.

## Recovered frontier and current obligations

The exact target is still unresolved. The inherited 9 November index contains 99 scoped written reviews, not formal verification. Source/audit versions are retained in the new [source index](research/2026-11-10-transport/SOURCE_INDEX.md).

NEW CHECKED AUXILIARY RESULTS:

- EGD extends the native colored-flux and reaction defects to the genuine even receiving gain. It settles the saved unreviewed ERN probe; it does not pay the fine-copy spatial score.
- NRR proves natural-source age-rectangle mass floors and a count-free all-event classifier bound on the actual source chain. It establishes chronology, not a spatial minorant.
- GSR transforms the natural product source into constant-rate resets under a bounded path change of measure. It retains native smallness under its own posterior and receiving trace, supplies a velocity moment above one for every stable order, and gives linear smallness of the unweighted spatial risk. Its transformed kernel is generally non-even and needs separate tail analysis.
- BPS stays on the original even law and proves an unweighted spatial risk bound C D^theta, theta>0, with an exact scalar ballistic current and both native endpoint faces. The remaining kernel covariance has only a nonintegrable C R/tau bound.

Exact proofs and independent written audits are linked by frozen Git blob in the current source index. No result is promoted to the target estimate.

LIVE NEXT ACTION: prove and audit the fast polynomial ground-state extension using only a lower bound on its potential, including finite expected cutoff counts and integrated quadratic jump variation. Then test whether accelerating the resulting constant reset mechanism yields strong spatial occupation control beyond the archived smoothed-diffusion result. A weak diffusion limit alone cannot transfer an arbitrary Borel tag decoder.

PARALLEL ACTIONS: audit the natural transformed odd/tail current and tempered-copy ledger; test whether constant-rate source renewal changes the previously missing common occupation domination for directional curve arguments. The frozen spatial-deficit ballistic bridge still requires uniform spatial semiconcavity or a comparable quantitative decoder regularity, which the native classical approximations do not currently supply.

PARKED: source velocity replaced by receiving velocity; small pre-copy total variation paired with an unbounded fine-copy score; fixed-floor estimates promoted to a whole-characteristic bound; generic fixed-terminal density/minorization; a weak path or law approximation used against varying Borel decoders. Existing fast-reset/BGK archive must be checked before repeating its route.

ARTIFACTS_AND_ACTUAL_WORKER_STATE: root owns navigation, the BPS audit, and the overall communication bridge; old-prior worker examines accelerated-reset occupation after checking the archived fast-reset obstruction; transport worker derives fast ground-state weights; recovery worker audits the transformed current and checks source-renewal occupation. All are actual tool workers. No final resolution or background execution is claimed.

PERSISTENCE: first current-window milestone is being prepared from task-owned paths only. Upstream main was rechecked at the original head at 2026-11-10 07:19:36 UTC. No new push has yet been claimed.

## Exact target (unchanged)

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
