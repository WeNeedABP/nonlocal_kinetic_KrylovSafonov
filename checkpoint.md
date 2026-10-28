# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; new 28 October research window ACTIVE. No complete unrestricted proof or admissible counterexample.

## Repository and execution

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main recovered at c9bd7fc1d7afb73c2c043b6b29c30d2e0bdc5360, base tree 2f261604209e6c67201995592942fd778e2c6174. Local selected-source workspace: /workspace/scratch/5d216bf2744e/nonlocal_kinetic_KrylovSafonov. There was no pre-existing local checkout or working change. GitHub connector supplies reads and ordinary base-tree commits with expected-head non-force ref updates; unmaterialized files must be retained. GIT_SYNC: COMMIT_AND_PUSH. No AGENTS.md in the complete 2161-entry recovered tree. README.md remains the established overview, SUMMARY.md the source index.

EXECUTION: AUTO; NEW authorized budget 8 hours, orientation included. First observed clock 2026-10-28T09:07:34Z; FIXED DEADLINE 2026-10-28T17:07:34Z (10:07:34–18:07:34 CET, Europe/Zurich). The explicit eight-hour budget controls over the four-hour template wording. Do not extend this deadline across resumptions. Earlier windows stay closed. See execution_window_20261028_8h_a.md.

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

## Active mathematical obligations and workers

1. Reset trace: for the ONE LSP failure law, find q_n→infinity and observation predictors whose squared label error tends to zero at a permitted FRTC/CPO scale. Root worker reset_trace studies actual finite-intensity perturbations and retained prelimit information.
2. Spatial rigidity: exclude arbitrary Borel conserved spatial labels using actual stable dynamics, without assuming conditional hyperplane regularity. Worker label_rigidity studies occupation currents and equivalent controls.
3. Mixed current: pay the fixed-positive-horizon mixed label-reveal current in standard_unrevealed_future_copy_balance_20261027a.md and finite_scale_mixed_current_reduction_20261027a.md. Worker mixed_current studies this on the original evolved law; microscopic terms are already paid.
4. Root: audit interfaces, investigate fixed-law young-reset information and changing-law trace rates, maintain exact target and preservation.

Fixed-q recent-reset UI/entropy would imply projected absolute continuity in the recorded class, but alone would not prove overlap or the changing-q predictor. Fixed-law equivalence, strong path approximation and Frostman control alone have scoped counterexamples. Generic nonkinetic common-generator mixing fails; that example is not a kinetic counterexample. Do not repeat these failed implications without new actual-generator information.

## Preservation and constraints

The full previous checkpoint is checkpoint_before_20261028a.md; no supporting mathematical source is discarded. The 28 October manuscript integration and all existing source indexes remain intact. The user's earlier decision to leave 24 binary archive parts unuploaded remains binding: no retries or renewed approval request. This continuation concerns mathematics and ordinary text/code research artifacts.

## Next action

Use the strengthened actual sign-thinned family and selected-jump conditional martingale identities to test a time-integrated label-overlap estimate. Audit temporal-trace exclusion and conditional elliptic overlap, keeping their extra premises visible. Continue the exact projected-likelihood/young-age trace and fixed-time mixed-current obligations. The next counterexample probe is the vector planar profile and its two-halfspace gluing interface, not another one-dimensional Riccati variant.

## Latest remote and timing record

Last verified pushed main before this snapshot: 2fb39fd63cbbafc34299ab6d2aa6e65b99a80ed5, tree d5a67d89c8de80a465634a8d12e4d5b94883bcdc. This second snapshot is being prepared with an expected-head non-force update and will preserve every other remote file. At 10:54:13 UTC, measured wall-clock elapsed since launch was 1:46:39. Work is ACTIVE; there is no execution boundary and the fixed deadline remains 17:07:34 UTC.
