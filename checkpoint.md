# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. No complete full-target proof, counterexample, or full-target audit packet exists.

REPOSITORY: /workspace/scratch/e153a3c4283f/nonlocal_kinetic_KrylovSafonov; lukasniebel/nonlocal_kinetic_KrylovSafonov; main; GIT_SYNC COMMIT_AND_PUSH. Canonical upstream https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov.git. No pre-existing local checkout or user changes were found. Selected source files were materialized from d6bad21a0c0023af9102b8f5b9270936961c94df; all unmaterialized files must be preserved by base-tree commits and expected-head, non-force updates. Initial base tree bec4ad106a9fb358b44fa1bb1facca0534b7fb13. The exact target source is launch_message.txt; the marked copy below was byte-compared.

## EXACT_TARGET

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

## CONTRACT

Prove the stated Euclidean interior Holder bound for every stated kernel and bounded classical solution, with constants depending only on d,s,lambda,Lambda; or refute it at one fixed parameter tuple for every positive exponent. Increment evenness is not pair symmetry. Exterior velocity data are bounded on the entire strip. No radial regularity, small contrast, phase representation, or packing assumption may be added to the target. Existing PDE partial proofs use local C1(t,x)/C2(v) classical tests, compact-continuous derivatives, essential norms, and bounded measurable exterior values; no broader conditional-PV interpretation is silently covered.

## EXECUTION

NEW window explicitly authorized by this launch. Observed start 2026-10-25T20:31:28Z; FIXED DEADLINE 2026-10-26T00:31:28Z. User time: 25 October 21:31:28 to 26 October 01:31:28 Europe/Zurich. Includes orientation. Preserve this deadline on every resumption. AUTO with actual parallel workers and tools; no separately measured active-compute duration. Prior windows are historical. Current record execution_window_20261025_4h_c.md. This is a live milestone, not an execution-end claim.

## ESTABLISHED_BASELINE

README.md is the established concise overview; SUMMARY.md indexes scoped claims and frozen hashes. Existing strongest target-shaped proper-subclass results: small_contrast_holder.md; angular_holder.md; spatially_homogeneous_holder.md; affine_phase_holder_all_dimensions.md; finite_hyperplane_phase_holder.md; affine_phase_packed_switching.md. Read their exact hypotheses and separate reviews before reuse. None covers unrestricted kernels.

Full-class many-copy spread and phase-area estimates, convex tangent transfer, actual directional approximants, critical pair entropy and bounded convex spread entropy are indexed in SUMMARY.md. Critical pair/spread entropies retain an unproved signed physical transport bound; conditional_holder_bridge.md converts projected occupation to oscillation decay and Holder only once that premise is supplied. Approximation/source admissibility and limiting order are separate load-bearing interfaces.

## CURRENT_WINDOW_CHECKED_PROGRESS

SNT: spread_metric_negative_type_20261025c.md proves a CND rational-power kernel and its frozen-many-copy specialization, giving a favorable full-feature quadratic MHP transport sign at constant mass and mean. Whole separate review: hilbert_spread_transport_audit_20261025c.md. It does NOT sign the nonlinear higher-copy circulation.

HSR: hilbert_transport_sign_reversal_20261025c.md proves exact nonlinear k1 negativity at constant mass/mean and strict opposite sign for constant-variance Gaussian posteriors with varying mean. Both signs grow with spatial frequency while local entropy transport and pressure stay bounded as specified. A fixed scalar multiple of this primitive alone cannot close a universal instantaneous estimate. Same complete separate review as SNT.

MMP: mass_momentum_hilbert_correction_20261025c.md constructs J=<b,H log(1+1/m)> on a spatial torus for bounded-jump forward laws. Its endpoint is paid by physical length and second moment; collisions leave its mass/momentum variables unchanged. Exact derivative supplies the needed mean half-derivative at constant density, but variable-density commutator, pressure pairing, and low-spread/high-density coefficients remain. Whole review mass_momentum_hilbert_correction_audit_20261025c.md.

ARI: actual_law_radial_information_obstruction_20261025c.md upgrades the frozen radial-label obstruction to actual full kinetic laws, one fixed smooth compact probability seed, uniformly bounded evolving densities, and physical-time diagonal label energy >=cTN. Its shells preserve Lebesgue measure exactly. Complete separate review and small-repair recheck: actual_law_radial_information_audit_20261025c.md. This refutes one unsigned information closure, not the target or spatial occupation.

PAS: phase_area_singular_law_obstruction_20261025c.md gives a null-supported spatial law with exactly the same full inverse-phase-area moment finiteness table as smooth spatial data, even with bounded velocities. Whole review phase_area_singular_law_audit_20261025c.md includes smooth approximants with uniform fixed-exponent moments but no projected UI. Actual dynamics/selection information is necessary; no kinetic counterexample is claimed.

## SECOND_MILESTONE_PROGRESS_AND_CANDIDATES

PSM and PMS are now separately reviewed: phase_area_supermartingale_20261025c.md and phase_area_measure_state_20261025c.md, with corresponding *_audit_20261025c.md files. They give actual coupled-population supermartingales and measure-state contraction respectively. The degree-N energy contracts under killing/restriction; posterior normalization costs p^(1-N). Iid marginal transfer is not an iid-path Doob theorem, and spatial reselection remains unpaid.

MCO is now separately reviewed: many_copy_hilbert_circulation_obstruction_20261025c.md and many_copy_hilbert_circulation_audit_20261025c.md. Explicit two-scale posterior loops give both unbounded instantaneous nonlinear higher-copy MHP transport signs at constant mass/mean for every k>=2 and 1<sigma<2. Bare nonlinear MHP monotonicity is parked. SNT's frozen quadratic sign remains valid. This is not a time-integrated or target counterexample.

PBC: posterior_balance_commutator_20261025c.md and its root review prove the exact posterior-ratio defect and a fixed-spatial-marginal Gaussian-smoother family with unsigned defect >=cN, despite exact original balance. The leading signed pairing is zero. Only the unsigned projected-data closure is refuted.

CLR remains reviewed: actual capped resets retain all original jumps, with linear near-extremal error and explicit good-path overlap loss. RCIc, reset_clock_information_20261025c.md and its review, identifies the exact conditional temporal variance left by state-only overlap. RCE, renewal_clock_entropy_20261025c.md and renewal_clock_entropy_audit_20261025c.md, proves that common phase mass kappa and conditional clock KL H_c give joint overlap >=(kappa/2)exp(-H_c/kappa), preserved by common actual continuation. Two freshly capped stages cost the product of their bounded densities. The global full-noise Cauchy example has unbounded conditional clock ratios but finite explicit KL. No structural full-class H_c bound is established. near_extremal_clock_encoding_20261025c.md is a scoped initial-boundary diagnostic, not an interior counterexample.

TCH/COE: two_copy_critical_hilbert_budget_20261025c.md and critical_odd_power_endpoint_20261025c.md have a complete separate review, two_copy_critical_hilbert_audit_20261025c.md. For d=1,sigma<1, the two-copy odd degree-sigma primitive has bounded endpoints, collision paid by logarithmic posterior coherence, and favorable constant-mass/mean shape transport matching CPL. Arbitrary-contrast absorption, variable mass/mean, joint regularization, killing and whole-space passage remain. The new quadrant_entropy_collision_reduction_20261025c.md is an author-checked positive analytic reduction under investigation; its weighted negative-potential bound is unproved.

BSH: balanced_subcritical_holder_20261025c.md and balanced_subcritical_holder_audit_20261025c.md prove the target-shaped estimate for sigma<1 with an explicit globally balanced extension and pointwise transpose PV condition. Source hypotheses and compact-cylinder weak-domain localization are checked. This permits arbitrary radial complexity and measurable (t,x) dependence.

BAH and BDH are proper-subclass candidates under whole review: balanced_all_order_holder_20261025c.md and bounded_defect_holder_20261025c.md. Their analytic input is balanced_sector_and_cutoff_20261025c.md: increment evenness plus distributional balance gives a uniform sector bound and outgoing cutoff energy. The proposed all-order proof substitutes a direct first De Giorgi lemma and an even-kernel barrier for the primary source's extra cancellation assumptions. Root and the reviewer independently found a missing t0 factor in the primary barrier parameter choice. barrier_parameter_repair_20261025c.md explicitly repairs A=(5+1/sigma)/t0, support scaling, positive later lower bound, and all parameter dependencies. Do not accept BAH until the complete repaired chain is audited.

QLP: quantile_log_phase_flux_20261025c.md is under separate review. Exact equal-mass quantile entropy differentiation leaves a signed boundary score covariance; its candidate cK instantaneous example retains O(1) fixed-population crossing rates. No time-integrated failure is inferred. The live worker is deriving the integrated/refinement charge; its small-cell limit reproduces compression cancellation and retains centered-posterior circulation.

## ACTIVE_ROUTES_AND_NEXT_ACTION

1. Audit the repaired all-order balanced proof and its bounded-defect extension. These are additional hypotheses, not the full target. Follow exact primary-source dependencies and compact classical-domain localization.
2. Derive a signed quadrant-entropy collision estimate before taking absolute values. For scalar stable rate multipliers, the remaining premise is an explicit weighted negative logarithmic/Hilbert potential bound; arbitrary radial coefficients still require a further extension. Preserve every mass/mean and regularization defect.
3. Seek a structural conditional clock entropy or affinity bound for actual capped/renewal laws, retaining residual noise and positive structural observation mass. A virtual free-flight minorant is not actual matched-time overlap.
4. Derive a time-integrated signed quantile score-flux or refinement budget. Use PSM/PMS only in their actual coupling/measure-state scopes, with every conditioning cost retained.

Alternative: derive a solution-specific oscillation estimate bypassing arbitrary-set projected occupation. No such full-class estimate is presently established.

## PARKED_ROUTES

Preserve existing scoped failures: full joint forward UI, general terminal spatial UI, generic spatial-drift absorption, instantaneous pressure-only transport control, frozen/moving unsigned radial-label information, pure phase-area moment-to-UI inference, contact-only causal envelopes, and fixed-support numerical profile searches. None refutes the exact target. Do not restart unchanged.

## ACTUAL_WORKER_AND_PERSISTENCE_STATE

Root owns README, SUMMARY, checkpoint and upstream updates. Live research workers: signed_transport, solution_overlap, phase_selection, radial_physical_entropy. Existing review workers audit_pas and audit_cantor are reused sequentially; their provenance is recorded in each audit. Separate LLM checks are mathematical scrutiny, not formal certification or expert review.

Initial upstream main d6bad21a0c0023af9102b8f5b9270936961c94df was rechecked unchanged before this milestone preparation. First milestone COMMITTED AND PUSHED to main: 7388acda28255e61a6693a05d51fe09f88c7fa69, tree 79f83f9338d4332823bd8e864d5a0692420a9d2b. Remote branch was independently verified at 2026-10-25T20:59:48Z. Subsequent local edits/candidates are pending the next milestone. Older progress remains in prior execution records and Git history. No background continuation is claimed after an eventual final response.
