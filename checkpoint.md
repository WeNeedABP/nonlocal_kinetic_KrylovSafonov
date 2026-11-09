# Research checkpoint — active window, 9 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; substantive research ACTIVE.

## Repository and execution

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; local root `/workspace/scratch/4ff4aeab7446/nonlocal_kin_krylov`; branch `main`, upstream `origin/main`.
- Start commit: `1301b54e249300db80a89fd724669595831cf708`; exact full base tree `0151ed51dcd6dd09596a752114799d9d2747723f`.
- NEW authorized budget: eight hours; the explicit PROJECT_WINDOW_BUDGET governs repeated four-hour prose.
- Observed start: **2026-11-09 08:23:21 UTC** (09:23:21 Europe/Zurich).
- Fixed deadline: **2026-11-09 16:23:21 UTC** (17:23:21 Europe/Zurich). Preserve it across resumptions of this run.
- Latest observed timing check: **11:00:58 UTC**, elapsed **2 hours 37 minutes 37 seconds**. This is an active milestone, not an execution boundary.
- Actual mode: interactive tools, observed clock and three independent workers. No background work after a response is implied.
- GIT_SYNC: ordinary task-owned commits/non-force pushes expressly authorized. First reviewed milestone pushed successfully to `main`: `f3616aa42964b1ed74436d29e07237a22b38598b`, tree `12b556dcd7b8dd0e6af414fc29252e4129a7b41b`; remote head independently reread. Second reviewed milestone pushed: `6ffe5b736c6432c93cab15144bbbfc5965ccc055`, tree `60bc7e5d763dc4c02fdf2edb4b263f3d1f9419f2`, with independently verified remote head. Subsequent work remains active.
- No pre-existing local checkout or uncommitted work was present. The selected GitHub connector resolved the repository. An exact shallow sparse checkout was reconstructed and its commit and all tree hashes verified. Unconsulted historical blobs remain unmaterialized; the full base tree is retained.

## Contract and exact authority

Authoritative source: marked block of `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`; identical statement in `docs/research/TARGET.md` and below. For each fixed `(d,s,lambda,Lambda)`, prove some positive uniform Euclidean Hölder exponent and finite constant for all stated classical solutions/kernels, or refute for one fixed tuple and every positive exponent. Preserve full tails, source bound, increment-even versus source–receiver distinction, true exits, actual law/profile identity and limit order.

## Checked results in this window

Exact sources, frozen blobs and matching written reviews: `research/2026-11-09-signed-current/SOURCE_INDEX.md` (thirty records). CHECKED means the stated scoped written scrutiny, not formal verification.

The canonical ordinary posterior has an actual receiving trace and full squared/KL jump dissipation (OPRT/OPE), with stopping-time and continuous-clock versions. SAP pays ordinary same-field copied-prior alignment using a reserved genuine source square. CBL retains the complete posterior information measure. CPB pays full curvature, absolute transport and collision on the original classical approximations' own common laws, before true exit.

TFV now supplies the exact reflected-copy equation with fixed initial velocity noise and a source-paid averaged fine face. GCN preserves actual transport under a same-path Galilean change. Their remaining critical score is real: FSC gives a positive frozen signed-current calibration, with its missing temporal native premise explicitly retained.

FST replaces a changing mark cutoff by one fixed physical segment tensor. After fixed Student velocity smoothing its matrix coefficient is bounded and elliptic, and OPRT pays the coarse-posterior discrepancy. The complete equation still contains a mixed space/velocity derivative; it is not a positive full-phase diffusion.

SAD gives one binary spatial decoder for a genuine compact-velocity birth and its actual short-age arrival. On this source-inflow baseline the errors are O(h sqrt(D)) and O(sqrt(D)), so the uncopied information difference is o(h) for h=D^theta, theta<1/2. The whole ordinary-population baseline has a different, explicitly local bound. FVE gives a one-sided focal Pucci envelope inequality, without comparing its new winning states to the original native profile.

Additional checked tools: SMC's integrable genuinely small-mark current; CSM's selected information clock; GCR's constant receiving core at genuine copy scale; BWS's backward-window label shift. Their exact mark, prior and time restrictions are retained in the sources.

## Exact remaining obligations and active action

The main obligation remains a signed bound for the complete coefficient-dependent copied current on the same actual law. Ordinary source-prior alignment is paid in SAP; coefficient-weighted refit is not. FST exposes a fixed matrix covariance and an explicit mixed transport flux. TFV/FSC show that fixed oblique noise alone does not remove the critical signed current. Generic projected-law overlap is also unavailable in STO's stated inherited scope.

The next concrete action is to combine the fixed-tensor covariance potential with the complete mixed flux, and to derive the exponential first-source-age equation and entropy balance. Exponential damping has the same occupation prior after observation; the copied birth comparison still needs payment. In parallel, test whether actual classical compatibility compares the focal envelope winners. No closing potential, unrestricted theorem or admissible counterexample is claimed.

ARTIFACTS_AND_ACTUAL_WORKER_STATE: coefficient_potential derives the exponential source-age equation and focal winner comparison; receiving_trace derives its exact entropy/current balance; native_regularization tests the fixed-tensor Gaussian potential with the complete mixed flux. Root audits frozen versions, pursues the signed closure and maintains publication.

NEXT_ACTION: Derive the complete same-prior exponential source-age balance and the fixed-tensor covariance potential with its mixed space/velocity flux. Test the signed copy derivative after physical-time averaging, without differentiating the measurable row. Preserve the original actual law, source survival, all time faces, and copied birth-refit square.

PARKED_FAILURES: unpaid instantaneous rough-row potentials; replacing history hiding J by incoming revelation G; automatic second-order short-history cancellation; relative raw-curvature bounds for the localized positive current; dropping the adaptive regularizer's logarithmic clock; treating analytic colored receivers as physical sources; replacing same-time communication by time-erased or last-death-record overlap.

Historical sources and exact versions are preserved. The first milestone publication receipt is in `research/2026-11-09-signed-current/publication_receipts.md`. Research continues until the fixed deadline or a genuine earlier boundary.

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
