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

Target v1 remains UNRESOLVED. The seventh milestone is described in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact checked proof/review bytes
are indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

FLC28 v2 completes the conditional logarithmic kinetic covariance clock and
endpoint contradiction from a FULL fractional source-score current, with its
exact integrating-factor payment condition. NFS/ECS provide only near-cap
power-channel reserve. Their low-source term remains an actual obligation.

SBR28 puts the barrier inside a new shifted-field selector and pays it using
the ORIGINAL comparison bounds. At fixed alpha its arbitrary finite auxiliary
rates preserve initial O(alpha) error, bounded submartingales and the exact
reservoir. No old-law raw fold/work estimate is imported.

IKT/OIC prove full interval KKT identities and a COMPLETE two-source fractional
reserve, including arbitrary priors and true dominant-source kink slopes.
RLC proves a threshold-layer identity and an additive-law Bayes monotonicity
theorem; the hidden-state-independent increment is essential. Its transfer of
FLC to the interval observable remains conditional on the general current.

THI28 has now been independently checked: three heights on the fixed SBR
qlo-at-zero selector can have polynomial negative full-stable current and
exponentially small risk. This blocks an instantaneous generalization on that
selector. It does not construct a full native strip, defeat every auxiliary
row, or refute the original target. The full interval optimizer is distinct
from the LHM/ZLC powered-coordinate examples.

Next executable work:
1. Check the actual general KKT/material current under a genuinely output-
   selected auxiliary row; include all marks and common field receivers.
2. If the generic instantaneous route fails, use the true near-bit initial
   law, native future lifetime and exact positive reservoir in a signed
   integrated payment. The FLC integrating factor cannot be dropped.
3. Test a localized positive-part entropy minus native reservoir, with its
   real physical, copy, corner and threshold-receiver terms all included.

Publications one through five remain in their saved receipts. Publication
six is fc7bb303bc91a0dcfdc958567b7d0549001d17c7, tree
11ac5af4634cb76919053aed7683db8246a5e196. All 7,889 remote leaf paths were
verified at 2026-11-18 01:10:09 UTC; local HEAD/index match that publication.
Publication seven is being prepared from that full tree while research
continues. No execution boundary has occurred.

Latest observed clock: 2026-11-18 01:37:35 UTC, elapsed 4:58:20.
Research remains ACTIVE. Fixed deadline: 2026-11-18 04:39:15 UTC.
Three actual workers continue alongside root on the outstanding native
current, its sharp multilevel counterchecks and possible signed repairs.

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
