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

Target v1 remains UNRESOLVED. The sixth milestone is described in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact checked proof/review bytes
are indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

BSH/SFR/SAC provide one actual outward law with bounded disjoint hinges,
zero true box receivers, original-bit fidelity, an exact positive bracket
reservoir, and strict full absolute paired-curvature drift. NFS now uses
that strict drift to prove a full d-dimensional stable fractional Gaussian
score reserve at every source sufficiently close to the cap. ECS gives an
explicit structural cap slack and constants for squares. Root's NFS review
and product_current's ECS review found no gap in their stated scopes.

The complete live current is still unproved. NFS keeps every low-amplitude
source contribution. LHM shows that such a contribution can be genuinely
negative at the fractional score scale even with zero paired curvature at
the senders and all marks included. FSC rules out the stronger instantaneous
quadratic reserve at cap sources. These are one-time diagnostics; actual
future evolution and the original near-bit initial law remain material.

MBH's same-bound row and terminal-martingale repair, BMA majority copies,
LMF Gaussian score moments, OEC conditional normalized-clock implication,
and the PAG/PBF counterchecks are also reviewed and indexed. Their law and
scope restrictions are explicit. PKC and the earlier exact receiving faces
remain valid. The local Aleksandrov source check and saved Riesz flux do
not replace the nonlocal target by a local finite-matrix equation.

Next executable work:
1. Prove or falsify a native whole-strip bound for NFS's complete low-source
   term, using actual conditional future evolution and the original bit.
2. Complete and audit the deterministic logarithmic covariance-clock
   implication from a FULL fractional score reserve, retaining the missing
   low-source premise and all receiving/copy terms.
3. Test an exact joint entropy/reservoir or future-gradient formulation;
   a posterior supremum, omitted threshold receiver, or raw 1/k coefficient
   is not a replacement for its normalized current.

Publication one: f7093103f522d668024c90de9cb2f4cfde015d07 (7,741 leaves).
Publication two: a0ca8df1d4628e91074a240526b6194ebd3a0ff4 (7,773 leaves).
Publication three: dfbacb57218779ae50c0bf31cece0d18e1303a93 (7,809 leaves).
Publication four: 06d644470fe15c36cc18c7804a4ddb34e77e7c57 (7,840 leaves).
Publication five: e9f7edc13787865f51b37dfd2151f1edf819f512 (7,864 leaves),
fully verified at 2026-11-18 00:33:31 UTC. Local HEAD/index match publication
five. Publication six is being prepared from that full tree while research
continues; no execution boundary has occurred.

Latest observed clock: 2026-11-18 01:01:41 UTC, elapsed 4:22:26.
Research remains ACTIVE. The fixed deadline 2026-11-18 04:39:15 UTC is
unchanged. Three actual workers continue on the native low-source gate,
fractional-current refinements and the conditional covariance clock.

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
