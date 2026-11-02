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

## Current mathematical state — second milestone, ACTIVE

Last observed clock for this update: 2026-11-02 21:22:29 UTC, elapsed 1 hour 13 minutes 17 seconds from the fixed observed start. This is a live checkpoint, not an end-of-window report. The deadline remains 2026-11-03 04:09:12 UTC.

### Checked full-row realization and information sources

EPM selects an actual untagged Markov replacement preserving the EXACT continuous U martingale, fixed initial joint phase/label law, and full even stable bounds in every dimension/order in MRP's scope. Its compact class explicitly includes U martingality; it does not assume U is a smooth generator test. Positive pasting at actual stopping rules and untagged occupation extremality give common future kernels and Borel feedback. Old later marginals, coefficients and sources need not be preserved. Root and a separate worker reconstructed the complete proof.

BEM gives the unique positive full-phase defect D for n=b^2 mu with total mass L=H(0)-H(T)<=C alpha. BQC realizes D by a forward-adapted optional clock Q, with actual postphase, no initial atom and the possible terminal information atom retained. Its exact risk identity gives a legal born-path/Duhamel representation on the SAME law. SHC gives the analogous Shannon clock with true jump KL(B_pre||B_post); its total mass is at most 2 L log(e/L) for pure initial labels. These are reverse-information constructions; the state posterior is not a forward martingale.

SPR reduces the actual sharp label quantitatively to a spatial predictor, retaining the full stable floor. Its coefficient covariance can still reveal position. OVR gives the exact observation variance split and the time-face identity, exact I-to-state-posterior current equality, and a source-paid bounded terminal harmonic predictor. FPR's true chronological response is paid, but its frozen-readout continuation defect is not removed.

### New source-clock link to the physical route

FSC extends the ordinary-age canonical source clock to EPM's full-row law without a whole graph. The reflected reverse predictable compensator C has the exact genuine postsource characteristic. A direct exponential calculation INCLUDING predictable Bernoulli atoms proves E exp(C_T/4)<=exp(qT/2) for a finite source with forward intensity bounded by q. Colored actual-source and canonical-clock measures differ in total variation by at most sqrt(L E N_T), improved to C L[log(e/L)+qT] for pure initial labels. One common randomized sampling rule is used when matching their conditional future kernels.

SCB couples the reverse pre/post label values at actual source jumps. Quadratic and binary-KL convexity give SUM_j integral |b_Nj-b_Cj|^2 d beta_j<=L and the corresponding KL sum <=total Shannon loss for countably many DISJOINT finite categories. No radial-count factor occurs. These canonical source colors are not ordinary Borel receiver values or frozen noisy posteriors. Both root-authored results have separate physical-worker audits.

MSC now retains the exact jump mark w in one reverse compensator and decomposes the full frozen current into a source-paid trace-conversion error E and a remaining source-observation refitting term R. For a fixed moderated observation its full-row norm is B=C Lambda integral (r_v^(-1)+t r_x^(-1))^sigma dt; |E|<=2 sqrt(L B), improved for pure initial labels to C L[sqrt(B log(e/L))+log(e/L)]. The reverse score has jump cap 2, includes predictable compensator atoms, and has an exponential bound from the actual weighted source. No radial-count loss appears. R is only a centered symmetric improper limit, not the difference of two separately integrable square terms. Root and the independent physical worker found no gap in final blob 5e68823e63cdee49a64cba532cc6e4f088ea1341.

SCT gives the exact postvalue original-martingale trace identity at adapted optional clocks and an O(alpha log(e/alpha)) canonical-source trace with the explicit overshoot term. New OPH and FWT extensions toward original-U pairing, compatible-copy horizon integration and weighted infinite-activity source clocks are written after the second-milestone freeze; their audits are in progress. Do not assume an arbitrary state-dependent heat-kernel score. The specific additive reflected stable-copy score has a precise saved primary-source interface now being rechecked.

### Calibrations and the older entropy alternative

The full-stable-floor calibration FFC uses one smooth scalar k(x), a common Markov law and pure initial spatial labels. For fixed 1<sigma<2 it has a positive frozen current integral of order T^2, but genuine information loss at most C T^(1+sigma). Thus no uniform short-time linear or rare-entropy source-only payment can be correct. The horizon varies and normalized geometry diverges; it is NOT a classical target counterexample.

In the inherited scalar bounded-jump whole-graph setting, UNC supplies all normalized clock/reverse entropy moments and Ehat+Rhat=q beta_source, 0<=q<=1. CRC identifies the entire projected clock with the canonical reverse predictable compensator, including every jump and the continuous source sector. CAR shows fixed positive-size clock atoms, including continuous-phase opportunities, still pay only O(1/h) entropy. EDR identifies the exact leading source logarithm and a dimension-one loglog obstruction. A Brownian-reset calibration (outside the target) shows continuity and all moments of the canonical clock alone do not force Ehat=0.

The proposed direct Minty map applied to the ORIGINAL current would make bounded scalar weighting easy, but it needs a new uniform mass bound equivalent to an actual-rank variation requirement. Existing old lift bounds apply to the synchronously OBSERVED current. A convex/whole-graph calibration outside the diffuse even stable scope prevents extending those bounds by convex geometry alone. The actual stable/even/bracket-density case remains open.

## Exact remaining obligations

1. Audit the original-profile, weighted-source and compatible-copy-horizon extensions of the now checked marked whole-row conversion, retaining a single reverse filtration and all genuine time/exit faces.
2. Pay the remaining source-observation refitting and kinetic transport/variance-face combination for the FIXED normalized sharp two-anchor family, using the original continuous profile and its sharp modulus.
3. Derive a positive structural communication or oscillation gain, then invoke the existing audited tail/Holder bridge.
4. Alternatively prove h E R_non >= integral log(1+g_h^src) d beta_src-C with true entropy faces and a legal shrinking-physical-scale limit, or pay the exact inverse-Minty tag-asymmetry mass/signed cancellation.

No complete proof, classical counterexample, full-phase density theorem, or automatic whole-graph premise is claimed. Generic source-only bounds and weak/smoothed overlap cannot replace these obligations.

## Publication, workers and preservation

Milestone 1 was COMMITTED AND PUSHED to main as 5e07826fce095f8ad37879f304126aa59b37960a, tree b5ba35098c04a64cc428190c5ea59a0157e2f9b9, parent 204ff674782a45cf76ccd7ee71fe865bb3a09700. Remote verification at 2026-11-02 20:32:52 UTC checked all 21 snapshot files and preservation of 4229 prior blobs. Receipt: research/2026-11-02-evening/publication_milestone_1.json. The second milestone is being assembled; that first commit remains the last verified head until its new receipt is written.

Root owns README, checkpoint, SUMMARY, source index and publication. Active workers: physical_response (law/trace/response and independent audits), covariance_tests (marked source-current conversion and full-floor tests), entropy_dissipation (same-source entropy and actual Minty mass gate). New notes and frozen audit receipts are in research/2026-11-02-evening/. The source index records exact scopes and hashes. Every unmaterialized original repository blob is preserved through full-base-tree publication; no complete local checkout is assumed.

NEXT_EXECUTABLE_ACTION: audit the original-profile/weighted-source extensions and determine whether the remaining C-source refitting sum admits a favorable kinetic transport/true-face estimate. A new injective convex-Minty two-stream countertest is undergoing an independent check; it targets positive dominated lifting, not the full stable theorem.

BOUNDARY_REASON: none; genuine execution continues within the fixed eight-hour window.
