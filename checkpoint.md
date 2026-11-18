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

Target v1 remains UNRESOLVED. The tenth milestone is recorded in README.md,
SUMMARY.md and docs/research/CURRENT_STATE.md. Exact proof/review bytes are
indexed in research/2026-11-17-evening-continuation/SOURCE_INDEX.md.

Newest main result: BRC28 proves a full ORIGINAL rough-row entropy current,
using SKR28's precisely matched auxiliary stable kernel theorem. For
Shannon, partial_t E>=partial_h E-C B/h; CSP adds C delta M_r/h. This keeps
all actual marks, positive oblique entropy terms and the exact kinetic
commutator. The common-bit product has its explicit k loss. No finite
coefficient factorization is needed for this inequality.

The missing mathematical obligation is a quantitative native comparison
or cancellation of the integrated Brier/covariance loss against the coarse
entropy and BOTH physical-time faces. The exact BRC rectangle is written.
Finite width is not closure; an abstract E=h^a stress satisfies the weaker
inequality and has a vanishing fine face. No target conclusion is inferred.

IWI28 proves integrated Shannon width for KPF's original fixed common-bit
copies, plus the precise delta Z^2 CSP repair. Combined with SKR's relative
source this removes the crude extra Z multiplier and allows R_H squared
at most C_k Z(log Z)^C. HWI retains growing-horizon fidelity, moment-tail
and full physical-time weight costs. All classical errors are removed
first at fixed alpha and on the complete predeclared finite-floor family.

WRD/WMT transfer exact wide-row continuous and large-drop ratios through
smooth same-row majority. PTH pays the entire continuous pivotal history
under the ORIGINAL terminal Euler experiment, retaining its actual PKC
discount and outer-power loss. Its full/alive mixed-population calibration
shows why an exponentially small alive fine face cannot be substituted.
MNR retains true jump-event weights. The block-axis non-creeping premise
is still separate for sigma>=1 when a continuous level trace is used.

NAC/NDS/SHC and PCS provide checked, precisely scoped short-step and
copy-clock diagnostics. CCK's centered reference retains its effective
ellipticity and signed-potential gates. ESD and SMC remain valid auxiliary
results. Earlier FLC remains CONDITIONAL, and OCC's true terminal phase
overlap lower bound remains open. No generic phase absolute continuity
or complete current follows from the earlier partial reserves.

Next executable actions:
1. Use the actual native history in the exact BRC rectangle to pay its
   Brier/covariance loss, rather than only bound that loss finitely.
2. Derive a native marked-receiver or signed-reservoir estimate with the
   actual full terminal Euler mass and any genuine change-of-population
   term retained; PTH alone pays only the continuous original experiment.
3. Test whether a quantitatively specified wide-row near-flat mechanism
   yields communication; changing a zero-curvature selector convention
   alone has not established any fast-reset effect.

Latest verified publication is 3d384a1920eb7bb7de18fa04907f59b8ba454ece,
tree 84748391ac501c6bb5a1051f3cfcec51ca6c3596. All 7,974 leaf paths were
verified at 2026-11-18 03:01:41 UTC, and local HEAD/index match it.
Publication ten is being prepared from the complete tree while research
continues. No execution boundary has occurred.

Latest observed clock: 2026-11-18 03:31:39 UTC, elapsed 6:52:24.
Research remains ACTIVE. Fixed deadline: 2026-11-18 04:39:15 UTC.
Three actual workers continue alongside root.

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
