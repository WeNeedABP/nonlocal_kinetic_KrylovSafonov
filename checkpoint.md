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
- Current work is local and not yet committed/pushed.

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

See research/2026-11-17-evening-continuation/SOURCE_INDEX.md for the exact frozen
new proof and independent-review hashes. The first milestone is summarized in
README.md and docs/research/CURRENT_STATE.md. The full original target below
is unchanged. All historical proofs, notes and overwritten navigation bytes
remain preserved.

Established at written-review scope: CER28 continuous threshold exit geometry;
LLS28 same-law live-label source; NFI28 even near-bit interpolation; PBC28 exact
power/bilinear current and normalization obstruction; PPC28 actual pair/receiver
projection bounds and normalized covariance faces. WFD28 and OGQ28 also have scoped independent written reviews at their frozen
versions; neither supplies the complete missing current.

SGC27 still needs a positive-power native bound for its TRUE averaged small and
continuous posterior receiving debits. CER obtains only C Delta/delta. LLS/NFI
avoid a new hard gray kill but do not pay unbounded sublinear score gradients.
SFF27's fine face remains valid with its frozen exponent and SAME original prior.
WFD's aligned full-mark derivatives still need a common integrated current.
OGQ keeps the actual law and an explicit signed residual. PBC's determinant clock
and all original source/coarse/side covariance faces remain. PAV/PPC are projection
results, not a time-retaining joint density or Borel communication theorem.

Active tasks:
1. receiving_exit: weighted sublinear live-label source or the true SGC weighted
   transport/small-jump debit; preserve current true-exit and prior scopes.
2. product_current: audit the new reference-padding construction, then finite-label aligned current/covariance
   geometry or a rigorous signed-residual obstruction.
3. material_time: material-time projection/Fourier and normal-trace
   mechanisms without inventing a joint density from projection bounds.
4. Root: audit and preserve results; test same-law signed errors, finite-parameter
   geometry and the original common-field restriction. No complete candidate yet.

Repaired scope error: one-sided ground-law domination transfers positive-test
small-ball/negative-moment/Lp statements, but not TV/Besov translation regularity.
PPC v1 is preserved and v2 reviewed at its corrected bytes.

Current pending publication: first mathematical milestone, task-owned changes only.
No claim that the eight-hour window has elapsed. Keep the original deadline fixed.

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
