# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED; 28 October research window CLOSED at its fixed deadline. No complete unrestricted proof or admissible counterexample.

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
- Inherited radius-independent angular class: angular_holder.md (62e895a2a7d0db0982908ac9bca8ee460b641e0c), angular_entropy.md (afbb41377b07fb255b50a9f6ea2f25b41e82cfcc), and angular_audit.md (c4560d6a4d86244798ea656d32cccffdffa9fd01). Arbitrary measurable base/direction dependence is permitted; radial dependence is excluded. The saved manuscripts also prove finite radial fields with constants depending on their number, and a direction-indexed Hilbert class. These are distinct from the global single-label HHC class and were recovered in full scope during this window.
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

## Fifth milestone: optimized radial variance and independent proof routes

- RWV proves the exact classical estimate if, on EVERY sufficiently long logarithmic radial window, each base row has bounded total radial variance B after subtracting its direction-wise radial mean. The mean may depend arbitrarily on base, direction and window; angular roughness is unrestricted. Constants and the required window length depend on d,sigma,lambda,Lambda,B. The original hypotheses do not supply B. Complete supporting sources: entropy_approximation_radial_window_variance_holder.md, original_classical_angular_row_budget_realization.md, and entropy_approximation_angular_remainder_entropy.md. Full and scoped independent audits found no new gap.
- OCM/AOC build actual martingale laws DIRECTLY from original classical failures. Fixed-lambda micro cutoffs pay all PDE null sets; only eventual compact-annulus budgets are preserved before the limit. Paired angular/kernel weak-star controls, lower semicontinuity and predictable barycenters give the global limit budget. Each alpha is held fixed through STF/realization before the separate outer alpha-to-zero LSP passage. The original control pair survives removal of J; -J/nu is a deterministic correction with zero posterior variation.
- ARE combines inherited directional cross-scale variance with EAD's actual square-remainder payment on ONE smoother and prior. Conditional deterministic restart entropy and tagged full support exclude the limiting spatial label. A deterministic locally-L1 time envelope for the pathwise budget also suffices (TBE); finite unconditional expected budget alone is not asserted sufficient.
- RWL and OWV are the scalar row/window versions. ASV provides a separately audited fixed-alpha PDE proof through bounded L1 residuals and a rank-two cutoff entropy representation. TPC/TET/TSL separately handle arbitrary measurable physical-time dependence in common phase-independent increment envelopes, using distributional sequence closure and time-averaged coefficient intervals.
- Actual pair concentration and fractional rank regularity now hold at EVERY order, using the inherited velocity-slab barrier and a test-only tail subtraction for bounded-jump laws. They do not imply rank AC or Lusin-N. CDF density/trace criteria and their exact unpaid premise remain explicit.
- Buffered focal constructions produce any finite prescribed chronological singular endpoint schedule, or an increasing sequence to one accumulation, under fixed common ellipticity bounds. Every non-focus spatial law remains equivalent to Lebesgue. Dense refinement lacks uniform carrier-tightness and a common identified limiting generator; collapsing total focal time converges to the free law. No all-time classifier or classical target counterexample is obtained.

Root fully reconstructed the OCM/AOC, RCE/ARE, RWV, and TPC/TET interfaces; exact scope and source versions are in research/2026-10-28-window/root_fifth_results_audit.md. The angular baseline theorem was inherited and is not counted as new. The new result is its radial-variance/remainder extension and the long-window compactness theorem.

## Sixth milestone: radial channels and conditional entropy closure

- CWH, `entropy_approximation_channel_window_holder.md` (18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04), proves the EXACT classical estimate under a bounded square approximation budget on every sufficiently long logarithmic radial window, relative to deterministic radial channels of bounded total shell complexity. Channel geometry is shared by all base rows on a chosen window; jointly measurable bounded labels may vary arbitrarily with base and direction. Geometry may vary across windows and coefficients. Full fresh audit c2b38e559a6f92ea1d15acb3a7e87bd4244e8bdb found no new gap. The original ellipticity hypotheses do not supply this complexity bound.
- UCE, `uniform_conditional_entropy_closure.md` (c62c68e07c0ff1aea103ba2bf5902daa6be474ae), removes the need to preserve reference geometry. At FIXED auxiliary smoothing, expanding-window and microscopic-cutoff errors vanish in the original-classical sequence. Conditional occupation entropy passes by convex lower semicontinuity, then smoothing is removed. Rare past events use L1 cylinder approximation with no probability loss in the final entropy constant. Finite-channel suppression transfers the bound by an exact conditional exp(qh) likelihood. The procedure is repeated in the outer alpha-to-zero limit. Fresh UCE audit 7f99515e1f980d1b89c043e311ae26df8fe96a0f and the full CWH audit check these interfaces.
- RCH, `radial_channel_entropy_extension.md` (2a76edc3f9e01af8677fdbdc7f11df06e2387a6f), proves the actual entropy input for arbitrary deterministic channels whose stable shell costs have finite total. It includes nonperiodic bounded-length logarithmic tilings. Independent audit 58c9fa169ca3842e5411bbe12e82153be666093c checks the analytic result and the quantitative limitation: N orthogonal unit-log coefficient labels require channel complexity growing linearly in N at fixed amplitude and bounded approximation error. This is a method/class obstruction, not a target counterexample.
- LPW separately proves the log-periodic/window theorem, uniformly over one global period 0<P<=P0, with angular homogeneity as the zero-period limit. LPE's atomic geometric-channel entropy and LPR's explicit paired-control closure have independent full audits. The chosen sufficient window is longer than P0; shorter windows admit arbitrary coefficient extensions and cannot be used in a circular periodization argument. The explicit periodic proof is retained independently of CWH/UCE.
- WSB gives the exact optimal row k_B=Lambda-min(Delta,tau h), h=(delta_w G)^+|w|^(-sigma), under a fixed critical L2 budget B. Its relevant error is the Pucci debit MINUS the available supersolution slack. A fixed-B exponential-Orlicz residual estimate would pay comparison under the SAME actual law. This estimate is NOT established for unrestricted sharp failures. The optimization and conditional implication passed fresh audit.
- CPT identifies the rank-trace obligation as uniform integrability of conditional mollified rank derivatives on FIRST-PATH TIMES TIME. Even a uniform L-infinity bound for averaged Rice densities is insufficient, by an exact full-support singular free-law example. RDM retains actual stable production in dq_r=p_r(X)dV+partial_x a_r dt, but its nonlinear transport term remains unpaid.
- LRO constructs one actual deterministic log-periodic law with smooth one-color fields having small actual source variation and energy but arbitrarily large scalar-stable replacement error. The Fourier-measure proof is explicit. It has no nontrivial two-tag sharp anchors and no bounded pointwise source; it is not an admissible target counterexample. Adaptive-scalar and bounded-jump refinements are separately saved.

Root's full reconstruction scope and the exact remaining obligations are in `research/2026-10-28-window/root_sixth_results_audit.md`. Complete proofs, audits, diagnostics and provenance are preserved. No proper-class result is silently promoted to the unrestricted theorem.


## Final research probes before the fixed boundary

The unrestricted target is still UNRESOLVED. AMV proves a vanishing actual replacement response for additive Haar dynamics using 1<p<2; AAP extends this to arbitrary initial velocity laws, deterministic time-dependent additive actual kernels and predictable bounded increment-even comparison rows at a fixed positive horizon. These are velocity-only, additive-law calibrations, not the full variable-coefficient theorem.

IPB constructs intrinsic nested posterior bands under ANY actual tagged prior. Their L^(4/3) norms sum to O(alpha^(1/6)) at the sharp color/modulus scale. The physical compensator and BETWEEN-TAG coefficient-reveal commutator remain unproved; within-tag observation BDG does not pay either. ARO's all-order actual one-color replacement obstruction lacks the exact unclipped profile martingale and two-anchor package, so those extra structures are the next necessary inputs.

In dimension one, IPR identifies a sufficient inverse-pressure initial/flux budget giving conditional rank-derivative L^(8/7), hence the rank trace. Its initial inverse pressure, third-moment flux and boundary passage are open. IPH's checked blur identity leaves a weighted fourth-moment debt and does not close these estimates. TAC refutes static conditional-Bessel shortcuts; a later wrapped finite-band current candidate remains UNVERIFIED.

Root read/reconstructed these claims and their precise limitations in research/2026-10-28-window/root_final_frontier_reconstruction.md. The immediate executable action is to use FMC's fixed positive horizon and finite annulus under the ORIGINAL law, retaining the exact unclipped profile martingale and both anchors, and bound its signed coefficient-reveal response by IPB plus a separately paid between-tag commutator. The WSB positive debit after PDE slack is the equivalent concrete selector route.

## Final audited interface

BCI, finite_annulus_binary_current_interface.md (285ea5ffaa043239b39d03eff8d15cad518e093a), has independent audit 07e391b3fe4460c686c031d6f164b2b61351c105. Its exact original-law current is integral p[2 Cov(F,k|O) delta m-a(delta m)^2]. Bounded near-binary fields reduce to the binary current at FIXED positive smoothing and a FIXED finite annulus, by actual-prior tightness. The surviving coefficient covariance is BETWEEN tags and is absent from within-tag IPB bands. Root FFR9 additionally proves fixed-prior/fixed-annulus positive-current vanishing as smoothing tends to zero, with an explicit Bayes-variance bound; neither a uniform rate nor the infinite-activity cutoff passage is paid.

PBS (f27a707eba087559b69cc05cc57cd6f65b8201c5), audited 98d89d90a8f51792da59ab0ee6717e6b26407196, saturates only the older L2 Besov certificate. Actual additive response still vanishes. IPB and IPH now have fresh audits cbcc579230b38df6bd9724bcd4929c83628a6093 and 92ea38ccb07b9ef74ad80d23866d9e80fa57c0a6. The spatial kinetic additive extension remains conditional; the wrapped centered-current candidate remains UNVERIFIED.

## Unresolved mathematical obligations for the next authorized continuation

1. Root/reset_trace: test WSB's fixed-budget weighted residual against the SPECIAL sharp failure family, retaining both anchors and actual PDE slack. Smooth selectors need not belong to angular or bounded-period classes; simple moving-cutoff certificates degenerate.
2. mixed_current/label_rigidity: investigate the exact nonlinear transport term in the actual rank-derivative identity. Product-space conditional UI, not averaged crossing density, would close the trace. Retain actual stable production and the physical-time initial tag.
3. entropy_approximation and child: audit and finish the general channel-window entropy route, then test whether the two-anchor failure structure controls ACTUAL posterior radial complexity beyond the coefficient-only RCH lower bound. Small one-color source/energy budgets alone do not pay scalar replacement.
4. counterexample_probe: independently audit the newest composition and actual-law obstructions. Dense focal refinements still require quantitative carrier tightness and a common identified limiting generator; vanishing activity converges to the free law.
5. Preserve the earlier alternatives: a changing-reset-law predictor at the FRTC/CPO scale or payment of the original fixed-positive-horizon mixed reveal current. None follows from the new proper-class theorems, endpoint smoothing, fractional rank regularity or a frozen prior.

## Preservation and constraints

The full previous checkpoint is checkpoint_before_20261028a.md; no supporting mathematical source is discarded. The 28 October manuscript integration and all existing source indexes remain intact. The user's earlier decision to leave 24 binary archive parts unuploaded remains binding: no retries or renewed approval request. This continuation concerns mathematics and ordinary text/code research artifacts.

## Next action

Apply WSB's explicit optimized selector to the normalized TWO-ANCHOR sharp failure family and estimate the positive debit after subtracting its PDE slack, with a fixed structural budget. Alternatively close CPT's conditional/product-space rank trace using RDM's actual stable source and its nonlinear transport cancellation. The new CWH/UCE theorem and its actual entropy interfaces are established in their stated proper class. No uniform radial complexity, required conditional trace, or fixed-horizon current payment follows yet from the original hypotheses.

## Actual execution boundary and preservation

The fixed eight-hour research deadline was 2026-10-28T17:07:34Z. Boundary observed at 2026-10-28T17:07:37.131287+00:00, measured wall-clock elapsed 8:00:03.131287 from 09:07:34Z. New mathematical investigation stopped at this boundary; subsequent operations only preserve the completed work. No complete unrestricted proof or admissible counterexample was obtained. No background continuation is claimed.

Last previously verified pushed main was 9d7415af98048238dc3baca60245e17e4738aa60, tree 4cab3dc0873f180c6f27d1dd9eaeb1ac3d718a4e, read back 16:59:04Z. It saved the 33-file seventh snapshot. This final closure snapshot preserves all later source/audit notes and indexes as an ordinary child commit with an expected-head nonforce update. The final commit identifier and remote verification are reported in the user-facing completion message; a commit cannot contain its own identifier. Unmaterialized repository files are retained through the full base tree.

NEXT EXECUTABLE ACTION: start with FFR8--9 and BCI, fix the positive observation horizon and finite receiving annulus under the ORIGINAL sharp-profile law, and estimate the binary between-tag coefficient covariance using the exact unclipped profile martingale and both anchors. Supply a quantitative bound that survives the coupled smoothing/infinite-activity limit. Alternatively prove WSB's positive selector debit after PDE slack, or in d=1 the explicit IPR initial inverse-pressure and cubic-flux bounds. None follows from the presently established proper-class theorem or static information estimates.
