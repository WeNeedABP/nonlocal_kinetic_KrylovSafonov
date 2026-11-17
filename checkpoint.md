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

Target v1 remains UNRESOLVED. The fourth milestone is described in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact checked proof and review
bytes are indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

PKC28 v2 proves a complete frozen-label full-stable Gaussian clock with explicit
kinetic covariance and exponent Cp. RHI28 v1 gives a native expanded raw interval
risk, favorable same-output hinge drift, arbitrary polynomial-log fine rate and
true receiver bounds. BLC28 v1 removes the optional own-gray stop: use the same
live raw field until only its true box exit, keeping all direct endpoint jumps
and the original immutable bit. Central complete arrivals are nonnegative.

DFB28 v2 supplies a positive timed raw-fold barrier with nonpositive combined
drift. TCB28 gives an exact clock-compatible subtraction and once-available
native reserves. NCT28 proves native counted/signed traces; stronger future-time
estimates are active. LHC28 proves a scoped coarse Gaussian flattening lemma.
Earlier GFC/RBD/DFG, GMC/MSC/ASC and all supporting arguments are preserved.

The exact remaining gate is HGC11, with BLC's box-only refinement: the weighted
combined signed tail mixed current must have vanishing negative total after
adding only the legitimate native/convex reserves. It is NOT proved by the
frozen clock, same-output drift, a generic mass estimate, or a pointwise A_W
bound. Isolated fast odd profiles only diagnose that last shortcut; they are
not native full-time or target counterexamples.

Next executable work:
1. Full optimized interval-decision algebra on the actual row, including the
   q-weighted centering defect and positive joint convexity remainder.
2. Actual future-time/annular primitive using native near-bit errors, the
   positive capped fold and all original prelimit source/receiver terms.
3. If using a covariance auxiliary current, control its actual matrix flow,
   partially fine sides and weights. A coarse amplitude-band estimate alone
   is insufficient; generic full phase AC remains unavailable.

Publication one: f7093103f522d668024c90de9cb2f4cfde015d07, all 7,741 leaf paths
verified. Publication two: a0ca8df1d4628e91074a240526b6194ebd3a0ff4, all 7,773
leaf paths verified. Publication three: dfbacb57218779ae50c0bf31cece0d18e1303a93,
all 7,809 leaf paths verified at 2026-11-17 23:06:05 UTC. Local HEAD/index are
synchronized to publication three. Publication four is being prepared from
that complete tree while mathematical work continues.

Latest observed clock: 2026-11-17 23:36:11 UTC, elapsed 2:56:56.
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
