# Research checkpoint — 30 October 2026 continuation

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; active new research window. No complete unrestricted proof or admissible counterexample.

## Repository and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; GIT_SYNC COMMIT_AND_PUSH. Recovered head 6c85a4b9dda71604dbfb8228450fc01abce8de14, complete 3058-entry remote tree. Local selected sources: /workspace/scratch/91f123688e8c/nonlocal_kinetic_KrylovSafonov. No initial local checkout/work; direct clone fails at configured proxy. Authenticated GitHub connector reads and complete-base-tree commits are available. Preserve all unmaterialized upstream entries; use expected-head non-force updates. No AGENTS.md in recovered complete tree.

EXECUTION: AUTO. NEW authorized 8-hour window, orientation included. OBSERVED START 2026-10-30T06:04:40Z; FIXED DEADLINE 2026-10-30T14:04:40Z. The explicit PROJECT_WINDOW_BUDGET governs over legacy four-hour text. Keep this deadline fixed across resumptions. Earlier windows remain closed. See [execution record](execution_window_20261030_8h.md).

## Exact authoritative target

Source: launch_message.txt at recovered main. Complete exact marked block:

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

## Contract and critical interfaces

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, with constants depending only on these, uniformly over every stated measurable increment-even kernel and bounded classical solution. Disproof requires ONE fixed parameter tuple at which every alpha in (0,1) and finite C fails. Increment evenness is not source-receiver symmetry. Add no regularity, density, factorization, contrast, moment, or geometric premise. Preserve the inherited classical interface: local C1(t,x), C2(v), compact-continuous derivatives and bounded measurable exterior velocities. A broader conditional-PV convention is not newly certified.

Critical interfaces: actual original classical realizations; same-law estimates; fixed structural constants; anchors and sharp spatial classifier; finite-mark removal; coupled cutoff/alpha limits; exact forward-generator identification; spatial-label retention.

## Recovered state and navigation

The complete previous checkpoint is preserved at [initial_checkpoint.md](research/2026-10-30-window/initial_checkpoint.md). README.md is the established overview; reuse it. The inherited [result map](research/2026-10-29-window/README.md), [source index](research/2026-10-29-window/SOURCE_INDEX.md) and [exact continuation](research/2026-10-29-window/root_final_continuation_obligations.md) govern the current frontier.

Strong established proper classes and obstructions remain at their inherited paths. The unrestricted target is unresolved. TSC constructs an auxiliary actual law with full absolute velocity-curvature O(alpha), both anchors and a corrected field martingale. SPO isolates the unpaid tagged scalar smooth-test forward defect. FAS transfers the sharp classifier for EACH fixed scalarization cutoff but not uniformly as that cutoff vanishes. These claims must be read in their precise sources and audits before reliance.

## Active mathematical routes and workers

- Root: reconstruct scalarization/communication interfaces; seek a rigorous analytic or geometric mechanism excluding immutable spatial labels. Responsible for shared checkpoint, overview, index and upstream persistence.
- fixed_cutoff: actual tag exclusion or communication with scalar jumps above one fixed cutoff and arbitrary uniformly stable even small-mark control.
- scalar_defect: SAME-LAW tagged scalar forward defect on the exact TSC sharp family, retaining absolute curvature, anchors and fixed-scale classifier.
- sharp_current: fresh-cohort coefficient-revelation covariance using the common field and independent populations after the complete live cross is paid.

New sources go under research/2026-10-30-window/. The current result map and exact source/hash index there record frozen proofs and independent audits.

## First checked mathematical milestone — 30 October, active window

- **MPR / DLS:** curvature margin preserves the sharp O(alpha) source and classifier under small even row changes uniformly through all marks. The guaranteed interval width and curvature margin decrease at the same rate, so this operation alone does not improve original contrast. Downward fixed-cutoff scalarization also preserves O_delta(alpha) directly because its finite-rate likelihood is bounded pathwise; its cutoff constant still grows exponentially. Root independently reconstructed both at research/2026-10-30-window/root_row_change_audit.md.
- **LFC / RBF:** a lower-order plane-wave symbol defect is stable under the actual bounded-Fourier-variation characteristic contraction. RCG's reciprocal defect has order sigma/2 and shrinks as ell^(sigma/2). The exact RBF theorem proves local original classical Holder regularity on a compact positive velocity cone for the ENTIRE supplied reciprocal BCS pullback class, with arbitrary Borel mark profiles/clocks and full original final-time geometry. Principal-mark truncation plus BCR scalar-baseline phase AC pays original a.e. PDE exceptions. Fixed smooth tests transfer conditional local L2 in the INNER limit, then OLU excludes the outer tag. LFC and both analytic/original-classical RBF interfaces have separate independent audits. This is a proper class; arbitrary kernels have no supplied Fourier representation.
- **OCA:** a separate classical penalization/approximation proof removes CRH's original upper-time margin for its LOCAL raw Cauchy class. The corrected pointwise Dyson construction, actual residual continuity, both spatial edges, artificial b<1 and uniform nested absorption are independently audited. Its local-cone scope differs from RBF's supplied global class.
- **CCP / ETV:** independently audited actual-law obstructions. Common full stable coefficient, genuine product births and independent populations alone can have divergent normalized positive-age coefficient current; the continuous sharp field remains essential. Scalarization can converge strongly in a natural path metric while terminal spatial total variation stays bounded below. ETV is an endpoint result, not a spacetime-occupation counterexample. Neither is a classical target counterexample.

Proofs, exact scopes and audits: research/2026-10-30-window/README.md and SOURCE_INDEX.md. No unrestricted solution is claimed. Current new work: all-dimensional projective version of RBF; exact continuous complementary extremal rows for the sharp family; expected symbol defect and source-rate tradeoffs.

## Conditional results, parked approaches, next action

NEXT_ACTION: prove or refute tag exclusion for FAS's fixed-cutoff actual laws, or the exact SPO tagged smooth-test defect for one fixed scalar c. Retain all sharp-family premises. A general low-energy or phase-density claim is insufficient.

ALTERNATIVE_ACTION: exploit the original fresh-cohort coefficient covariance and common-field/independent-population structure; a narrower raw-Cauchy final-time extension remains separately open.

Parked: automatic Dini-to-power interpolation; generic phase-density/trace-AC claims; unproved whole-graph assumptions; universal smooth homogeneous difference-only coupling at high contrast; and cutoff-to-zero scalar weak convergence without uniform information. The previously declined 24 binary archive pieces remain parked. Reopen only with a specific new mechanism.

## Persistence and actual boundary

Local selected source bytes and the first checked milestone are saved. The first active-window remote commit is being prepared on the complete recovered tree 1ce50caad168288e2933743e9bccbee67a1d6191; expected main is 6c85a4b9dda71604dbfb8228450fc01abce8de14. Earlier upstream work is preserved unchanged. This checkpoint marks active work, not an execution boundary; no background work after a final response is claimed.

