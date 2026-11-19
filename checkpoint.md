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

## Current checked milestone — 06:56:27 UTC

The exact unrestricted target remains **OPEN**. The [current source index](research/2026-11-19-morning-continuation/SOURCE_INDEX.md) records frozen proof/audit hashes and precise scopes. First task-owned milestone is committed and pushed at `446543bcb6354174c146dfc019d0da96862bab13`; local HEAD matches that exact remote object. Subsequent notes below are being preserved in the next ordinary milestone. No historical supporting file has been modified.

- **UGL32/NUI32:** actual uncapped native common-envelope law, one original-row margin, full contact/receiving reserves and vanishing literal exits. Fixed-metric retention is constant-accuracy only; its error has not been beaten by a proved common-mass lower bound.
- **SRS32/ARH32:** genuine common-time receiver continuations and their exact height-versus-log-distance criterion. An actual stable source family shows that polynomial rare-receiver height costs can be sharp. This calibration is not complementary native data.
- **HAT32/HTK32:** a powered triangular stable observer simultaneously has sharp horizon/amplitude convolution order, a fixed-feature logarithmic telescope, and complete payment of its auxiliary directions by physical transport. Global relative derivatives and full-tail score bounds are proved. Its altered fine scaling and inverse-amplitude cost remain explicit.
- **GCE32/RPI32:** global Hilbert coefficient coercivity and reverse-score inequalities, plus full-tail two-endpoint paths without prior moderation for a fixed feature. The old bounded-factor theorem is credited and is not newly claimed.
- **MEB32/SDC32:** one fixed admissible row and fixed Euclidean prior exhibit genuine nonsummability of mark-entry and actual same-mark scalar coefficient energies. These are method calibrations, not target counterexamples.
- **FSR32/SDO32:** the fractional selector preserves the complete source reserve, has a precise weighted spatial modulus at every order, finite full Hellinger action below sigma=2/3 after a height cutoff, and a critical square-Dini occupation bound below sigma=1. Comparison constants depend on the sharp metric. No unrestricted theorem range follows.
- **NBC32:** live native bracket, drift/BV and receiving terms in the Brier current are paid with no observer-scale loss. The signed covariance over physical history remains the exact unpaid term.

Each bullet has a complete written argument and an independent review at the exact source version indexed above. SLO/ESA/CPE and the prior source/entropy reductions remain available with their stated scopes.

## Actual remaining mathematical obligations

1. Prove a source-sensitive lower bound for the signed covariance integrated over the same actual native physical history, retaining the original row, priors, fine/coarse faces, and true exits. HAT changes the observer but does not supply this sign.
2. Alternatively, prove common positive receiving mass or an occupation-dominated common-time crossing comparison that beats the metric-dependent NUI retention error. Synchronization alone still pays the real rare-height cost.
3. A refutation would require actual bounded classical solutions at one fixed structural tuple defeating every exponent. None of the singular occupation, frozen-current, or feature-summation calibrations provides that family.

## Active work and next executable actions

- Root: apply the exact powered-triangle scale/transport identities to the signed native-history current; reconcile coefficient and receiving alternatives; preserve milestones.
- `native_law`: exploit the actual native source and selector structure; currently checking a specific external characteristic-function theorem against an elementary periodic coefficient example before any import.
- `receiving`: test common-time crossing with actual occupation domination, respecting the archived singular-trace obstructions; independent audits.
- `alternative`: classify the unavoidable amplitude/order tradeoff for transport-paid observers, and audit restricted selector/entropy interfaces.

The fixed 7-hour deadline above survives every resumption. At this observation about **40 minutes 42 seconds** have elapsed; the run is continuing, not ending at this checkpoint. New work belongs to `research/2026-11-19-morning-continuation/`. Do not turn an old unsuccessful trace, generic coefficient envelope, or off-law bridge into a proof by renaming it.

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
