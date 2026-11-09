# Research checkpoint — active window, 9 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; substantive research ACTIVE.

## Repository and execution

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; local root `/workspace/scratch/4ff4aeab7446/nonlocal_kin_krylov`; branch `main`, upstream `origin/main`.
- Start commit: `1301b54e249300db80a89fd724669595831cf708`; exact full base tree `0151ed51dcd6dd09596a752114799d9d2747723f`.
- NEW authorized budget: eight hours; the explicit PROJECT_WINDOW_BUDGET governs repeated four-hour prose.
- Observed start: **2026-11-09 08:23:21 UTC** (09:23:21 Europe/Zurich).
- Fixed deadline: **2026-11-09 16:23:21 UTC** (17:23:21 Europe/Zurich). Preserve it across resumptions of this run.
- Latest observed timing check: **10:12:51 UTC**, elapsed **1 hour 49 minutes 30 seconds**. This is an active milestone, not an execution boundary.
- Actual mode: interactive tools, observed clock and three independent workers. No background work after a response is implied.
- GIT_SYNC: ordinary task-owned commits/non-force pushes expressly authorized. First reviewed milestone pushed successfully to `main`: `f3616aa42964b1ed74436d29e07237a22b38598b`, tree `12b556dcd7b8dd0e6af414fc29252e4129a7b41b`; remote head independently reread. Second reviewed milestone is being prepared; no second push is asserted by this pre-publication snapshot.
- No pre-existing local checkout or uncommitted work was present. The selected GitHub connector resolved the repository. An exact shallow sparse checkout was reconstructed and its commit and all tree hashes verified. Unconsulted historical blobs remain unmaterialized; the full base tree is retained.

## Contract and exact authority

Authoritative source: marked block of `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`; identical statement in `docs/research/TARGET.md` and below. For each fixed `(d,s,lambda,Lambda)`, prove some positive uniform Euclidean Hölder exponent and finite constant for all stated classical solutions/kernels, or refute for one fixed tuple and every positive exponent. Preserve full tails, source bound, increment-even versus source–receiver distinction, true exits, actual law/profile identity and limit order.

## Checked results in this window

Exact sources, frozen blobs and matching written reviews: `research/2026-11-09-signed-current/SOURCE_INDEX.md` (twenty-three records). CHECKED means the stated scoped written scrutiny, not formal verification.

The canonical ordinary posterior now has an actual receiving trace and full squared/KL jump dissipation (OPRT/OPE), plus stopping-time, backward-window and continuous-clock versions (OPS/BWS/CPR). SAP pays the ordinary same-field change of receiving prior using a reserved genuine source square and physical information loss. CBL puts exactly this field into the complete copied-risk ledger, retaining its information measure and all true faces.

CPB reconstructs the original classical approximations on their own common folded laws. Their full curvature, absolute transport and collision budgets are O(alpha)+o_j before true exit; the continuous ancient limit is never assigned an unproved derivative. FPC gives an actual balanced product-velocity source cohort with a paid native ledger. Its product score is established at birth, not at later ages.

NRH/NPG/CPR give relative-height exponential clocks, true power-transform killing and a last-record posterior bound. AFR supplies a weighted coefficient action but retains its logarithmic copy-scale cost. CFC's shrinking-core compactness remains open. LHV is a local endpoint refinement of credited older moment estimates.

Additional checked tools: SMC's integrable genuinely small-mark current; CSM's selected information clock; GCR's constant receiving core at genuine copy scale; BWS's backward-window label shift. Their exact mark, prior and time restrictions are retained in the sources.

## Exact remaining obligations and active action

The remaining main obligation is a signed bound for the coefficient-dependent copied collision current, with its extra hidden receiver tilt, mark diagonal and complete time/observation changes. Ordinary source-prior refit is now paid in SAP's precise budget; arbitrary coefficient-weighted refit is not. Frozen raw-curvature bounds fail (FRC/AFR), and a complete short-history calculation leaves the original first-order current (SCF).

The current concrete action is a reflected kinetic copy started with fixed coarse velocity noise, together with the same-path Galilean transport identity and CPB's actual transport payment. Its exact PDE and fine-face source payment are under investigation; pure vertical scores may still retain the critical 1/tau factor. In parallel, test propagation of FPC's birth score under the full actual dynamics. No closing potential, unrestricted theorem or admissible counterexample is claimed.

ARTIFACTS_AND_ACTUAL_WORKER_STATE: coefficient_potential works on the actual first product-source cohort and same-path Galilean transport; receiving_trace writes the fixed-initial-velocity copy's complete source-paid fine-face ledger; native_regularization tests its score geometry and CPB transport conversion. Root audits exact versions, pursues signed current mechanisms, and maintains navigation/publication.

NEXT_ACTION: Derive and test the complete signed current for `k_tau=g_tau*(D_-tau)#r_H`, with H fixed, on the SAME physical law. Its fine observation tends to the genuine vertical source. Retain the distinction between D_-tau smoothing and D0 collisions; the projection v+x/tau cancels the coarse noise. Test whether actual transport payment or product-source score propagation pays the remaining term.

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
