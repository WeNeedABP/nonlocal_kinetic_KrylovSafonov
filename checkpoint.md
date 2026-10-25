# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. No complete full-target proof or counterexample and no full-target audit packet exist. This compact checkpoint supersedes older active-state prose; dated milestones remain in execution_window_20261024_6h.md and Git history.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; lukasniebel/nonlocal_kinetic_KrylovSafonov; main; GIT_SYNC COMMIT_AND_PUSH. The configured repository is synchronized through GitHub tree/commit/ref APIs with an expected-head lease; the local .git placeholder is not usable. Current independently verified parent: 9173474eaf176ebdda302402d389e2be113fc605 at2026-10-25T10:09:12Z.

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

Prove the stated Euclidean interior Holder estimate for every stated kernel and bounded classical solution with constants only d,s,lambda,Lambda; or refute it at ONE fixed parameter tuple for EVERY positive exponent. Increment evenness is not pair symmetry. Bounded exterior velocity data are on the entire strip. No radial regularity, small contrast, phase representation or packing hypothesis may be added to the full target.

The reviewed partial PDE theorems explicitly use local C1(t,x)/C2(v) classical tests with compact-continuous derivatives and absolute local second-difference control. They retain essential source/solution norms and bounded measurable exterior values. No broader conditional-PV interpretation is silently covered. The user's permission to investigate d2,3 first does not replace the original all-d target.

## EXECUTION

New authorized six-hour window: observed recovery start 2026-10-25T07:12:16Z; hard deadline 2026-10-25T13:12:16Z. User: “Continue for 6 hours. Find a proof of the estimate. This requires a novel idea”. Actual live execution; no scheduled/background continuation is asserted. Active compute is not separately measured. Prior window ended and was fully pushed at 41441e2dd8912fb6eb2e7f934c7800ab228108af. The unrestricted target remains unresolved. New timing record: execution_window_20261025_6h.md.

## CHECKED_RESULTS

All claims below are supported by complete written sources and separate LLM reviews indexed with frozen hashes in SUMMARY.md. These are mathematical checks, not formal verification or external expert certification.

- **Finite affine spacetime interfaces, every dimension:** finite_hyperplane_phase_holder.md and its complete separate audit prove Holder when at most N hyperplanes partition spacetime and each cell has its own arbitrary affine-phase kernel. Constants depend on N, not angles or offsets. Hysteresis gives actual finite mode processes; full-class slab bounds control interface layers; fixed-cylinder approximation limits precede deterministic covering. This includes d2,3 but retains an extra finite-interface hypothesis.
- **One affine spacetime phase, every dimension:** affine_phase_holder_all_dimensions.md and affine_phase_occupation_all_dimensions.md establish the target-shaped estimate for k=A(at+b dot x,v,w), with a²+|b|²=1, arbitrary contrast and radial/base-velocity complexity, uniformly in phase direction. Solution/source may depend on all variables. Complete review: affine_phase_holder_all_dimensions_audit.md. The actual custom cutoff, nonlinear transport Fourier estimate, dyadic clock, source AC and scaling are explicit. The one-phase restriction is additional.
- **Countable phase switching with uniform temporal packing:** affine_phase_packed_switching.md proves the same estimate when each deterministic open time piece has its own affine phase and every interval J satisfies sum_j |J intersect I_j|^theta<=A|J|^theta, 0<theta<1. Constants additionally depend on A,theta. It uses finite actual approximants and vanishing deterministic time corrections, not an unconstructed infinitely switched law. Whole review: affine_phase_packed_switching_audit.md. cantor_phase_example.md gives an explicit perfect Cantor cut set. The finite-N version is affine_phase_switching.md, with N-dependent constants.
- **Terminal spatial UI for one phase:** affine_phase_terminal_spatial_ui.md and its audit give uniform killed spatial terminal integrability away from initial time for the same actual one-phase cutoff family, all d. It is not full-class terminal UI.
- **Position-independent arbitrary kernels, every dimension:** spatially_homogeneous_holder.md and spatially_homogeneous_audit.md; Fourier cancellation and all-contrast velocity coalescence. Closed-focus and packed switched-focus classes are in closed_focus_holder.md and switched_focus_holder.md, with separate audits.
- **Other proper subclasses:** small_contrast_holder.md; additive_reference_holder.md; time_dependent_reference_holder.md; angular_holder.md; finite_partition_holder.md; radial_factorization.md; stationary_holder.md. Each extra restriction and constant dependence is indexed. None settles unrestricted kernels.
- **Full-class auxiliary bounds:** terminal_affine_barrier.md; dissipative_graph_barrier.md; terminal_nonlinear_graph_bound.md; nonlinear_phase_occupation.md; nonlinear_covector_taylor.md; terminal_nonlinear_spatial_barrier.md; convex_slice_occupation.md; stationary_bv_graph_occupation.md and moving_bv_graph_occupation.md. Receiving-geometry/regularity restrictions are explicit; arbitrary projected sets remain uncontrolled.
- **Reviewed obstructions and profile exclusions:** variable_reference_stability.md refutes a uniform DIFFERENT-kernel perturbation modulus, not same-kernel Holder. small_transport_tracking_obstruction.md refutes absorption of arbitrary small spatial drift, which changes transport. convex_osl_geometry_obstruction.md refutes a convex-moment-only graph decomposition, using zero diffusion. Finite harmonic, convex-cover and variation-controlled profile mechanisms are excluded in their indexed scopes; no full-target counterexample family exists.

## CURRENT_WINDOW_PROGRESS

The current window remains active until 2026-10-25T13:12:16Z. The unrestricted target is unresolved, in every dimension. Exact scopes and frozen reviews are indexed in SUMMARY.md.

The leading constructive route is now the **all-shell actual jump emission budget** AEB. A jump from each velocity shell forces either occupation in disjoint velocity annuli or a measurable-center tracking defect. The entire AEB1–4 counting/localization lemma has a separate whole review. MCT expresses tracking of a spatially smoothed conditional mean in terms of posterior variance and proves a local correct-sign density drop. AEK retains the covariance cancellation caused by large-jump killing and supplies the exact conditional renewal transfer. The unproved core is a multiscale expansion-versus-compression charge without an inverse smoothing-scale loss. No projected occupation estimate is claimed.

The previously leading **causal contact-only envelope route is refuted in its proposed form**. Checked CTB rounded tents have height one but bounded projected Legendre density J supported in a shrinking strip; this rules out every finite-Lq geometric height estimate from J. Checked CTC excludes all positive affine-branch contacts and, below sigma1, keeps the full original contact source bounded as well. Thus retaining all contacts and the full Gamma-minus-u gap does not repair contact-only ABP below order1. These are method counterexamples: the actual source on noncontact affine branches diverges, so they do NOT refute the target. CLM and CNC remain valid exact contact interfaces. Above order1 a new active-contact velocity Frostman estimate gives additional structure but no spatial bound.

Other checked ingredients remain available: BC25 first affine-phase capture; VM25 velocity-to-full-modulus interpolation; CR d1 fiber-flatness rigidity; SEB stopped near-high paths; CPO actual contact ordering; CFM concave-fiber maximum estimate; MCB/SMB logarithmic contact collision budgets; MFT envelope velocity transfer; NLE/NLC plus a physical cap; KJS joint contact regularization; and KME/KCS exact cofactor energy/source identities. None controls the missing original spatial transitions. Full-state feedback coupling is being tested with its full baseline event rate and the correct order of cutoff limits; numerical diagnostics are not theorems.

Further checked full-jump progress: RKC constructs moment-free compact-score centers; KCD proves actual-path exponential core-mass damping; CEF absorbs compression inside a core and identifies the exact incoming core-entry flux. OST adds the exact odd-score cancellation: center drift becomes arbitrarily small with core error, while damping stays fixed, producing a strong conditional density loss under inward tracking. The actual ordered-anchor recursion and core-entry charge are still unproved. MSC supplies checked posterior coherence and density-weighted variance costs, without a hidden physical-scale relation.

The whole original PDE now also supplies checked CDG/DGE actual-path gap, maximal-defect and all-shell jump-energy bounds. AEG gives positive high receiving mass but only a spatially thickened free cone; removing that thickening is open. The fixed-annulus/BV shortcut is refuted by checked FVA below order1, while checked PVB shows full all-scale lower ellipticity defeats its precise lattice-fan construction. These are scoped progress, not a resolution.

No audit_packet or full-target resolution is claimed. The next concrete task is to organize AEB/MCT across compatible kinetic scales, retaining actual paths, all killing sources and any later compression; independently test whole-solution transition control beyond causal contacts.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

The sharpest new one-dimensional reduction is time_freezing_reduction.md (TFR1–4), whole-reviewed in time_freezing_reduction_audit.md. It constructs an autonomous dyadic small-jump baseline a0(v) in[lambda/2,lambda], proves actual full-coefficient cutoff occupation AC, and proves fixed-cutoff path-total-variation convergence under dyadic time averaging. The n->infinity limit is at FIXED cutoff, never uniform in it.

The missing premise UTA is a projected spacetime occupation modulus Omega(m)->0 UNIFORM over the number of finitely many autonomous time pieces, their coefficients, cutoff, starts and receiving sets:

    E integral_0^(T wedge tau) 1_E(t0+r,X_r) dr <= Omega(|E|).

The original kernels on each piece may be arbitrary in x,v,w within the fixed bounds, but are constant in t. If UTA is proved, TFR transfers it to all measurable time dependence and then obtains the full d1 Holder estimate via normalized fixed-test comparisons and CB/NB. Existing N-dependent or packing-dependent estimates do NOT prove UTA. Failure of UTA alone would not refute Holder.

The general-dimensional conditional bridge PO -> OS -> Holder is conditional_holder_bridge.md with conditional_bridge_audit.md and nonlocal_bridge.md. A separate alternative is the exact signed mixed Bessel/Gaussian entropy flux in projected_potential_bridge.md, bessel_potential_bridge.md and gaussian_label_potential.md. Its amplitude-sensitive absorption remains unproved. Same-kernel contraction SK1.2 in same_kernel_coupling_bridge.md is also open.

## ACTIVE_ROUTES

1. Uniform temporal switching for spacetime occupation (UTA), beginning in d1. The one-phase, packed-switch and fixed-cutoff approximation interfaces are now completed, so the unresolved step is isolated.
2. Actual signed transport-information control or same-kernel mixing at arbitrary contrast. Existing scalar/additive identities and positive collision budgets do not control the mixed term.
3. A genuine time-dependent approximate-profile counterexample satisfying approximate_profile_bridge.md. No such family has been constructed; all-exponent/fixed-tuple quantifiers remain mandatory.

## REJECTED_OR_PARKED_ROUTES

Do not restart full joint forward UI, general terminal spatial UI, generic spatial-drift absorption, convexity-only OSL decomposition, naive pair-symmetry cancellation, coefficient-stability absorption, fixed-complexity harmonic profiles, or broad instantaneous coupling sweeps without a new mechanism. Indexed counterexamples concern only those methods. The Kakeya interface still lacks actual measure domination/directional-budget estimates; a Kakeya dimension statement alone is insufficient.

## ARTIFACTS_AND_ACTUAL_WORKER_STATE

Exact target and launch_message.txt remain byte-matched. mathematical_research_goal.md is unchanged at Git blob64805277286a091ae28f0cbea6b485e5fb8ce8d3 and has been read completely. SUMMARY.md indexes source hashes; README.md exposes the main results. All task-owned completed files are pushed at milestones. Root owns this checkpoint and index; prior-window workers completed. New live workers investigate uniform temporal switching, direct kinetic ABP, signed transport flux, and backward multistage coupling. Terminal-switching concentration is proved in terminal_switching_obstruction.md with its audit; it refutes only the stronger terminal estimate, not UTA or Holder. The unrestricted target has no complete candidate, so audit_packet.md is intentionally absent.

## NEXT_ACTION

Read TFR4's exact UTA quantifiers and the reviewed APP occupation formula. Establish a spacetime occupation bound for an arbitrary finite sequence of autonomous operators whose constant does NOT grow with the sequence length or its packing quotient. A successful estimate closes the d1 target through the already checked reduction. Keep terminal-time concentration separate; it is not the relevant premise. A useful failure test is a repeated focusing/relay construction with a receiving spacetime set whose volume tends to zero while occupation stays bounded below for a fixed ellipticity tuple; isolated terminal concentration does not pass this test.

## ALTERNATIVE_ACTION

Attack the exact signed Bessel mixed entropy inequality for actual killed cutoff laws in d1, sigma>1, or construct the approximate profiles required by approximate_profile_bridge.md. Preserve all finite signed sources and full-class kernel admissibility. A failed sufficient occupation/entropy estimate is not a disproof of Holder.
