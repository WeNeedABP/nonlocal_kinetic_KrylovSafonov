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

Target v1 remains UNRESOLVED. The ninth milestone is described in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact checked proof/review bytes
are indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

PCE/CAC now give a positive-channel observed approximation and exact current
split. Both whole-shell masks change only c_h; the latent vector b is fixed.
Core, cell and true one-sided tail errors vanish with polynomial factor
radius. The shared Euler defect is paid with a smaller polynomial density
exponent and no channel-rank multiplier. The leading signed current is
(r/2) sum_j integral delta_w Z_delta times delta_w(P C_j), with
Z_delta=(P1^delta-P0^delta)/delta and C_j=u(1-u)(A1,j-A0,j).
Its full signed payment is still missing, as are any omitted kinetic/copy/
time faces. Unpolarized PEA inequalities cannot be subtracted.

KPF checks the one-original-bit fixed-copy law, true axis-supported marks,
R_H,k squared=k R_H squared, and polynomial stable fine boundaries. CCG's
full Cauchy example rules out a copy-count independent coarse current.
CSE/PSO/SCB/SCG retain precise local all-gradient potential obstructions;
they are not general signed-integral or native-history impossibility
theorems. RRC retains the exact reference score and coarse dilation.

OCC checks optional native phase-approach capacity and actual conditional
terminal common-submeasure bounds. At a true position crossing the native
deficits are already paid. Full phase overlap or vertical invariance on
that crossing law remains unproved. Fixed-terminal couplings need only
the actual marginals; a newly chosen random meeting time needs an admitted
joint filtration. SBE's combined first-variation audit is now complete.

The earlier BSH/SAC/SBR native laws and exact reservoirs, NTE/EGE terminal
entropy, DCS continued-phase interface, MOM/EWR all-dimensional source
repairs, and FLC CONDITIONAL fractional-current closure remain valid at
their written scopes. No full native current is inferred from NFS's
near-cap part, and no generic phase absolute continuity is available.

Next executable actions:
1. Pay the exact CAC covariance sum using actual native time history, or
   a signed spatially integrated potential with all reference/copy faces.
2. Test actual fixed-terminal phase overlap from equal positions and
   differing velocities; preserve full rows and true reset/exit laws.
3. Check a spatial-only moment/entropy identity as a separate alternative,
   retaining stable moment limitations and finite-activity countertests.

Publication eight is afdc7d99461cb236e67ed665a764ad1fbfe3d272, tree
1bdc5810f8ddf1842a11ded4a3a9f9cde400fd9b. All 7,946 remote leaf paths
were verified at 2026-11-18 02:29:44 UTC; local HEAD/index match it.
Publication nine is being prepared from that full tree while research
continues. No execution boundary has occurred.

Latest observed clock: 2026-11-18 02:54:50 UTC, elapsed 6:15:35.
Research remains ACTIVE. Fixed deadline: 2026-11-18 04:39:15 UTC.
Three actual workers continue alongside root. The later primary-source
scope recheck is saved and supplies no theorem covering the exact target.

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
