# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. No complete full-target proof or counterexample and no full-target audit packet exist. This compact checkpoint supersedes older active-state prose; dated milestones remain in execution_window_20261024_6h.md and Git history.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; lukasniebel/nonlocal_kinetic_KrylovSafonov; main; GIT_SYNC COMMIT_AND_PUSH. The configured repository is synchronized through GitHub tree/commit/ref APIs with an expected-head lease; the local .git placeholder is not usable. Current independently verified parent: 2dc3673f90ecf488f1cb45ac8745c1c5f31e7926 verified2026-10-25T12:07:10Z.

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

The current window remains active until 2026-10-25T13:12:16Z. The unrestricted estimate remains unresolved in every dimension. No full-target proof, counterexample or audit packet exists. Every checked statement below has a complete written source and a separate review indexed in SUMMARY.md.

The strongest new full-class mechanism uses actual jumps and weighted velocity cores. AEB counts emissions from all shells. JWP/JOC/SCE give moment-free joint weights, labelled odd-score roots and an anchor-only persistence theorem. JCE proves the stronger pointwise core-deficit lower bound c min(1,t/r^sigma), in every dimension, at delta>=L r^(1+sigma), using positive complementary collision and backward root characteristics. Fields come from the global reference law with only bounded or first-large-jump killing; a receiving path may separately stop at an interior boundary. Arbitrary boundary-killed reference fields are not covered.

In d1, FDC plus the new SVB sublinear barrier gives actual pair dispersion with 1<p<min(2,1+sigma) at every order and contrast. It quantitatively transfers high projected density to coherent weighted cores. WES then gives density-weighted emission coercivity and a fractional spatial pair-energy estimate. Above order1, FQD removes a needless second-moment/killing restriction, and SPD supplies pair powers 2<P<1+sigma. These are substantive full-kernel auxiliary theorems. They still give scale-dependent density thresholds and fractional concentration bounds, which allow singular continuous projected measures; they do NOT prove uniform integrability or Holder continuity.

The Gaussian core-entropy route now has checked heat/Fisher identities (GCE) and a regularization-uniform inverse-deficit inequality (CDE). Its auxiliary characteristics increase spatial variance, so the needed zero-variance trace is not supplied. Ongoing work tests signed scale flows, localized label/mixture accounting, and a rate-limited obstacle envelope. Rephrasing the common H r^p threshold as a new estimate is not a solution.

The earlier causal contact-only ABP route is refuted in its proposed scope by checked CTB/CTC (full contact source below order1), without refuting the target. Checked CDG/DGE retain the original PDE along whole actual paths and control gap, maximal defect and jump energy; AEG presently supplies only a spatially thickened receiving cone. The fixed-annulus/BV shortcut is refuted by FVA, while checked PVB excludes that construction once full all-scale lower ellipticity is restored. Full-baseline coupling simulations, scripts and raw outputs are saved; they do not close a full coupling cycle.

The latest checked advance is MSE: two bounded actual-pair tests sum the critical spatial Riesz energy over all geometric scales, without core fields or their boundary restrictions. NMR removes absolute velocity amplitude from a crossing budget using independent auxiliary copies, but those copies are not localized spatially. NDP supplies exact density-power collision coercivity and a q=1 transport cancellation; its signed complementary-pair flux remains open. These are distinct auxiliary improvements, not a Holder proof.

The rate-limited actual-law obstacle envelope now passes the compact-tent test: checked RTC recovers incoming affine contacts and their large source. Checked TRC gives a general finite-scale contact coverage theorem for sigma<1, all d, with an explicit Lipschitz/horizon loss. SDE closes the soft density-cutoff entry flux but still lacks the zero-smoothing trace. A proposed shrinking density-dependent velocity radius fails a direct convexity check. Ongoing work targets the signed normalized interaction, genuine singular-current renormalization, and paid nonlocal receiver gaps.

The strongest current one-premise reduction is checked APC1–4. In d1, a bounded adaptive velocity-coherence functional and the actual killed-law pressure budget pay the full superlinear density source with exponent1+sigma/(sigma+2). The sole added premise AT is a uniform upper bound on its SIGNED time-integrated physical transport. AT would give projected occupation power sigma/(2+2sigma), and bounded large-jump segment renewal plus CB7 would prove the d1 target. AT is not proved. NTS refutes only a pointwise-in-time pressure bound; RCT exhibits the genuine posterior circulation. SBN/SED retain exact fine/coarse density fluxes and improved q1 endpoints, but signed collision/level-reset costs are still missing.

Checked CFC, CFE and partition-drift entropy now charge fixed-population focus residence and future-label drift resets. A whole finite label partition has a square-root entropy drift cost without a label-count loss. Choosing and summing labels for arbitrary small receiving sets remains unproved. Checked CCD gives cubic dispersion for the completed bounded-jump reference at every order. A purely geometric singular-Hessian/Monge–Ampere shortcut has a counterexample; its ridge atoms violate actual nonatomicity, so a narrower Cantor-only question remains open. These results do not establish any dimension of the unrestricted target.

Next concrete obligation: produce a scale-independent projected/label estimate beyond fractional pair energy, or a direct original-solution oscillation improvement. Keep every core-entry, mixture, source representative, stopping and zero-smoothing trace cost. Continue live work to the unchanged deadline and checkpoint the actual boundary.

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
