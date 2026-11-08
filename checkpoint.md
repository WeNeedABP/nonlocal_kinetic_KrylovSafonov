# Research checkpoint — active continuation, 8 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; substantive continuation active.

## Execution and repository

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; working branch `main`, upstream `origin/main`.
- Starting main commit: `4d6aecb025493e2acb992fe41969cd16aabb9b44`; exact base tree `10a1bec72e81034963468a24fef3cd3b69771836`.
- NEW authorized budget: eight hours. The explicit `PROJECT_WINDOW_BUDGET: 8 hours` controls the launch's repeated four-hour prose.
- Observed start: **2026-11-08 22:06:28 UTC** (23:06:28 Europe/Zurich).
- Fixed deadline: **2026-11-09 06:06:28 UTC** (07:06:28 Europe/Zurich). Preserve this deadline across resumptions of this run.
- Mode: actual interactive tool execution with independent workers and an observed clock. No background continuation after a response is implied.
- Git synchronization: ordinary task-owned commits and non-force pushes authorized. Git CLI cloning lacked authentication; the selected GitHub connector can read and write. An exact shallow sparse local checkout was reconstructed from the authorized Git objects, retaining the entire base tree. Historical blobs not consulted are intentionally unmaterialized. Publication will use the full remote base tree and compare the expected head.
- No pre-existing local research changes were present. Existing remote recovery branches and all historical source versions remain intact.

## Exact mathematical contract and source

Authoritative source: the complete marked block in `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`, also copied unchanged in `docs/research/TARGET.md` and below.

For every fixed `(d,s,lambda,Lambda)`, establish a positive Euclidean interior Hölder exponent and finite constant uniform over all stated classical solutions and increment-even measurable kernels, or refute this for one fixed tuple and every positive exponent. Increment evenness is not source–receiver symmetry. Preserve all receiving tails, the original bounded source, actual classical hypotheses, true exit values, law/profile identity and limiting order.

## Recovered state and active mathematical actions

The exact recovered frontier through `b84ef4c` is preserved in `research/2026-11-05-native-overlap/` and documented in `docs/research/CURRENT_STATE.md`. The initial handoff and maintained navigation bytes are archived in this window's `inherited/` directory. `README.md` remains the established repository overview.

1. **Scalar endpoint regularity:** SOF gives actual ordered individual-color families with a common positive-probability outward range. Prove absolute continuity, or an adequate coverage and null-image property, for their retained limiting parameter maps. Scalar only; the all-dimensional gate remains separate.
2. **Actual cohort communication:** QOC pays own-phase deficit at bounded ages and common spatial-decoder fidelity at every fixed positive age. Derive a communication identity for the same actual laws without the unpaid short-age carrier or incompatible ballistic source/noise cost.
3. **Current-color trace:** NTR pays ordinary physical-flight variation, but reselection retains only a time-weighted switch count. Derive a source-sensitive continuous-time trace rather than imposing an unsupported relation between native exponent and mesh.
4. **Root supporting work:** test how the original off-contact source enters spatial propagation; inspect the full signed Gibbs debit and look for a source-based replacement for uncontrolled endpoint geometry.

The saved PWS calibration shows that full receiving fibers, finite path budgets and exponential finite-level separation alone permit a wall; its off-contact source violates the native bound. This is a method obstruction, not a target counterexample. Existing source/trace restrictions are retained.

## Reviewed progress in this active window

Six scoped auxiliary sources now have version-specific independent written audits; their exact hashes are in [SOURCE_INDEX](research/2026-11-08-endpoint-communication/SOURCE_INDEX.md).

- **SCJ:** an actual scalar proximal endpoint fan can develop a jump despite global finiteness, a bounded upper original source, full receiving curvature and bounded center response. The negative source is unbounded, so this is not a native pair or target counterexample.
- **SDO:** sufficiently small paired singular Stieltjes image defects on the actual SOF range event give a nonzero common occupation component. The quantitative native defect bound remains open; full endpoint absolute continuity is stronger than needed.
- **ICC:** in every dimension, positive receiving curvature controls compression of two same-fiber winners for sigma>=1. This is inverse-response information, not an expansion or endpoint regularity theorem.
- **ESH:** a small exponential tilt of actual finite source counts is absorbed by the own-field curvature budget. Finite source genealogies and exact QOC age bounds survive. Communication remains open.
- **CT/IC:** smooth branch reselection has a local-time trace; a common-state two-envelope ledger retains an indispensable signed cross-transport debit. Its proposed instantaneous absolute payment fails on actual small-source shrinking strips. Fixed-block payment is open.

## Workers and current actions

Active workers: /root/scalar_endpoint, /root/cohort_communication, /root/reselection_trace. Root owns shared navigation and publication. All work remains in research/2026-11-08-endpoint-communication/; historical sources are unchanged.

NEXT_ACTION: derive a bound on SDO's actual expected singular image defect using the paired LOWER source consequence and full receiving curvature; test this against SCJ rather than relying on one-profile path moments.

PARALLEL_ACTIONS: communicate the same actual fixed-positive-age cohorts after ESH; pay the signed common-flight cross-transport term over a fixed native block. The trace worker is developing a locally optimized common-flight pressure criterion; it remains a separate candidate until independently audited.

ALTERNATIVE_ACTION: retain the complete signed collision, mixed covariance and height-level flux in GSE/GLC. Avoid repeating the failed absolute natural-scale coefficient telescope or generic normal-current trace inference.

## Publication and timing checkpoint

Milestone preparation observed at 2026-11-08 22:36:06 UTC, 29 minutes 38 seconds after the fixed start. The research window remains ACTIVE; no boundary has been reached. Reviewed milestone files and updated navigation are being prepared for an ordinary non-force commit to main. No commit/push is claimed by this text before its publication receipt. The exact starting navigation is preserved in this window's inherited/ directory.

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
