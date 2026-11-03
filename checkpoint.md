# Research checkpoint — 3 November 2026 new window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-03 07:40:46 UTC.
FIXED_DEADLINE_UTC: 2026-11-03 15:40:46 UTC.
PROJECT_WINDOW_BUDGET: 8 hours including orientation. The explicit new-window budget governs over the launch's legacy four-hour wording. Preserve this new deadline across resumptions. Zurich: 3 November 08:40:46–16:40:46 CET. Active computation duration is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; starting head 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325. Remote main is the publication target; GIT_SYNC: COMMIT_AND_PUSH. No pre-existing local checkout or unrelated workspace changes were present. Local selective materialization: /workspace/scratch/748fb7318738/nonlocal_kinetic_KrylovSafonov. It is NOT a complete Git checkout. GitHub connector access works; preserve all unmaterialized blobs with a complete base tree and a non-force expected-head ref update. Initial recursive tree: 4550 entries, not truncated. No AGENTS.md or OVERVIEW.md occurs; README.md is the established overview.

PROCEDURE: mathematical_research_goal.md read completely. Prior checkpoint and README retained verbatim in research/2026-11-03-window/initial_checkpoint.md and initial_README.md. SUMMARY.md retains its historical index. No earlier proof is removed.

## Exact authoritative target

Source: launch_message.txt at main 6e3e7c5e021a93a2baaf7405b1abcfa1e67b5325. The following block is retained verbatim.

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

## Contract

Prove the displayed Euclidean interior Holder estimate for every fixed d,s,lambda,Lambda and every admissible measurable increment-even stable-comparable row and bounded classical solution. A refutation needs a fixed tuple for which every alpha in (0,1) and finite C fails. Increment evenness is NOT source-receiver symmetry. No continuity, factorization, density, weight, contrast restriction, moment or whole-graph premise may be added. Auxiliary conclusions retain all extra premises. Actual laws, common physical time, original profile traces, source POSTvalues, true exit faces, cutoff order and structural uniformity are critical interfaces.

## Current mathematical state — first new-window milestone

The unrestricted target is UNRESOLVED. The inherited near-local exact-target theorem and stationary one-active-position theorem retain their original scope. No new complete proof or admissible target counterexample is claimed.

CHECKED AUXILIARY PROGRESS: PAP gives full-tail positive-age short-slab pressure decay C_K h^gamma on the SAME actual GSL law, gamma=beta sigma/(beta+sigma)>0. It uses the exact fixed-time original-law PTC small-ball bound and uniformly bounded left survival conditioning, a LEFT-measurable encounter event, and the conditional pressure/crossing potential at the TRUE first velocity exit. The exit is an estimate, not a changed law. Full stable tails remain. Independent receipts by intrinsic_pairing and alternative_mechanism found no gap in the stated scalar, fixed-source, immutable-binary scope.

FCW combines this with PWF and the exact source/death/cutoff ledger to pay the WHOLE original-U work in the actual forward chart:

    |W_i(Phi)| <= [C_K h^gamma + C Delta^kappa/h + C Delta + C/K] ||Phi||C1,
    kappa=sigma/(2+3sigma).

Use h=Delta^p, 0<p<kappa, at fixed K; then K tends to infinity. Root read and reconstructed BSP/FCW, PWF/BVW and the relevant source-clock interfaces; its receipt records NO_GAP_FOUND. The optional explicit UCR clearance constants permit a logarithmic diagonal, but no uniform-K colored-CDF Lipschitz conclusion. Sharp prescribed time faces are not paid; smooth interior time cutoff faces are explicitly included. No velocity killing is needed in FCW.

The new countertests distinguish the exact premises. PCT/SCP show that physical small energy/fidelity alone does not control forward pressure; their fresh O(h)-separated anchors fail positive-age concentration. SRS/DFC/STS show that a tiny bounded small-jump perturbation can produce terminal singularity and normalized terminal-slab separation while fixed-horizon occupations remain close. These are law-level diagnostics, not sharp-profile or same-field two-color counterexamples. TJM proves a finite-cutoff three-jump density minorant; CHT identifies the unproved cutoff-uniform estimate with a vanishing floor needed to transfer it. A pure Holder bound at fixed finite cutoff is false.

## Exact remaining obligations

1. Identify or favorably bound EWR's ORIGINAL-P covariance/refitting current. Its positive lower bound uses the original future and additive-copy observation; a selected GSL Q-law own-chart work bound is not automatically this current.
2. Alternatively prove positive structural overlap/communication of the actual same-field original time-position populations, retaining the original future and all source/exit faces. Short-slab frozen spatial segregation remains possible at the presently paid level.
3. A nonlinear born/source-age tag differs from the immutable binary label. Its difference term can involve same-color pairs without FSG clearance. It is not covered by PAP's binary linear-clock estimate.
4. Any complete target argument must recover arbitrary dimension and all orders/contrasts, the stated classical/source convention, structural constants, and the exact Euclidean interior norm. No conditional density, graph or positive-subcurrent premise may be added.

NEXT_ACTION: Expand the actual original/selected change-of-law current and determine whether FCW pays its extra term. In parallel investigate same-field original-law overlap and the precise nonlinear-age tag defect. Do not merely sum h^gamma over O(1/h) slabs: gamma<1, so that does not vanish.

## Sources, audits and publication

The current source index is research/2026-11-03-window/SOURCE_INDEX.md. Main positive proofs: root_positive_age_full_tail_pressure_decay.md and pairing_full_tail_original_profile_chart_work.md in that directory. Main receipts: pairing_audit_full_tail_pressure_decay.md, alternative_audit_positive_age_full_tail_pressure.md and root_audit_whole_chart_work.md. Root's countertest/cutoff receipt records their exact narrower scopes. All previous supporting arguments are preserved.

PUBLICATION_STATE: first new-window milestone prepared locally; no new-window commit or ref update verified yet. Publish by creating a tree from the complete upstream base tree and updating main non-forcibly with expected-head protection. Preserve all unrelated/unmaterialized remote files. This is an ACTIVE checkpoint, not an end-of-window report. The fixed deadline above remains unchanged.
