# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new 28 October research window ACTIVE. No complete unrestricted proof or admissible counterexample.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main recovered at c9bd7fc1d7afb73c2c043b6b29c30d2e0bdc5360, base tree 2f261604209e6c67201995592942fd778e2c6174. Local selected-source workspace: /workspace/scratch/5d216bf2744e/nonlocal_kinetic_KrylovSafonov. There was no pre-existing local checkout or working change. GitHub connector supplies reads and ordinary base-tree commits with expected-head non-force ref updates; unmaterialized files must be retained. GIT_SYNC: COMMIT_AND_PUSH. No AGENTS.md in the complete 2161-entry recovered tree. README.md remains the established overview, SUMMARY.md the source index.

EXECUTION: AUTO; NEW authorized budget 8 hours, orientation included. First observed clock 2026-10-28T09:07:34Z; FIXED DEADLINE 2026-10-28T17:07:34Z. The explicit eight-hour budget controls over the four-hour template wording. Do not extend this deadline across resumptions. Earlier windows stay closed. See execution_window_20261028_8h_a.md.

## Exact authoritative target

Authoritative source: launch_message.txt. The complete marked block below was compared byte-for-byte with that file and the inherited checkpoint at orientation; it includes the original encoded spaces.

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

Prove the displayed Euclidean interior Hölder estimate for every fixed d>=1, s in (0,1), and 0<lambda<=Lambda, uniformly over the specified measurable increment-even kernels and bounded classical solutions. Its negation requires one fixed parameter tuple for which every alpha in (0,1) and finite C fail for some admissible kernel and solution. Increment evenness is not source–receiver symmetry. Retain the full receiving-velocity domain and essential source/exterior norms. No coefficient continuity, coercivity, small contrast, factorization or geometric regularity may be silently added. Saved classical interfaces use locally C1(t,x), C2(v), compact-continuous derivatives; a broader conditional-PV interpretation is not automatically covered.

## Established frontier recovered

These are navigation claims; inspect the linked statements and proofs before a load-bearing use.

- Near-local exact-target band: near_local_exact_target_corollary_20261026b.md and near_local_chain_fresh_audit_20261027a.md. For fixed d,lambda,Lambda, the estimate holds for s sufficiently near 1; threshold existential and contrast dependent.
- Small-contrast exact-target regime: small_contrast_holder.md (7aef75dccbcd68275be69ba320bcf6bf25f04c4b), with full audits small_contrast_holder_audit.md (140846a8facdb28d190459830405740007db4e03) and small_contrast_independent_audit.md (4176efe66d8c2d2ed047a287c9c049930e76fc2f). At every order/dimension, sufficiently small (Lambda-lambda)/(Lambda+lambda) gives the target estimate for unrestricted measurable radial/base dependence. The full proof and independent audit were recovered during this window; this is an inherited result, not a new discovery.
- All-order proper Hilbert-factor class: hilbert_factorization_holder_corollary_20261027a.md and hilbert_factor_holder_closure_independent_audit_20261027a.md. Constants additionally depend on the bounded factor norm R_H; original ellipticity does not bound it.
- Exact two-sided viscosity/classical approximation and open good-parameter set: two_sided_classical_viscosity_approximation_20261027a.md; good_parameter_openness_liouville_equivalence_20261027a.md. Quantitative continuation can degenerate; no closedness result.
- LSP: limiting_spatial_label_partition_20261027a.md. Sharp target failure yields one actual conservative stable-comparable kinetic law, a nontrivial immutable binary I, and one Borel chi with I=chi(t,X_t) for dt x Q-a.e. Both tagged occupations share one forward coefficient. No Markov uniqueness is inferred.
- FGR/FSD/CPO: equivalent finite Gaussian resets retain that same label; tagged Gaussian-observed actual/free error is C_T[q^(-sigma)+q^(-1-sigma)r^(-sigma)], sigma=2s. Positive observed risk persists even at r=L q^(-1-1/sigma), fixed sufficiently large L. Unsmoothed overlap remains unproved. Sources: finite_gaussian_reset_equivalence_20261027a.md, fast_reset_free_semigroup_duhamel_20261027a.md, critical_prefactor_reset_overlap_20261027a.md.
- Original full jump energy and original-jump renewal bounds are preserved in research/2026-10-28/manuscripts/all_order_kinetic_compactness.tex and its AUDIT.md/FRONTIER.md. They do not by themselves supply young-age or changing-law traces.

## New-window mathematical progress (active second milestone)

See research/2026-10-28-window/README.md and its indexed proof/audit files.

- EAD/EDH extend all-order Hölder regularity to k=<b,c>+r with bounded Hilbert factor norm R_H and uniform square-Dini remainder norm integral_(|w|<1)|r|²|w|^(-d)dw<=D². Constants additionally depend on R_H,D. A sparse-annulus example proves strict enlargement of the previous coefficient class. Separate entropy and closure-interface audits found no new gap; inherited HHC geometry is explicit.
- CHX strengthens little-critical hyperplane exclusion to every finite critical spatial C^(1/(1+sigma)) norm, even a finite liminf modulus along one scale sequence. Root reconstructed the rare-jump conditional escape and upward-martingale step. The compact-family tube/determinant extension has passed a separate scoped reconstruction. No Borel-field regularity is inferred.
- PRE proves exact leading actual reset path entropy (1+sigma/2)qT log q+O(qT) and loss of uniform likelihood integrability. PET localizes a necessary concentration to the actual time/position occupation: its relative entropy must grow at least c log log q. A subsequential o(log log q) projected upper bound, suitable relative Lp bound, or relative UI would close the trace; these remain unproved.
- MC gives an actual short-time obstruction to pure square-root source payment of the mixed current; it does not refute fixed-time closure. Finite-band homogenization is legal but its available scale/likelihood certificate is incompatible.
- EAO disproves the proposed blanket finite-weight-approximation inference for one fixed prior/kernel. SLP and MKF rule out concrete slowly vanishing stationary and finite-end-state kinetic front counterexample architectures; neither is a target counterexample.

Additional results after the first pushed milestone:

- SMT preserves the exact MRP clipped near-binary source and full energy budgets under arbitrarily fast finite sign thinnings, with constants independent of removal rate. The proof first uses the UNCLIPPED martingale and pointwise overshoot envelope under the new law, then Tanaka clipping. It removes the earlier old-law source-transfer premise, but does not pay the retained inward current. Separate audit: entropy_approximation_sharp_martingale_thinning_audit.md.
- OJS conditions on a deterministic-intensity selected ORIGINAL jump skeleton and retains residual compensated martingales by orthogonality. Its ballistic barycenter and covariance formulas do not imply endpoint density; causal time-integrated use remains open.
- WGC/CDG exclude whole-occupation velocity graphs with spatially continuous (or in d=1 cadlag) sections and Borel time. ICG/ACT extend critical graph exclusion to transverse regularity under an affine spacetime clock; transformed kernels lose evenness but have cutoff drift O(h^(2-sigma)). None applies to an arbitrary Borel singular carrier without its required trace or regularity.
- WVP proves an unconditional weighted conditional-variance balance and cubic commutator budget, with quantitative approximate-graph consequences. VSF exhibits exact singular-source/ac-flux compensation for that nonlinear functional in a finite-reset model; that model has no stable lower bound and is not a target counterexample.
- PFS/SDL give actual projected reset score/Fisher identities and a defect-localized risk derivative; the available critical-scale derivative bound is nonintegrable. AEC proves the required projected entropy bound only for deterministic additive kernels and bounded initial states.
- RRM supplies a single global operational-law realization for bounded C2 Riccati Pucci profiles. REX/ROS give uniform explosion and actual overshoot estimates. MFO's moving backward center cancels the large drift, permitting an ordinary nonlocal PARABOLIC estimate and excluding all such profiles for every 0<sigma<2, without tail traces. Root reconstructed MFO and independently opened its exact primary corollary; fresh separate audit is tracked in the source index.
- OSD direct time-erased spatial domination and its pointwise temporal-label-trace extension, and CAO conditional open-region elliptic overlap, are new candidates being independently checked. Their extra hypotheses must not be discarded.
- The older stationary_holder.md already proves the full stationary d=1 restricted theorem at all orders and arbitrary contrast. Its complete inherited audit was recovered; no new stationary target theorem is claimed from rediscovering its crossing mechanism.

All new filenames in this list are within research/2026-10-28-window unless an older root-level filename is specified. The source/hash index and corresponding audits identify exact reviewed versions. Active candidates may change after this snapshot.

## Third milestone: actual conditional noise and exact obstructions

- APH/PSH prove the exact all-order Holder bound for f=F(a t+b.x,v), uniformly in the affine phase, in every velocity dimension. General t,x dependence remains open. Independent audits accompany both proofs.
- KES constructs, at one prescribed final time, two actual stable kinetic laws for the SAME even coefficient and SAME smooth compact product initial density, with singular spatial marginals, at every order and every strict contrast. Its nonkinetic antecedent was freshly reconstructed. KPD proves strictly positive smooth spatial densities at every preterminal time for these particular constructed laws. KFE therefore refutes a generic fixed-endpoint projected reset entropy/UI assertion, not the time-averaged PET criterion or the LSP all-time label reduction.
- CAO conditional covariance overlap on an open uniformly elliptic spacetime region and OSD original-law time-erased spatial domination have now passed separate audits. TFS gives actual tagged full phase support, forcing essential covariance degeneracy in EVERY open spacetime ball if LSP fails. TEO excludes pointwise temporal traces; TCK isolates an unpaid conditional crossing-time UI premise.
- MGE/MEX/MRE exclude monotone and one-sided-Lipschitz velocity relations at each positive deterministic time, including partial Borel carriers and multivalued relations. The extension and relation steps have separate audits. Arbitrary Borel graphs do not have the required geometric decomposition; inherited COG remains an obstruction.
- NVC gives an actual natural-scale CONDITIONAL incoming-square plus fresh-variance lower bound in dimension one, sigma>1. BQP gives an independent generator proof, near-identity retention on short windows, and all-dimensional/all-order conditional matrix production with heavier observation tails. These estimates retain the ACTUAL predictable coefficients, do not freeze future laws, and explicitly use bounded jumps after the legitimate suppression reduction.
- SOC gives an actual FREE-law all-time separated-label example with full support, exponential moments, zero moment-current divergence, and an averaged covariance lower bound c r^a for arbitrarily small a>0. Thus averaged covariance, even stronger than NVC's consequence, cannot alone close the problem. SOC lacks stable lower noise and does not satisfy NVC/BQP's positive conditional source. NVC's earlier proposed averaged route was corrected.
- TBR proves an exact temporal affine-regression entropy identity with positive collision production and no kernel covariance term. Its transport error is currently bounded by C log(1/r) F_r/r. The complete scoped audit found no gap, but that error is NOT paid by the available logarithmic label-risk estimate. Higher fixed polynomial degrees have a paid collision inequality, with unclosed transport/degree passage.
- POF sharpens the inherited full-kernel, all-order occupation Fourier estimate using a free Poisson corrector and a uniform-center velocity slab estimate. It has a complete independent audit. Fourier decay is not absolute continuity. Paired and multifrequency OU calculations are restricted model probes, not target constructions.

See root_third_results_audit.md in the current-window directory for the root's exact reconstruction scope and remaining interfaces. File hashes and all individual audits are in its SOURCE_INDEX.md and manifest.json. No claim here silently upgrades a proper-class theorem to the unrestricted target.

## Fourth milestone: scale-window Holder theorem and rank trace

- SLW now proves the exact estimate under one deterministic even increment baseline a(w) and common envelope e(w), with a fixed square budget B on EVERY logarithmic radial window of a sufficiently large structural length L_*. Total square budget may be infinite. SAH is its infinitely-many separated rough-band corollary. FMA/SBA provide exact-source classical approximation inside the fixed increment interval, followed by EDH and same-time Liouville. Two independent SLW audits and three narrower SAH/SBA audits found no new gap. These are proper coefficient classes, not the unrestricted target.
- TSR gives a full time-frequency causal actual-shell response; LAR recursively chooses new scales after each old Borel head to make actual spatial occupations L1 Cauchy. Old source changes are retained. FCO shows why uniformity over changing old heads is false. FTO sums tails for one fixed LlogL source; uniform entropy-density integrability is still needed for families. SVI identifies the limiting coefficient for Borel time/space and continuous-velocity blocks, not arbitrary Borel velocity dependence.
- FPS/FPL give a centered actual full-posterior Shannon budget with logarithmic defect refinement. Optimized transport loss still scales like r^(-sigma/(1+sigma)); the available logarithmic spatial label trace does not pay it. LVE and the initial-time sharpness probes retain their exact diagnostic scopes.
- CBL excludes a general all-time Borel spatial tag in dimension one under WHOLE mass/current rho,j in L2_loc. CDF rank is locally AC; the immutable full-support binary rank partition forces constant rank, then constant velocity, contradicting stable production. The density premise is unproved generally. A dual-Lp extension is saved separately. Finite pair crossing count alone is insufficient: singular BV rank paths occur in free examples.
- PSM excludes position itself being strong Markov in the stated filtration for a kinetic law with genuine jumps. Phase Markov or a dt-a.e. graph does not imply that premise. Reverse dissipative representation adds no missing sticky/OSL selection.

See research/2026-10-28-window/root_fourth_results_audit.md for exact root reconstruction scope, proof hashes and completed separate reviews. All candidate and diagnostic hypotheses remain in their original sources.

## Active mathematical obligations and workers

1. Root and entropy_approximation: extend SLW's global-envelope compactness to per-base row budgets while preserving the original coefficient controls. A restart-uniform actual entropy/occupation argument is being tested; no result is claimed before the full law/class passage and communication lemma are checked.
2. label_rigidity and mixed_current: derive CDF-rank Lusin-N or conditional crossing-time absolute continuity from the actual stable source without assuming rho,j in L2. Finite crossing counts or negative Sobolev bounds do not by themselves suffice.
3. reset_trace: test time-dependent deterministic restricted endpoints. The phase-only envelope route must still pay the temporal derivative and nonlocal integrability steps; arbitrary measurable-time viscosity stability is not assumed.
4. counterexample_probe: test dense moving focus-time constructions, retaining actual restart/conditional phase laws and one common coefficient. One-time endpoint singularity is insufficient.
5. Preserve the earlier exact alternatives: a changing-reset-law predictor at the FRTC/CPO scale or payment of the original fixed-positive-horizon mixed reveal current. None follows from endpoint smoothing, averaged covariance or a frozen prior.

## Preservation and constraints

The full previous checkpoint is checkpoint_before_20261028a.md; no supporting mathematical source is discarded. The 28 October manuscript integration and all existing source indexes remain intact. The user's earlier decision to leave 24 binary archive parts unuploaded remains binding: no retries or renewed approval request. This continuation concerns mathematics and ordinary text/code research artifacts.

## Next action

Continue the row-wise long-window compactness/actual restart-entropy argument in parallel with stable CDF rank traces and dense-focus counterprobes. The new SLW theorem is complete in its stated proper class. The unrestricted all-time label, critical changing-law trace and original mixed current remain open. Do not reintroduce global-envelope, whole-density, position-Markov or conditional-independence assumptions silently.

## Latest remote and timing record

Last verified pushed main before this fourth snapshot: 4cc06c464ce86ca20b9f21237f31478907f358bc, tree 43ccf1cf1291eb5e8ce94b770b54b6712767d8aa. This snapshot is being prepared by a non-force expected-head update, preserving unmaterialized remote files. At 14:12:27 UTC, measured elapsed time was 5:04:53. Work remains ACTIVE; no execution boundary has occurred. The fixed deadline is still 17:07:34 UTC.

