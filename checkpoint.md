# Research checkpoint — 19 November 2026 morning continuation

## State and exact contract

**OPEN; active research.** The complete authoritative problem is the marked block in `launch_message.txt` (Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`), also preserved in `docs/research/TARGET.md` and verbatim below. Prove, for every fixed `(d,s,lambda,Lambda)`, the stated uniform interior **Euclidean** Hölder estimate; a refutation must defeat **every** positive exponent at one fixed tuple. Keep increment evenness distinct from source–receiver symmetry, all velocity tails, and the actual bounded classical-solution hypotheses.

## Fixed execution window and repository state

- Authorized new budget: **7 hours**, controlling the launch's residual four-hour wording.
- Observed start: **2026-11-19 06:15:45 UTC** (07:15:45 Europe/Zurich).
- Fixed deadline: **2026-11-19 13:15:45 UTC** (14:15:45 Europe/Zurich).
- AUTO; genuine foreground execution with clock observations. No background continuation is claimed.
- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`.
- Recovered latest branch: `research/2026-11-18-late-continuation`, head `58482afd6e5d44c392ac7366aed5ec78f7a97da8`, full tree `84c467a674d5ffe2014784cf2a64edc7deee4da8`.
- New task branch: `research/2026-11-19-morning-continuation`, created from that exact head through the GitHub connector. GIT_SYNC: COMMIT_AND_PUSH, ordinary non-force updates only.
- Workspace initially contained no working checkout or user edits. Direct Git clone lacked credentials. An exact shallow local Git commit and all complete base tree objects were reconstructed and hash-verified from the connector, with selectively materialized blobs and absent files marked skip-worktree. Commits preserve every unmaterialized file. The configured upstream is origin/research/2026-11-19-morning-continuation.
- Prior checkpoint/overview preserved in this window's `inherited/`; historical research notes remain unchanged. `README.md` is the established concise overview.

## Recovered frontier and supporting sources

The prior window's [source index](research/2026-11-18-late-continuation/SOURCE_INDEX.md) and [checkpoint](research/2026-11-19-morning-continuation/inherited/checkpoint.md) retain all exact hypotheses and proof/audit links. Unrestricted intermediate orders remain open. Existing full-class small-order, near-local, and small-contrast ranges are inherited results, not newly re-proved by this orientation.

The immediate chain is RAP/LAP (actual nonsmooth compatible full stable envelope laws), CCB/CCR (caps retaining original receiving reserves), UFP/CCF (common two-field row and conditional color retention). CCF pays flips by ORIGINAL curvature; capped far receiver values cannot inherit uncapped lower bounds. These do not yet give positive simultaneous receiving mass.

PES31/CRV31 provide a true periodic Shannon current with paid common material tests, fine/coarse faces, tails, literal exits and optional nonlinear native reserves. The exact signed actual-history gates PES15/CRV11 remain OPEN. PRM/PRD/CCR retain the physical receiving-time lag and the distinction between bounded-velocity raw decoders and matched high-speed receivers. Source/audit inspection precedes reliance.

## First substantive milestone — 06:31:53 UTC

The exact target remains OPEN. [Current proof/audit index](research/2026-11-19-morning-continuation/SOURCE_INDEX.md).

- **UGL32/NUI32, independently reviewed:** actual uncapped common-envelope source law for the native subcritical-growth deficits. It retains one original-row margin, full original/contact curvature, literal exit values and their vanishing expectation. Fixed-metric constant-accuracy retention uses the unit sharp modulus and does not establish a quantitative common component.
- **SRS32, root reviewed:** receiver-born actual continuations synchronize paired records at a common physical time, with full source and true-exit costs. The explicit log-distance/height success criterion remains conditional.
- **SLO32/ESA32/CPE32, independently or root reviewed:** exact changed stable-observer order/telescopes and fixed-field local canonical-path estimates. Extra physical jump directions, mark-diagonal alignment and real mark-entry faces remain unpaid.
- **RPI32 and ARH32:** written candidates currently under review; no status upgrade is inferred from authors' completion.

The next specific source-law experiment changes the selector tolerance from min(|w|^2,1) to min(|w|^kappa,1), with sigma<kappa<min(2,1+sigma), and checks whether the resulting spatial mark modulus supplies a paid regularity/communication interface. Existing upper-core and logarithmic-gap ideas are credited to their historical sources, not relabeled as new.

## Active work and worker responsibilities

- Root: actual-history entropy/source comparison, cross-route synthesis, audit and preservation.
- `native_law`: instantiate capped common-union laws on the exact original native fields, checking entrance height, full original reserve, safe contacts, true exits and parameter order.
- `receiving`: pay the real first-record receiving-time/material transfer on an actual law.
- `alternative`: independent transport/renormalization or other changed mechanism, respecting prior obstructions.

New proofs, attempts, audits and material computations belong to `research/2026-11-19-morning-continuation/`. No new mathematical claim is established merely by this checkpoint.

## Next executable action

Complete the native capped common-law instantiation and test whether its single state-dependent row permits a rigorously paid spatial-label transport or receiving comparison. In parallel derive a history estimate for PES15/CRV11 using the exact original curvature compensator. Reject any argument that substitutes an off-law bridge, a frozen sign, or a changed posterior without paying the interface.

## Exact target (verbatim)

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
