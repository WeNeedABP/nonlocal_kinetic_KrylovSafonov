# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. New 28 October continuation window ACTIVE. No complete unrestricted proof or admissible counterexample.

## Repository, branch and fixed execution window

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov.
TASK BRANCH: research/continuation-2026-10-28b, created from main at 334618b78943dc99502a3a640645c4ce9b95ac32 (tree 63d6ea7a12c6d577953ce5d74221b0a2af7cd5ba).
INITIAL RECOVERED MAIN: f0facf83758920f6cf2fb3cba366c25200ba59b2.
WORKSPACE: /workspace/scratch/d04a30a39087/nonlocal_kinetic_KrylovSafonov; selected sources, not a complete clone. HTTPS clone lacked credentials; authenticated GitHub connector reads and base-tree commits are available. GIT_SYNC: COMMIT_AND_PUSH. Preserve every unmaterialized file and use non-force expected-head updates. No pre-existing local work; no AGENTS.md in the initial complete 2331-entry tree. README.md is the established overview.

EXECUTION: AUTO; NEW authorized eight-hour window, orientation included. Observed start 2026-10-28T15:32:15Z; FIXED DEADLINE 2026-10-28T23:32:15Z. Client times: 16:32:15 October 28 to 00:32:15 October 29, Europe/Zurich. The explicit eight-hour authorization controls over the four-hour template wording. Keep this new deadline fixed across resumptions. See execution_window_20261028_8h_b.md. Work is active; authorization is not a claim that eight hours have elapsed.

Main advanced during this run. Its fifth milestone at 334618b includes overlapping original-classical row-budget realization and a stronger angular radial-window-variance theorem. It is preserved on this branch. Our overlapping RSH/RTB proofs are independent reconstructions, not claimed novel relative to that commit. The concurrent checkpoint is preserved in checkpoint_before_20261028b_concurrent.md; the initial checkpoint is checkpoint_before_20261028b.md. Do not overwrite continuing main changes with this branch's checkpoint.

## Exact authoritative target

Source: launch_message.txt. This complete block was compared byte-for-byte with that source at orientation and is retained unchanged, including encoded spaces.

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

Establish or refute the displayed Euclidean interior Holder bound uniformly over all stated kernels for every fixed d,s,lambda,Lambda. Refutation requires one fixed parameter tuple for which every positive exponent and finite constant fails on an admissible kernel/solution. Increment evenness is not source-receiver symmetry. No radial, factorization, density, continuity, contrast or geometric assumption may be silently added. The saved classical interface uses local C1(t,x), C2(v), compact-continuous derivatives, with bounded measurable exterior velocities; no broader conditional-PV convention is newly certified.

## Strongest supported results and exact scope

Inherited exact-target regimes: near-local_exact_target_corollary_20261026b.md (s sufficiently near1 for fixed d,lambda,Lambda); small_contrast_holder.md (all orders at sufficiently small contrast); stationary_holder.md (stationary d=1); research/2026-10-28-window/label_rigidity_affine_phase_holder.md (all-dimensional affine-phase solutions). These do not settle the general target.

Concurrent main's new strongest radial proper-class theorem is research/2026-10-28-window/entropy_approximation_radial_window_variance_holder.md, with original_classical_angular_row_budget_realization.md, entropy_approximation_angular_remainder_entropy.md and root_fifth_results_audit.md. It assumes a uniform fixed radial-variance budget B on every sufficiently long log window, with direction/base/window-dependent radial mean. Root has read its exact statement; full inherited proof/audit scope remains recorded there.

This continuation's sources are under research/2026-10-28-continuation/:

- RSH/RTB: row_sliding_window_holder_theorem.md and row_time_dependent_baseline_extension.md. Exact Holder estimate under a fixed per-row square budget on sufficiently long logarithmic windows about one deterministic time-dependent increment baseline. Constants depend additionally on B; no numerical threshold. Original-classical realization ROR and fixed-cutoff interlacing density TBI preserve the actual row class and pay essential-source null sets. RWC retains the closed budget in actual relaxed-control limits. RGL excludes an all-time label using restart/dilation-uniform EAD entropy and positive-volume communication. Separate audits found no gap in stated scopes, importing EAD's earlier analytic chain. These overlap the concurrent row result and are preserved as independent reconstructions.
- RCD/RFJ: rank_cross_tag_density_criterion.md and rank_full_jump_density_criterion.md, with separate audits. In d=1, dual local integrability of the two TAGGED MASS densities excludes an immutable spatial tag under full tagged support and positive bounded annular jump intensity. Whole spatial rho in L2_loc suffices. Neither current-density integrability nor velocity moments nor bounded-jump suppression is needed. Nonadapted reference-path weights are used only in the pathwise continuity equation. The final predictable annular-count contradiction is explicit. The density premise is NOT proved from stable ellipticity.
- FCR/FDB: counter_bv_focal_rigidity.md and counter_approximate_focus_debt.md, with separate/root audits. An exact deterministic BV drift-cancelling focal matrix is C0-tI. More generally, when E integral ||C||^sigma is small, the FULL actual drift/reset variation cannot vanish even in probability. The result includes predictable BV reset schedules and retains their jumps. It excludes dropping these terms in dense endpoint-focusing constructions, not every possible counterexample.
- VRA/BEL: source_velocity_resolved_anomaly.md and source_branching_entropy_layer.md, with separate audits. A hypothetical whole Borel velocity graph forces its observed entropy anomaly to converge to a diffuse velocity jump-segment source and to have diverging relative entropy/Lp moments. The known finite-jump branching example realizes logarithmic entropy divergence. No upper bound excluding persistent stable noise is proved; the whole-graph premise is stronger than LSP's spatial label.

Reviews are written mathematical scrutiny, not formal verification. Exact source hashes and review scopes belong in this directory's SOURCE_INDEX.md and audit files.

## Additional retained failure structure

LSP (limiting_spatial_label_partition_20261027a.md) turns failure into one actual stable-comparable law with a nontrivial initial tag I=chi(t,X_t) for dt times law-a.e.; both tagged forward marginals share one coefficient. It does not imply Markov uniqueness.
Concurrent SCL (research/2026-10-28-window/sharp_profile_conditional_logarithmic_separation.md) retains uniform same-time logarithmic cost for ALL weighted subcouplings, conditional random defect budgets S_s/alpha with only L1 control, and all-couplings phase nonintersection. Rare-event conditioning still costs inverse event mass. These do not yet give a receiving-mean trace at a spatial crossing.

## New audited milestone and active obligations

AWH: research/2026-10-28-continuation/row_angular_hilbert_window_holder.md (source 0b64fc679584db026487d014aca8e9a77b1a8181), with whole-interface audit 594d54a21e0ccaf56b9eae7f1e95897979a083b9, proves the estimate under a fixed angular bound C_A, shared Hilbert norm R and square-error budget B on every sufficiently long log window below |w|=1. Constants depend additionally on C_A,R,B. The window's increment factor is shared across ALL phase bases; factors may change between deterministic windows. AHE's ONE-smoother vector entropy (bb5dd8a68045c68edd1230d1c2add19aca887eea, audit 3cb462fbc1216085e84b1124bf59507840214851), HGC Gram compactness (c72f893075097809571c97a369a79bb7adf02c12, audit f4dd9628e09d38cf6f72d29bc7435c0e5b5f14dd), HSH, HSI and original-classical ROR/TBI supply the stated interfaces. Separate source/audit files preserve quantifiers. No numerical sufficient length or unrestricted implication is asserted.

RLD: rank_local_density_exclusion.md (b73a9df44e28a7ab6fe24439c0e070482d0aeb7b, audit 745b26de72b4e1533a77e466a7362f0e115ae9e7) improves the d=1 criterion to ONE open spacetime box with dual tagged mass densities. A past-measurable cadlag path reconstruction and diffuse infinite stable activity give the contradiction without conditioning on a future staying event. The existence of even one such density patch remains unproved. SFC's finite-crossing consequence (139bace0481dccc02c119bf866fb999184969295, audit ecfdffd20f8dd73b1f3a3d5804e55355ecde8669) has only a logarithmic count tail and does not imply crossing-time absolute continuity.

HCO/DHO: row_balanced_hadamard_complexity_obstruction.md and row_actual_law_hadamard_obstruction.md establish quantitative obstacles to forcing AWH's extra hypothesis from ordinary ellipticity and moment facts. For balanced matrices of size 2N, c <= R/sqrt(N)+sqrt(B/(omega L)); one fixed coefficient saturates the trivial constant-approximation error on worst windows. The actual-law version retains large complexity from ONE fixed smooth compact initial density. Audits are being completed. These are not irregular classical solutions and do not refute the exact target.

SDF: counter_sparse_focal_refinement_limit.md (553e52cf552fd509c455ee812d2e5f63303f319e, audit 78b8f1502a9c86cc7d76fcf58c6655e42696a5db) shows that dense focusing with one fixed asymptotically sparse shell mask and vanishing focal coefficient in actual occupation leads to a global row-budget limit and hence cannot carry the LSP tag. Changing non-sparse masks remain outside its premises.

1. Obtain one dual-density patch or a paid conditional crossing trace for the ACTUAL sharp failure law. Weighted L2 on measurable covariance-level sets does not by itself give an open patch. Finite crossings, atomless velocities and generic Fourier/fractional regularity do not supply the missing trace.
2. Test whether the sharp field's near-binary/source/contact package yields a POST-LIMIT or scale-selected posterior criterion. Raw prelimit coefficient approximation is being tested by microscopic implantation; do not silently identify it with the limiting relaxed control.
3. Source geometry: exploit persistent stable production, beyond finite-jump branching or first-moment equations. Test whether a weaker L1 mass-coordinate chain rule plus diffuse jumps can replace L2; no such result is established.
4. Counterprobe: investigate actual geometric-shell focal laws and local density losses while retaining all reset terms and a common compensator. Countable endpoint singularities do not constitute an all-time tag.
5. Earlier alternatives remain open: critical changing-reset-law predictor/UI at the FRTC scale, or payment of the original positive-horizon mixed reveal current.

NEXT_ACTION: finish scope audits of HCO/DHO; execute the local-density/conditional-rank and sharp-law posterior probes above. The proper-class theorem is a milestone, not a replacement target or a reason to stop.

## Preservation and actual work state

Root owns checkpoint/overview/index. Active workers: row_budget (sharp-family microscopic implantation), rank_trace (density/rank trace), counterprobe (actual density counterprobes), source_geometry (persistent source and weak-density chain rules), audit_row (new obstruction audits). Their completed and active sources are locally present. Main's newer results and all historical proof sources remain in the branch base tree. The user's earlier decision to leave 24 binary archive pieces unuploaded is preserved: no retries or renewed request. No binary recovery is part of this continuation.

This is an ACTIVE milestone, not a terminal handoff. First milestone 64e148355540082a9a59cdc8975a87869bdc29a4 was pushed successfully at 16:16:50Z. New material is being saved in a second milestone; confirmed task-file commit status is recorded in execution_window_20261028_8h_b.md after each confirmed push. The new fixed deadline remains 23:32:15Z.
