# Research checkpoint — 1 November 2026 window

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new authorized eight-hour window ACTIVE.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main; recovered head 1fdcb0814fed5887c27e7a7e84e37d566928c9f9; complete base tree 79f05d5a2cb0a71de8f432731026c5d47a6aa2ab (3493 recursive entries, not truncated). No local checkout or pre-existing files were present. Selected-source workspace: /workspace/scratch/9c1c5a2cc881/nonlocal_kinetic_KrylovSafonov. GitHub connector reads and complete-base-tree commits preserve every unmaterialized entry. Use expected-head non-force updates. No AGENTS.md occurs in the complete tree. GIT_SYNC: COMMIT_AND_PUSH.

EXECUTION_MODE: AUTO. OBSERVED START: 2026-11-01T18:46:29Z. FIXED DEADLINE: 2026-11-02T02:46:29Z. PROJECT_WINDOW_BUDGET: 8 hours including orientation, explicitly renewed by the user. Zurich times: 1 November 19:46:29 CET to 2 November 03:46:29 CET. Do not reset on resumption. Legacy four-hour wording is superseded by the explicit new eight-hour authorization. Actual active-work duration is not separately measured.

## Exact authoritative target

Source: launch_message.txt at recovered main; exact marked block follows.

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

Prove the displayed Euclidean Holder estimate for each fixed d,s,lambda,Lambda, uniformly over every stated measurable increment-even stable-comparable kernel and bounded classical solution. Negation requires one fixed parameter tuple for which every alpha in (0,1) and finite C fails. Do not add coefficient continuity, factorization, source-receiver symmetry, contrast, density, moment or geometry premises. Preserve the inherited classical interface and distinguish it from the merely continuous ancient sharp profile. Critical interfaces: actual original law; uniform structural constants; exact sources and both anchors; cutoff/alpha order; physical time and position; no frozen-prior substitution.

## Current supported state — second active milestone

Observed preparation clock: 2026-11-01T20:12:48.920002+00:00. The fixed deadline remains 2026-11-02T02:46:29Z. This is NOT an execution boundary.

README.md is the established overview. The initial checkpoint is preserved in research/2026-11-01-window/initial_checkpoint.md. The complete initial remote tree is saved alongside it. The current SOURCE_INDEX.md contains source hashes and exact proof/audit navigation; historical SUMMARY.md sections retain their original dates.

PUBLISHED: first milestone 086deffda6af27323c1c57e0c308c9871fca8fd4 on main, complete tree 310d65169dd303259b76e82bde2fa2605027664d. Verified all 32 frozen snapshot entries and preservation of every unrelated old blob. The next milestone is being prepared; its receipt will be recorded after the actual ref update.

CHECKED_RESULTS:
- LRC inverse recent-density moments under the original adapted law; SRG finite singular receiver gauges and arbitrarily slow source logarithms, reconstructed by root. TCP's written two-channel proof preserves a fixed divergent cohort and makes total source log-minus subleading; its complete separate audit remains to be recorded. These are ordinary-law all-mark statements, not complete-clock conditioned estimates.
- SDE/STE/HCG same-clock endpoint entropy bounds in their precise additive/conditionally Gaussian proper classes, independently audited. APG gives the actual Palm endpoint KL gate and a generic logarithmic ceiling. SN/LSN calibrate full-path power/log receiver thinning costs, not endpoint lower bounds.
- CPK compensated cross-scale carrier roughness; OCK occupation-clock refinement; PCR original-carrier return under normalized actual Palm windows, all with separate audits. PCR closes the formerly open fixed-set return obligation. Opposite and paired jump constructions still lack the conditional spatial information/overlap bound needed to rule out arbitrary Borel plane variation at the vanishing jump scale.
- ODG strict integrated full-q heat gain in one dimension for arbitrary finite priors in its stated finite-energy domain, plus logarithmic transformation and rank-one fiber extension. Two independent audits find no gap in the scoped auxiliary theorem. OFE verifies the fixed-positive-observation energy domain; constants need not survive zero blur. FBR excludes the larger invariant-prior constant and dimension-free isotropic gain. No such static result establishes the original target.
- DGC exact directional Gaussian-mixture clock for the unchanged actual law, independently audited. The transformed variance and endpoint tilt depend on the actual state; common Gaussian minorization must be retained if using rank-one ODG on physical branches.

CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS:
Inherited RAC/RDG give the matching labeled actual-law current gate; ZTD gives coefficient one, not contraction. MFC gives a finite-clock moving-label identity. TTH now reconstructs its two-time balance: (partial_s+partial_t)F=P_R+actual state/source terms+E_resp+L_vertical-L_tilted. J_heat-B_heat=L_heat exactly. Thus static B>=delta L does not supply an extra favorable term after cancellation. MHI's one-sided future-response bound controls E_resp from above; the desired current upper bound needs the opposite sign or the exact combined term. Infinite-clock and zero-spatial-blur passages remain explicit.

ACTIVE_ROUTES_AND_NEXT_ACTION:
Primary: obtain a SIGNED bound on terminal tilted loss minus current vertical loss, together with off-diagonal future-source and response terms, for the SAME actual future-clock family. Use actual covariance distribution/evolution; arbitrary-prior comparisons are insufficient. The root directional-loss countertest makes vertical loss zero but tilted stable loss unbounded with bounded masses and ratio [1,2]. It is a static diagnostic, not a target counterexample.
Alternative: use two separated actual Gaussian-mark jumps and a reflection preserving their spatial sum to test whether the remaining physical spatial residual can encode an independent velocity innovation. Prove an actual conditional information cap or expose why one fails. APG under unrestricted Gaussian-innovation-dependent rows is another exact gate.

REJECTED_OR_PARKED:
No full-phase density shortcut (HPS/TIP). No finite-activity diagnostic as target counterexample. No source-only improvement as a replacement for coefficient-one contraction. No common-Gaussian identification of an arbitrary bounded-tilt adapted endpoint law. No fixed-family scalarization as countable closure. No extra negative Bregman term after it has already canceled against linear heat deletion. No exchange of spatial-blur/strip/cutoff limiting order without proof.

ARTIFACTS_AND_ACTUAL_WORKER_STATE:
All new notes, audits and material numerical diagnostics are in research/2026-11-01-window/. Root owns checkpoint, overview, source hashes and upstream publication. Stable-diagnostic, lower-activity, direct-route and carrier-packing workers remain active on the concrete obligations above. Numerical outputs are noncertificates. No complete unrestricted proof or admissible target counterexample exists at this milestone. Continue substantive work within the fixed window.
