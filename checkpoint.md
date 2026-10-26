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

NEW window explicitly authorized by this launch. Observed start 2026-10-25T20:31:28Z; FIXED DEADLINE 2026-10-26T00:31:28Z. User time: 25 October 21:31:28 to 26 October 01:31:28 Europe/Zurich. Includes orientation. Preserve this deadline on every resumption. AUTO with actual parallel workers and tools; no separately measured active-compute duration. Prior windows are historical. Current record execution_window_20261025_4h_c.md. The research window is closed; delayed recovery and final repository closeout are recorded below.

## ESTABLISHED_BASELINE

README.md is the established concise overview; SUMMARY.md indexes scoped claims and frozen hashes. Existing strongest target-shaped proper-subclass results: small_contrast_holder.md; angular_holder.md; spatially_homogeneous_holder.md; affine_phase_holder_all_dimensions.md; finite_hyperplane_phase_holder.md; affine_phase_packed_switching.md. Read their exact hypotheses and separate reviews before reuse. None covers unrestricted kernels.

Full-class many-copy spread and phase-area estimates, convex tangent transfer, actual directional approximants, critical pair entropy and bounded convex spread entropy are indexed in SUMMARY.md. Critical pair/spread entropies retain an unproved signed physical transport bound; conditional_holder_bridge.md converts projected occupation to oscillation decay and Holder only once that premise is supplied. Approximation/source admissibility and limiting order are separate load-bearing interfaces.

## OUTCOME_AND_ACTUAL_BOUNDARY

OUTCOME: RESEARCH CHECKPOINT. Target v1 UNRESOLVED. No complete proof, admissible counterexample, or full-target audit packet exists.

The fixed research deadline was 2026-10-26T00:31:28Z, four hours after the observed start. The latest in-window worker integrity report was at00:28:50Z (3h57m22s after start); all research workers subsequently reported completion. The parent session's next observed clock was08:57:58Z. This delayed resumption does NOT renew the deadline and is NOT counted as active research. Only recovery, checking saved bytes, documentation and repository synchronization were performed afterward. Active-compute duration was not measured.

On that resumption, the shared filesystem contained an older snapshot (105 matching task files), missing many late files which had been written and hash-checked by workers. Exact recoveries were made from retained creation/read records and checked against the original Git blob hashes. Some full reports and secondary sources could not be recovered. See window_closeout_recovery_20261025c.md for the explicit inventory and surviving review attestations. A historical NO_GAP_FOUND message is distinguished from an available complete audit report. No regenerated prose is represented as the original frozen file.

## STRONGEST_SUPPORTED_RESULTS_AND_SOURCE_STATUS

1. Late source-specific reset bridge: single_reset_entropy_transfer_20261025c.md (SRE1–6), exact restored frozen source f2782d2082174433c74d4e4fdb1929b94e0d34d4. One tagged added reset costs relative entropy at most log(1+sup j/K). Near-extremal bounded values and actual solution energy remain small when log(1/l)=o(log(1/delta)). The unchanged second coordinate has its original O(delta) energy, so the SAME fresh receiving velocity U is paid at both actual positions. The successful record matches the physical clock and U while |X0-X1|<=l. Success requires the explicitly stated crossing moments. The complete independent review was reported before deadline at final audit blob c0631ce4086d4b281b8c2faa909b068dc3464753; exact report recovery is separately tracked. Root read the complete recovered SRE proof during closeout.

bounded_count_reset_entropy_20261025c.md (BCE), exact restored source00871b98ef8ed86fbf0901ec992a04019fa47051, extends this to finitely many sequential nonoverlapping reset stages. Its review passed after that scope repair. bounded_count_uniform_current_20261025c.md has a focused algebra check of expected-count constants, not a complete rereview of all inherited dependencies; it does not control the intensity-weighted reset-event trace.

2. Direct actual-law concentration: hard_killed_spread_cutoff_20261025c.md (HKS), exact restored source2c8b37bbf8bc401880ead2b226c98d7458fcf44d. Original independent-copy MLS positivity, positive spread powers, actual hard-killing first variations and finite beta exit moments give quantitative smoothed high-density cutoff estimates and weak-time concentration in every fixed scalar spatial projection. The exponent is (sigma-beta)/(2(1+sigma)) for the admissible FDC beta. This is not arbitrary-set occupation UI. Its full independent review was reported at9723a040745d5d8bbd3420ab95500765e89770ae; report availability is recorded in the recovery register. The retained-clock TWS route and DCR/RLC refinements are separate sources, some not recovered; do not invent missing proof bytes.

3. All-order target-shaped proper-subclass results: quadratic_form_holder_criterion_20261025c.md (QFH) assumes uniform Garding coercivity, and one_sided_defect_holder_20261025c.md (OSD) gives the sufficient one-sided distributional bound L*1<=M, allowing singular negative defects. Both recovered sources match their reviewed frozen blobs. dynamic_dual_reference_holder_20261025c.md (DDR) is a separate bounded dynamic dual-reference criterion; its source and complete audit survive. Earlier BAH/BDH/CIW/PEG/TRW and measure_source_positive_gain/finite_variation_weight_holder proofs and reviews survive. Their extra global-extension, coercivity, weight and variation hypotheses remain explicit and are not supplied by the unrestricted target. QFH's scalar oscillatory example shows its coercivity premise is not automatic even at fixed small contrast. The positive-envelope and primary barrier-repair dependencies are preserved.

4. Actual reset-current inputs: the restored GPR/GJB/FGR, SGC/SWG/FGC, GUI/GSB and GCT sources/reviews are itemized in the recovery register. They provide Galilean phase densities, signed source-specific identities and a positive clock-variance tensor. Phase bounds forget the physical clock; the tensor controls an upper clock-spread pressure. They are not joint-clock affinity or translation estimates. bounded_reset_fractional_current_20261025c.md is restored author-checked material; no complete deadline audit is claimed. convex_flux_reset_realization_20261025c.md may be unavailable and must not be silently treated as a recovered source.

5. Fixed populations and critical limits: fixed_population_kinetic_green_20261025c.md (KGP) and its complete audit survive. The p=2 occupation bound needs no velocity moment; higher admissible powers use alive starting velocities under killing. Its exponent stays subcritical. critical_cluster_log_endpoint_20261025c.md and audit identify the logarithmically normalized critical criterion. kinetic_green_focusing_obstruction_20261025c.md and audit show this explicit Green potential fails near future focuses at critical powers. geometric_shell_focus_integrability_20261025c.md (GSF), exact recovered source1e212dc58dc9425eef19c04ab04c1bd068d9f6f1, proves actual projected Lq occupation blow-up for sufficiently large structural q at fixed positive age. Its review was reported before deadline; the full report is missing unless listed recovered. This does NOT refute small-q UI or Holder. geometric_shell_singular_stationary_limit_20261025c.md is also exactly recovered, with reported review and missing-report status tracked separately.

6. Scoped negative results: ARI/SLC unsigned actual-law information charges, PAS singular-law moment compatibility, MCO nonlinear higher-copy circulation, and the full-quadrant FQB/FQM/QMC/TQG/CQG calculations retain their precise scopes. Curved quadrant profiles can have bounded global positive entropy and all subcritical velocity-pair inverse moments while defeating the proposed instantaneous signed-potential bound. No actual-time persistence or target counterexample follows. The exact cutoff-table singular compatibility diagnostic also excludes optimizing extracted cutoff inequalities alone into UI. Preserved sources and available reviews, not these summaries, are the evidence.

## EXACT_REMAINING_OBLIGATIONS_AND_NEXT_ACTION

PRIMARY NEXT ACTION: prove a structural spatial translation modulus for the SAME actual successful reset records in reset_record_translation_bridge_20261025c.md (RTB). If rho0,rho1 are the joint laws of (S,X0,U),(S,X1,U), their coupling has identical(S,U) and |X0-X1|<=l. A uniform x-translation modulus omega would give

    ||rho0-rho1||TV <=2 omega(epsilon)+C l/epsilon.

Together with SRE6's positive value separation this would yield a contradiction. The exact modulus premise is UNPROVED. A full distributional D_x bound on these joint records would suffice; ordinary phase BV, scalar BV clock tests, UI, or continuity of each separate classical solution do not supply it.

GEOMETRIC OBLIGATION: obtain a uniform positive success probability for this very record law from justified steering in the comparison cylinder, retaining all original noise, exit rules and the first/second crossing moments. BCE permits finitely many sequential added resets but does not by itself prove the required crossing geometry.

TARGET INTERFACE: after those estimates, retain uniform approximation/source consistency, classical local domains, essential norms, stopping overshoots and the existing oscillation-to-Euclidean-Holder bridge. No full-target conclusion is presently available.

ALTERNATIVE NEXT ACTION: test the source-specific conditional physical-clock variance inequality COR2 in clock_observability_research_front_20261025c.md using the actual signed currents and ordered receiving-velocity constraints. The phase-only common submeasure gives COR1, a positive lower bound. An upper bound tending to zero with near-extremal energy is still unproved.

## PARKED_SHORTCUTS

Do not restart unchanged: full joint forward UI, generic terminal spatial UI, unsigned radial-label absorption, pure finite phase-area moments implying UI, bare nonlinear MHP monotonicity, instantaneous quadratic entropy closure paid only by global concentration, arbitrary large-N critical occupation, mass-only positive envelopes in d>=2, free-flight replacement of actual residual noise, label-dependent coarse-cone routing, and unproved conditional-clock removal. All failures are method-specific and are not target counterexamples.

## ARTIFACTS_AND_PERSISTENCE

README.md is the concise overview. SUMMARY.md is the hash index. The exact target above remains byte-identical to launch_message.txt. All workers are complete; no background research is claimed.

Milestones1/2 were pushed and verified:7388acda28255e61a6693a05d51fe09f88c7fa69 at20:59:48Z and2fc2a3793996d6c84883cde63dc0cd6126540552 at21:33:47Z. A later intermediate treea0ab3b55e5224445899dd9fbda0835c3a462028d contains34 saved task files and was verified to preserve all base entries, but was not independently committed or pushed. Final closeout commit/push status is recorded in execution_window_20261025_4h_c.md and the final response; this checkpoint itself cannot embed its future commit hash. Preserve unrelated/unmaterialized files using expected-head non-force updates.
