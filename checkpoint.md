# Research checkpoint — active window, 9 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; substantive research ACTIVE.

## Repository and execution

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; local root `/workspace/scratch/4ff4aeab7446/nonlocal_kin_krylov`; branch `main`, upstream `origin/main`.
- Start commit: `1301b54e249300db80a89fd724669595831cf708`; exact full base tree `0151ed51dcd6dd09596a752114799d9d2747723f`.
- NEW authorized budget: eight hours; the explicit PROJECT_WINDOW_BUDGET governs repeated four-hour prose.
- Observed start: **2026-11-09 08:23:21 UTC** (09:23:21 Europe/Zurich).
- Fixed deadline: **2026-11-09 16:23:21 UTC** (17:23:21 Europe/Zurich). Preserve it across resumptions of this run.
- Latest observed timing check: **12:12:22 UTC**, elapsed **3 hours 49 minutes 1 second**. This is an active milestone, not an execution boundary.
- Actual mode: interactive tools, observed clock and three independent workers. No background work after a response is implied.
- GIT_SYNC: ordinary task-owned commits/non-force pushes expressly authorized. First reviewed milestone pushed successfully to `main`: `f3616aa42964b1ed74436d29e07237a22b38598b`, tree `12b556dcd7b8dd0e6af414fc29252e4129a7b41b`; remote head independently reread. Second reviewed milestone pushed: `6ffe5b736c6432c93cab15144bbbfc5965ccc055`, tree `60bc7e5d763dc4c02fdf2edb4b263f3d1f9419f2`, with independently verified remote head. Third reviewed milestone pushed: `e321a200496f5af06f0e1deaec43fa0261955643`, tree `f91e8a0fee2b03301c739ba81782e94f2022488d`, with independently verified remote head. Subsequent work remains active.
- No pre-existing local checkout or uncommitted work was present. The selected GitHub connector resolved the repository. An exact shallow sparse checkout was reconstructed and its commit and all tree hashes verified. Unconsulted historical blobs remain unmaterialized; the full base tree is retained.

## Contract and exact authority

Authoritative source: marked block of `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`; identical statement in `docs/research/TARGET.md` and below. For each fixed `(d,s,lambda,Lambda)`, prove some positive uniform Euclidean Hölder exponent and finite constant for all stated classical solutions/kernels, or refute for one fixed tuple and every positive exponent. Preserve full tails, source bound, increment-even versus source–receiver distinction, true exits, actual law/profile identity and limit order.

## Checked results in this window

Exact sources, frozen blobs and matching written reviews: `research/2026-11-09-signed-current/SOURCE_INDEX.md` (forty-three records). CHECKED means the stated scoped written scrutiny, not formal verification.

OPRT/OPE supply the canonical ordinary posterior receiving trace and full squared/KL jump dissipation. SAP pays ordinary same-field copied-prior alignment with a reserved genuine source square. CPB pays full curvature and absolute classical transport/collision on the original approximations' own common laws before true exit.

HSA/EBT/EAE now give the complete exponential first-source occupation, its own birth/receiving trace and the exact copied source action with its favorable birth-refit square. IBR assigns one immutable spatial birth bit with an error stable under every common observation. RSE proves a positive Markov evolution in mean age: its total scale posterior energy is exactly terminal risk minus birth risk and is bounded by the original native budget.

ASR follows every genuine event of one fixed product-velocity source. One fixed spatial classifier has total source error and source-to-source conductance O(D), without an event-count multiplier. The common source chain keeps physical time, its first-source potential identity and the true last-source terminal face. This is an actual renewal statement, not an inserted reset chain.

FSS corrects the earlier frontier wording: STP/LAR already control the entire fixed pure-vertical Student collision contribution. Its unresolved term is the mixed spatial/velocity transport current. GFT gives fixed Gaussian tensor moments; BPF and GDT show why the displayed binary and density entropy telescopes do not close. MRA isolates the exact second-prior copy-variance action after mean-age differentiation. ECS confirms that a small uncopied source loss alone does not pay the copied action.

## Exact remaining obligations and active action

The target remains open at a spatial communication or complete signed-current estimate on the same actual law. The most concrete current objects are ASR's genuine source-chain conductance and MRA's untagged second-resolvent increment acting on the actual copy-variance field. A lower conductance bound or a signed bound with a paid fine face would be substantive closure; neither is proved. The fixed Student collision clock itself is no longer listed as missing.

The next actions are to test the actual source-gain commutator without differentiating the rough row, determine whether ASR repairs any earlier short-flight transfer loss, and retain genuine temporal Fisher/transport information beyond GDT's unit spatial debit. FPRC supplies the exact conditional rectangle closure if such a signed potential is obtained. Preserve all true cap/source faces, prior identities and fixed-tuple target quantifiers.

ARTIFACTS_AND_ACTUAL_WORKER_STATE: coefficient_potential derives the actual source-gain commutator and copied prior action; receiving_trace tests ASR against inherited short-flight transfer; native_regularization tests temporal Fisher information and changing physical segment scales. Root audits exact versions, pursues communication and publishes reviewed work.

NEXT_ACTION: Estimate the exact MRA second-prior copy-variance action using genuine source/transport structure, or prove a lower conductance estimate on ASR's actual source chain. Check whether a temporal signed gain repairs GDT; its positive-amplitude absorption alone does not close.

PARKED_FAILURES: unproved copied-resolvent commutation; automatic second-order bounded-rate remainder; absorbing the GDT unit spatial debit by exponent choice alone;  unpaid instantaneous rough-row potentials; replacing history hiding J by incoming revelation G; automatic second-order short-history cancellation; relative raw-curvature bounds for the localized positive current; dropping the adaptive regularizer's logarithmic clock; treating analytic colored receivers as physical sources; replacing same-time communication by time-erased or last-death-record overlap.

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
