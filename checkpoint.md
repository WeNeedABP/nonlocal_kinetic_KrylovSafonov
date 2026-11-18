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

Target v1 remains UNRESOLVED. The eighth milestone is described in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact checked proof/review bytes
are indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

FIO/CTI now defeat a GENERIC instantaneous full-interval current for every
bounded positive even auxiliary row and fixed smooth convex coordinate
changes. LZR gives exact localized-risk true-sink/copy identities, while
LPC defeats that risk's generic instantaneous relative clock. None is a
full native near-bit history or an original-target counterexample.

NTE/EGE provide exact native compensator and full Euler-test entropy bounds.
SER/DCS retain the true stopped reservoir but continue the SAME physical
phase and original bit, giving one current covariance and the actual full
terminal Euler mass. The fixed-test linear PKC discount is retained.
Moving tests, the negative carrier and the signed dynamic current remain.

The finite-factor route now has two checked source repairs in every d and
sigma. CSP's concave binary test has a small density correction, a fixed-
floor monotone repair and an exact nonhomogeneous Euler defect. MOM uses
bounded high-moment mark factors; EWR uses logarithmic color gradients and
joint Gaussian-mixture entropy. Both pay the bulk, paired core and true
one-sided large tail with polynomial factor radius. Only c_h activates
whole shells; the latent vector b is fixed throughout the auxiliary flow.
The original process is unchanged. RQP's earlier crude precision feedback
is a certificate limitation, explicitly repaired by these sharper sources.

Next executable work:
1. Derive the COMPLETE finite-factor signed binary physical current and
   coefficient-potential boundaries. Unpolarized PEA inequalities cannot
   be subtracted. Keep the exact CSP Euler defect and tail direction.
2. Verify a fixed-k common-original-bit product law, axis-supported jumps,
   factor-radius scaling and stable-observation fine boundary. Polynomial
   factor costs alone do not establish the tensor current.
3. Continue the native signed-history route with the real near-bit initial
   law, true stopped reservoir values and common phase continuation. Keep
   the actual terminal-test clock and all negative post-stop carriers.

FLC28 v2 still gives the complete conditional logarithmic covariance
propagation and endpoint contradiction from a FULL fractional source-score
current and its exact integrating-factor payment. NFS/ECS alone supply
only the near-cap contribution, and the generic low term is not positive.

Publications one through six remain in their saved receipts. Publication
seven is bca4d5faf084bb3331c782f20faf97f1ce3eba21, tree
ce4de16ff71ff665d9d8b1afda859467454ac185. All 7,909 remote leaf paths were
verified at 2026-11-18 01:46:22 UTC; local HEAD/index match publication seven.
Publication eight is being prepared from that full tree while research
continues. No execution boundary has occurred.

Latest observed clock: 2026-11-18 02:21:28 UTC, elapsed 5:42:13.
Research remains ACTIVE. Fixed deadline: 2026-11-18 04:39:15 UTC.
Three actual workers continue alongside root on the finite-factor binary
current, its common-bit tensor interface and exact scoped stress tests.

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
