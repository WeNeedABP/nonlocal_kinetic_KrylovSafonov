# Research checkpoint — 2 November 2026 evening continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Execution and repository

OBSERVED_START_UTC: 2026-11-02 20:09:12 UTC.
FIXED_DEADLINE_UTC: 2026-11-03 04:09:12 UTC.
PROJECT_WINDOW_BUDGET: 8 hours, including orientation. The explicit new-window header governs over legacy four-hour wording. This deadline must not be reset on resumption. Zurich: 2 November 21:09:12 CET to 3 November 05:09:12 CET. Active computation duration is not separately measured.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; branch main; initial head 204ff674782a45cf76ccd7ee71fe865bb3a09700; initial tree 50840a087d3816d790310611d0b4474329d4b5d3. Remote main is the publication target, GIT_SYNC: COMMIT_AND_PUSH. There was no pre-existing local checkout or unrelated workspace work. Ordinary clone failed because the configured execution proxy was unreachable; the GitHub connector works. The local repository materialization is /workspace/scratch/d4130d53fc5c/nonlocal_kinetic_KrylovSafonov. It is a selective materialization, not a complete Git checkout. Publish with a complete-base-tree commit and a non-force expected-head update; preserve every unmaterialized original blob. The complete remote tree has 4262 entries and is not truncated. No AGENTS.md or OVERVIEW.md occurs in it. README.md is the established overview.

PROCEDURE: mathematical_research_goal.md read completely. Original checkpoint and README preserved verbatim in research/2026-11-02-evening/initial_checkpoint.md and initial_readme.md. All prior proofs and source files remain in the base tree.

## Exact authoritative target

Source: launch_message.txt at initial main 204ff674782a45cf76ccd7ee71fe865bb3a09700. The following marked block is retained verbatim.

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

Prove the displayed Euclidean interior Holder estimate uniformly over every admissible measurable increment-even stable-comparable kernel and bounded classical solution, for each fixed d,s,lambda,Lambda. Negation requires one fixed tuple for which every exponent alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. No continuity, factorization, weight, density, contrast, moment or whole-graph premise may be added to the target. Auxiliary results must retain all their extra premises. Actual chronological laws, common physical time, true exit records, cutoff order, structural uniformity and classical admissibility are critical interfaces.

## Reconciled inherited state

The full target remains unresolved. The most recent commit updates SUMMARY.md to prioritize research/2026-11-02-strategy/physical_martingale_mixing_strategy.md, after the older checkpoint's completed window. This new priority is an IDEA, not a proved bridge. It seeks a predictable physical response identity for the same actual sharp two-anchor family; permanent binary label, original profile martingale, signed coefficient-colour current, transport and time/exit faces are retained. The exact finite-current reduction is FMC; fixed-annulus binary algebra is BCI. MRP gives a selected actual profile martingale with small receiving-increment energy. No whole velocity graph is assumed by this route.

Inherited proper-class Holder results and the scalar bounded-jump whole-graph entropy/clock programme are preserved with their exact extra hypotheses. Their source index is research/2026-11-02-window/SOURCE_INDEX.md. No full-target proof or admissible classical counterexample was inherited.

## Active mathematical work

1. PHYSICAL RESPONSE (priority): derive the chronological proposal score/continuation identity at fixed positive observation horizon and finite receiving annulus. Retain the original baseline, rejection, transport and both genuine time/exit boundaries. Terminal profile prediction error alone does not control a generic frozen-label covariance current; an auxiliary finite common chain exhibits zero error and positive reveal. Its written calibration and exact kinetic interface are being developed; no kinetic target implication is claimed.
2. KINETIC TRANSPORT: compute exact observation transport/shear corrections and determine whether the two-anchor family supplies a coercive same-time communication term. Positive observation boundary gain cannot simply be discarded.
3. ENTROPY ALTERNATIVE: inspect the same-law source-sensitive inequality h E R_non >= integral log(1+g_h^src) d beta_src - C with physical small-jump cutoff, both entropy faces and legal fixed-age limit order. RBE/FPE/JRS/PJP/JGI are being inspected in their stated auxiliary scope; no closure is assumed.

## First checked milestone — 20:31 UTC, ACTIVE

The exact finite-proposal chronological response is proved with a radial-count-independent score bracket at fixed annulus. It retains actual future continuation, original small jumps and genuine time/exit faces. The remaining conversion is an explicit continuation/readout defect. A proposal-information decomposition and convolution-compatible finite-atomic kinetic calibration show that zero original-profile prediction error alone cannot pay frozen reveal; adding a stable floor destroys that particular invariant high-frequency label at an explicit rate.

A full-row noisy Bayes-risk bound uses increment evenness to pay every small mark without coefficient derivatives or radial-count dependence. Its rate still grows like inverse observation age; it does not yield fine overlap. The entrance-age local exponent now determines the exact leading source logarithm: a positive atom incurs the full source-sector coefficient, regardless of its positive amplitude. A dimension-one kernel may still incur loglog divergence. Root and independent workers have reconstructed these auxiliary results. The generic inherited-current lifting shortcut has an explicit counterexample, which does not rule out a special compatible Minty lift.

Two further candidates are saved but not yet promoted: uniform normalized reverse-entropy measures and an exact-profile extreme Markov replacement without a whole velocity graph. Root is auditing their load-bearing interfaces next.

## Exact remaining obligations

Predictable response representation; conversion of posterior coefficient covariance into controlled physical terms; kinetic transport/observation coercivity on the actual solution-selected pair; cutoff and radial-complexity uniformity; real time and exit face payments; quantitative communication, followed by the oscillation/tail bridge. Alternatively pay the entropy logarithmic dissipation or the exact pressure-weighted inverse-Minty tag-asymmetry mass. No existing auxiliary calibration is an admissible classical target counterexample.

## Workers and persistence

Root is responsible for checkpoint, README, SUMMARY and remote publication. Live workers: physical_response (chronological identity), covariance_tests (independent calibration and proposal information), entropy_dissipation (source-sensitive reverse dissipation). New notes belong in research/2026-11-02-evening/. Milestone 1 is prepared for publication. Its checked claims and frozen versions are in research/2026-11-02-evening/root_initial_results_audit.md and SOURCE_INDEX.md. The initial remote head remains the last verified publication until a receipt confirms the new commit.

NEXT_EXECUTABLE_ACTION: freeze the exact finite-proposal response identity, check it against BRE3 and the binary common-chain calibration, then identify and estimate the actual kinetic transport/future-response remainder. Keep the time and exit terms visible.

BOUNDARY_REASON: none; execution continues within the fixed window.
