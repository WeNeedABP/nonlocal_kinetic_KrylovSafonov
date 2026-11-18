# Research checkpoint — 17 November 2026 evening continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; NEW eight-hour window ACTIVE.
No complete proof or fixed-tuple counterexample has been established.

## Execution and repository

- NEW observed start: **2026-11-17 20:39:15 UTC** (21:39:15 Europe/Zurich).
- Fixed deadline: **2026-11-18 04:39:15 UTC** (05:39:15 Europe/Zurich).
- Explicit PROJECT_WINDOW_BUDGET: 8 hours; this replaces stale four-hour prose
  in the continuation launch and the expired earlier window. Preserve this
  exact deadline across resumptions of THIS run.
- Execution: actual tools and three parallel research workers are available.
  Elapsed wall time is recorded by clock observations; no claim of activity
  during an unobserved interruption is made.
- Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
  The continuation's spelling kinetic_krzlovSafonov resolves to the sole matching
  connected repository and its saved original launch.
- Local root: /workspace/scratch/302729d80ba0/kinetic_research.
- Branch/upstream: main / origin/main. GIT_SYNC: COMMIT_AND_PUSH, authorized.
- Starting head: d7bd35af4fbbcb4838ac3df154d4f704932eb533.
  Full starting tree: 31689a0e1d032fa10be7c67a45d28a676a0bdf10, 7,713 leaf paths.
- The exact latest commit and all tree objects were reconstructed from the
  GitHub connector. Only needed blobs are materialized. Initial index/tree
  matched the complete remote tree and working status was clean.
  Preserve skipped paths and use git write-tree --missing-ok. Publish through
  the connector using the FULL base tree, expected-head check and non-force update.
- Prior checkpoint and maintained navigation are preserved byte-exact in
  research/2026-11-17-evening-continuation/inherited/.
- First mathematical milestone pushed as f7093103f522d668024c90de9cb2f4cfde015d07.
  Full tree verified at 2026-11-17 21:30:21 UTC: all 7741 leaf paths,
  modes, types and hashes match. Local HEAD/index synchronized.
  Newer notes and this receipt remain task-owned pending work until the next publication.

## Mathematical contract and exact authority

Authority: launch_message.txt, blob 524f80602f92cc3a7529e4dff5a6d3a849de0c50;
exact target copy docs/research/TARGET.md, blob 7cec0ec9965a2ec783f4c80b2af915ee29632f24.
The complete marked target is retained verbatim below.

For EACH fixed (d,s,lambda,Lambda), prove that SOME alpha in (0,1) and
finite C work for EVERY admissible kernel and bounded classical solution.
A refutation must fix ONE such tuple and defeat EVERY alpha and C.
Keep the Euclidean norm, full receiving tails, increment evenness (not
source–receiver symmetry), actual classical scope, paired PV, true exit
values, law/profile identity, structural constant dependencies and limiting order.

## Current evidence and next executable research

Target v1 remains UNRESOLVED. The fifth milestone is described in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact checked proof/review bytes
are indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

The active native construction is BSH28 v1 on the explicitly new OHR/SFR row.
Its deterministic inside-shift and kinetic cutoff give two exactly bounded
disjoint submartingales a0,a1, zero true box receiving values, and the exact
positive reservoir J=delta^2-a0^2-a1^2. The reservoir pays both full jump
brackets and has initial expectation O(alpha delta). Original-bit fidelity is
proved on this actual new law. SFR retains a global smooth-fold/flip ledger
under one compatible row. No old-law native estimate is silently transferred.

PKC28 v2's complete frozen-label Gaussian clock and the checked RHI/BLC/HGC
raw interval route remain valid. SGS28 gives exact Gaussian compensation;
UHB28, CHM28 and POR28 give uniform hinge brackets, compensator moments and
the actual future-count primitive. The combined live-current obligation has
NOT been discharged. Absolute bracket payment followed by Gronwall is too weak.

TCQ28's exact quadratic obstruction and OBC28's fully output-integrated
finite-mark tests rule out specific algebraic shortcuts. They do not refute a
full stable/native time-strip current or the authoritative target. SAC strict
curvature and BMA majority refinements are being independently reviewed.

Next executable work:
1. Weighted future-buffer estimate on the bounded actual hinges, using
   Q^(p-1) S<=S^p when S<=Q, instead of taking beta_max. Retain original
   source weights, time buffers and the one actual law.
2. Full-mark bounded-amplitude comparison: the finite-mark bad receivers need
   a shrinking cap buffer. Determine whether all remaining marks and strict
   native curvature pay the total signed current.
3. Three-channel observed reservoir potential, with its negative first
   variation and all covariance/interface terms calculated explicitly.

Publication one: f7093103f522d668024c90de9cb2f4cfde015d07 (7,741 leaf paths).
Publication two: a0ca8df1d4628e91074a240526b6194ebd3a0ff4 (7,773 leaf paths).
Publication three: dfbacb57218779ae50c0bf31cece0d18e1303a93 (7,809 leaf paths).
Publication four: 06d644470fe15c36cc18c7804a4ddb34e77e7c57 (7,840 leaf paths),
all verified at 2026-11-17 23:51:31 UTC. Local HEAD/index match publication
four. Publication five is being prepared from that full tree while work continues.

Latest observed clock: 2026-11-18 00:21:31 UTC, elapsed 3:42:16.
Research remains ACTIVE. This is not an execution boundary or final handoff.
The fixed 2026-11-18 04:39:15 UTC deadline is unchanged.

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
