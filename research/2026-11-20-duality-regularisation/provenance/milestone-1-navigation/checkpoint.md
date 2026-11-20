# Research checkpoint — duality and kinetic regularisation, 20 November 2026

**OPEN_TARGET; ACTIVE_WINDOW.** This is a newly authorized continuation, not a renewal of an old deadline.

## Execution and repository

- Observed start: **2026-11-20 05:42:21 UTC** (06:42:21 Europe/Zurich).
- Fixed deadline: **2026-11-20 12:42:21 UTC** (13:42:21 Europe/Zurich).
- Budget: seven hours, following the explicit PROJECT_WINDOW_BUDGET and new-window authorization in the current launch. The launch's generic four-hour wording is superseded by its explicit seven-hour setting.
- Repository: lukasniebel/nonlocal_kinetic_KrylovSafonov.
- Initial main: 67f603ab7a78ef6122432a831a8f25b6057f6be6; complete base tree be3f7c53c4d25c1fa65d81a65257d4cba35382ad.
- Working branch: research/2026-11-20-duality-regularisation, created at that main head through the authenticated GitHub connector.
- Local root: /workspace/scratch/48212c33f541/nonlocal_kinetic_KrylovSafonov; selective exact-file materialization. Direct Git clone lacked command-line authentication; this is not a full checkout. No pre-existing local work was present. Complete remote base tree is retained for non-force connector publication. GIT_SYNC: COMMIT_AND_PUSH.
- Initial complete remote inventory: 9,917 tree entries, untruncated. Prior root README, SUMMARY and checkpoint are preserved byte-for-byte in this window's provenance before replacement.
- Active independent workers: duality_bridge, kinetic_mollification, native_challenge. Root alone maintains this checkpoint and publishes.

## Exact target and contract

Authority: docs/research/TARGET.md (7cec0ec9965a2ec783f4c80b2af915ee29632f24), copied from the marked block in launch_message.txt (524f80602f92cc3a7529e4dff5a6d3a849de0c50).

For every fixed (d,s,lambda,Lambda), prove some alpha in (0,1) and finite C depending only on that tuple, uniformly for every permitted measurable increment-even comparable kernel and every bounded classical solution with bounded source. The norm is the original Euclidean interior Hölder norm, with all receiving velocity tails and true exterior values. No receiver symmetry, coefficient continuity, radial/forecast structure or small contrast may be added.

Logical negation: there exists ONE fixed permitted tuple such that for every alpha in (0,1) and every finite C there is an admissible kernel, bounded classical solution and bounded source violating the displayed estimate. A failed auxiliary estimate or stochastic singular density does not establish this negation.

## Current checked auxiliary results and active routes

The unrestricted target remains OPEN. Exact source/review hashes are in
research/2026-11-20-duality-regularisation/SOURCE_INDEX.md.

- Power-height overlap with p>1 and 0<k<1/p retains strict source fraction
  (1-pk)/(p+1), joint observed-height convexity, and a finite frame inequality.
- The generalized original-matrix action retains positive Fisher and source
  without an unweighted root-bracket debit. Root audit:
  193db1a62ce546dd277bf2a3c0f630915323e830.
- A direct actual-receiver classifier gives summable bridge history and pays
  all outer receiver tails, avoiding the old source-freezing transfer.
- The incoming Gaussian heat debit is controlled by the SAME frozen native
  history, using the exact original Stein dilation marginal, not a replacement
  row or an identification of different Fisher families.
- Source-paid kinetic carré-current regularisation gives velocity gain s and
  spatial gain s/(1+2s) in L2 physical time/L1 output, and its stated Lp range.
  Its separate coloured coefficient-row remainder is unestimated.

Each result retains its stated classical/weak prerequisites and source law.
The Hellinger and critical-activity extensions retain their separate scopes.
The finite-classical signed rectangle is a conditional synthesis currently
being checked. The actual semimartingale bridge argument now uses the original
filtration and Kunita–Watanabe projection, including a possible initial-germ
disclosure; its corrected source/limit passage is under independent review.
CST34 additionally proves the original-clock source-current estimate and a
fully tagged rectangle total-variation bound for bounded tests. Its exact
age envelope and unweighted source energy remain explicit; the favorable
posterior-weighted source cannot simply be substituted for that energy.

## Exact remaining obligations

Prove that the SAME coarse communication term strictly dominates both
surviving mirror history costs, fine/terminal faces and true physical/exterior
costs, using the retained source/Fisher if necessary. The current absolute
noise upper certificate remains too weak in its small-lag comparison; this
is a certificate limitation, not a lower bound on the actual error.

Complete the original physical height-generator/Palm matching and all native
source/exit limits for the new arithmetic-height bridge. A common original
carrier is necessary where the pointwise two-feature sum pays total source;
two arbitrary own laws cannot be substituted at that step.

In the direct PDE route, control the actual signed coloured coefficient-row
residual; small feature energy controls only its genuine carré-current part.

## Parked approaches and continuation

Generic adjoint Lq density, free future-clock conditioning of the whole
rectangle, and generic strict Fisher absorption remain invalid substitutes.
Increasing a feature power alone does not improve the noise-tail exponent.

NEXT_ACTION: finish the independent audit of the actual semimartingale
height-bridge product, initial disclosure and signed rectangle; use the
retained original source/Fisher in a strict relative history/coarse estimate.
Test the exact Hardy age norm and source weighting in CST34 on that rectangle.
ALTERNATIVE_ACTION: use the source-paid kinetic current estimate to isolate
and regularize the true physical-time coefficient/transport commutator.

Active workers remain duality_bridge, kinetic_mollification and native_challenge.
The fixed deadline remains 2026-11-20 12:42:21 UTC. No closed-window or
background-continuation claim is made.

## Verbatim exact target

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

