# Research checkpoint — active continuation, 13 November 2026

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

- Repository: `lukasniebel/nonlocal_kinetic_KrylovSafonov`; local root `/workspace/scratch/3283b20677bb/nonlocal_kin_krylov`.
- Branch/upstream: `main` / `origin/main`; initial head `0694a20196ec0978d1de913310c95913aa6f8861`, full tree `8fe67f7b2933eb86cfb1337916fca57909d820cc`.
- Initial working state: no existing usable checkout; an exact sparse checkout was reconstructed from the GitHub connector. All 6,122 initial blob references, modes and paths remain in the index and base trees. Materialized files are verified against their blob hashes. No unrelated modifications were present. Missing historical blobs are not deletions.
- GIT_SYNC: COMMIT_AND_PUSH, authorized for task-owned research. Use non-force upstream updates and inspect concurrency before publication. This initial continuation checkpoint is local, not yet committed or pushed.
- Observed start: **2026-11-13 09:14:57 UTC** (10:14:57 Europe/Berlin).
- Fixed deadline: **2026-11-13 17:14:57 UTC** (18:14:57 Europe/Berlin).
- The explicit eight-hour PROJECT_WINDOW_BUDGET governs the repeated four-hour prose. This is a new window; all older deadlines are historical. Preserve this deadline across resumptions of this run.
- Actual capabilities: working executor, GitHub read/write connector, clock, web retrieval and three real parallel workers. No background continuation after a final response is promised.

## Exact authority and compact contract

Authority: the complete marked block in `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`, identical to `docs/research/TARGET.md` and the retained block below. The marker block was compared exactly at launch. The target's original HTML-space escapes and all quantifiers are retained.

For every fixed `(d,s,lambda,Lambda)`, establish one positive exponent and finite constant, depending only on that tuple, for all specified classical solutions and measurable increment-even stable-comparable kernels. A refutation needs one fixed tuple defeating every positive exponent and finite constant. Retain the Euclidean norm, global velocity bound, full receiving tails, bounded source, true exits, original classical hypotheses and native order of limits. Increment evenness is not source–receiver symmetry.

## Inherited supported frontier

Read the preserved [previous checkpoint](research/2026-11-13-continuation/inherited/checkpoint.md) and the frozen [10 November source index](research/2026-11-10-transport/SOURCE_INDEX.md) for exact sources and matching scoped audits.

- LFB/GAC: fixed-age integrated logarithmic Brier-risk budget and a conditional closing theorem when the actual current amplification has divergent reciprocal integral. The actual heterogeneous-current bound GAC8/LFB22 is unproved.
- CPB/RRP: pointwise classical folded work on each permitted common actual law, with cumulative even-row perturbation margin. Full tails, true exits and fixed-j limits are essential.
- NPC/FCG/NPE/AFT: controlled adaptive-reset laws with native work, source and counted-entropy estimates. Their complete filtered sender and ballistic birth remain explicit; mixing is unproved.
- SOT/ANS: additive-reference two-time overlap and paid native adjoint component. No actual/reference occupation domination is available.
- PAV v2: conditional simultaneous folded work given a suitable classical adjoint and paid residual on the new law. Prior checkpoint left a constant-small-jump modified-baseline construction unproved.

Scoped written audits are not formal verification. Frozen-prior current examples, source covariance, weak diffusion limits and one-bit spatial freezing do not resolve the exact target.

## Active research and actual worker state

1. `/root/smooth_baseline`: execute modified-baseline construction, local Duhamel regularity, buffered pointwise residual and subsequent classical-test control. A pointwise small-mark repair has been derived; a full written candidate and audit remain pending.
2. `/root/current_bound`: derive the actual heterogeneous-current bound or a precise native obstruction. The new comparison probe examines whether the local kinetic coefficient-posterior telescope has a stable-kernel analogue; no external theorem is imported into the target.
3. `/root/native_communication`: same-law two-time receiving/overlap from actual product sources and full chronology, distinct from the current and adjoint-regularization mechanisms.
4. `/root`: target fidelity, preservation, independent reconstruction, cross-route synthesis and further substantive tests.

## Next executable action and remaining obligations

Freeze and independently audit the modified-baseline classical-adjoint construction, including its initialization on the correct law. Then test whether this additional native test-field work yields quantitative communication rather than merely another conditional ledger. In parallel, attack GAC8/LFB22 using actual chronology and the full retained half common defect.

The target remains unresolved. A successful smooth-baseline construction alone is not a solution. The exact remaining closing alternatives are an admissible actual heterogeneous-current envelope, same-law two-time overlap, SCF16 on the spatial route, or actual spatial occupation uniform integrability/paid literal normal trace. Preserve old failures and revisit only with a new premise.

## Exact target (unchanged)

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
