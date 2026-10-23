# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Active research; target v1; unresolved. Exact target retained below.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; local checkout unavailable (read-only placeholder .git); GitHub repository lukasniebel/nonlocal_kinetic_KrylovSafonov, default branch main; GIT_SYNC COMMIT_AND_PUSH via GitHub API if necessary.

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

Task: establish a uniform Euclidean interior Holder estimate for every bounded classical solution and every measurable, increment-even kernel with the stated two-sided bounds. Constants may depend only on d,s,lambda,Lambda. Negation: for some fixed admissible d,s,lambda,Lambda, for every alpha in (0,1) and every finite C there is an admissible kernel and bounded classical solution with bounded source violating the displayed estimate. Critical interfaces: increment-evenness does not imply symmetry in (v,v'); velocity-only regularization must transfer to x,t; bounds and equation hold only for |v|<1 and |x|<1, but f is bounded at all velocities.

## EXECUTION

Interactive execution with actual tools and independent workers available. Observed start 2026-10-23T12:11:42Z (14:11:42 Europe/Zurich). Authorized cap 3 hours, deadline 2026-10-23T15:11:42Z. No background continuation is assumed; actual boundary and timestamps will be recorded.

## CHECKED_RESULTS

ER1–ER3 and CP1–CP3: independently reviewed with NO_GAP_FOUND in partial_audit.md, within their stated smoothness scopes. ER1 is the exact extremal sandwich/converse realization; ER2 is kinetic scaling; ER3/CP3 exclude uniform transpose cancellation. CP1 forces any possible Euclidean exponent to satisfy alpha <= 2s/(1+2s), but does not exclude smaller exponents.

NB1: positivity under the extra per-(t,x)-fiber abundance condition. NB2: the stated universal bounded-global oscillation contraction OS implies the exact target via a tail-safe clipping induction and Euclidean conversion. Independent partial audit found no gap in this conditional implication; OS is unproved.

SE1, scalar_entropy.md: for scalar-increment coefficients a(t,x,v)|w|^{-d-2s}, an EXISTING weak probability solution of the forward equation has a uniform spacetime nonnegative entropy bound, from arbitrary initial probability. This is an auxiliary a-priori theorem, not process existence or the target. scalar_audit.md found no gap at the recorded frozen proof version; current introduction only records that status.

DO1, dyadic_obstruction.md: the general jump-labelled posterior-variance closure fails. IM1–IM3, invariant_measure_probe.md: fixed ellipticity admits smooth finite-shell invariant laws with unbounded entropy and non-uniform integrability. invariant_audit.md found no gap. N8 in source_checks.md and FT1–FT2 in finite_time_nonconcentration.md strengthen this to forward spacetime concentration from the SAME bounded initial density, including a fixed compact real kinetic receiving region. finite_time_audit.md found no gap. These are forward-law obstructions, not counterexamples to backward Holder regularity.

VS1–VS5, velocity_slab.md: direct power/capped barriers yield uniform velocity-slab occupation, a deterministic slab-source estimate and oscillatory-source resolvent decay for the full class. slab_audit.md found no gap after explicit pure-jump and random-initial-expectation repairs. PH1–PH2, projected_hitting.md: projected-(t,x)-occupation implies large-set hitting; hitting_audit.md found no gap after the analogous zero-drift clarification. Its new DR1 is a self-checked process-free conditional measure-to-point reduction, assuming projected-source barriers exist.

AP1/AP1a, averaging_probe.md: slab occupation gives an arbitrary-set modulus and weak-Lp density for each fixed moving spatial projection integrated in time. averaging_audit.md found no gap. This does not control arbitrary spacetime sets. AP2/AP3 and N11 give explicit zero-diffusion Cantor examples refuting a generic averaging inference that keeps only slab bounds and a controlled transport right side.

N10, source_checks.md: the exact shear Y=X+(T0-t)V transfers microscopic concentration into a spatial marginal at fixed T0=3/4, with fixed ellipticity and common bounded initial law. focusing_audit.md found no gap. Fixed-time projected uniform integrability is therefore also unavailable; spacetime projected occupation remains unproved and unrefuted.

AE1–AE5, angular_entropy.md: angular_audit.md independently found no gap in the finite-partition results and, separately, the cross-scale posterior-variance theorem. AE5 gives uniform forward spacetime entropy for radius-independent angular kernels, assuming an existing weak forward probability law. This is a proper subclass of the target, not a solution. MI1–MI2, moment_interaction.md: the positive moment interaction identity bounds the high conditional velocity variance part of the projected law in L2; a singular projected component must be monokinetic. moment_audit.md independently found no gap, also in the repaired smooth Burgers-center slab estimate PS3a. The required control of the merely measurable conditional mean remains missing. Other PS statements and burgers_center_probe.md retain their stated self-checked scopes.

SF1–SF4, spacetime_focus_probe.md: a new written argument gives a uniform square-root spacetime-set occupation modulus for the entire finite-shell N10 one-focus family, despite its concentrated terminal marginal. focus_spacetime_audit.md independently found no gap. N15 finite-rate second-focus perturbations also preserve this modulus, with rate-dependent constants; finite_rate_focus_audit.md found no gap. MF2–MF3, multifocus_probe.md, give audited restrictions on independent opposite-phase equilibration and exact dissociated Riesz-product occupation laws, not a general nonconcentration theorem.

KP6/KP8/KP10/KP12/KP13, coupling_probe.md: scoped algebra audits found no gap in reset, selective-reflection, layer and cyclic marginal constructions. CT1–CT2 angular tail closure and CTM1–CTM4 monotone residual transport were separately reviewed in coupling_extensions_audit.md. CT3 multidimensional tails remain self-checked. The numerical small-contrast candidate has no interval certificate; repeated enlarged searches at ratio two remain positive and are not impossibility proofs.

RV1–RV4, relative_variance.md: relative_variance_audit.md found no gap in finite-step posterior variance, finite-activity dissipation, fiber Poincare and velocity-only mixing. RV6 is a separately checked conditional reduction from actual spatial-law overlap to joint mixing. RV7 has independently checked smoothed shared-label covariance and singular-scale inequalities; RV8 has a checked velocity-only smoothing estimate. The spatial smoothing remainder remains unclosed. CO1–CO2 in covariance_obstruction.md are independently checked: instantaneous covariance control by actual outgoing dissipation fails, even for a smooth scalar kernel and real initial law. MB1–MB4, moment_bridge.md, are self-checked: actual two-copy estimates exclude spatial atoms for almost every time, but every fixed finite polynomial moment hierarchy can retain singular mass. These do not control singular continuous concentration.

CB1–CB7, conditional_holder_bridge.md: the complete projected-occupation-to-Holder bridge has been independently audited in conditional_bridge_audit.md, with a separate support micro-audit in support_audit.md. The corrected proof handles both essential norms and removes a separate rough-process existence premise by exact extremal selection and constant-small-jump approximation. Its exact regularity scope is the stated usual classical domain (or the stated uniform absolute second-difference domain). This is CONDITIONAL: PO remains unproved.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

Full estimate remains unresolved. Missing: OS, a uniform kinetic oscillation reduction for the exact extremal class, or a counterexample eliminating every positive exponent at fixed parameters. The completed conditional route now requires only PO: a structural modulus for stopped occupation of arbitrary Borel sets in (t,x), uniform over the explicitly constructed kernels k_delta=lambda below any delta>0 and arbitrary admissible measurable even coefficients above delta. CB7 removes the independent evolution premise within its explicitly stated classical domain. A different sufficient mechanism is time-averaged overlap of two actual spatial laws plus RV6; no such overlap estimate is proved. Kakeya dimension statements alone would not give the needed measurable-set occupation modulus.

## ACTIVE_ROUTES

Main routes: derive projected occupation or actual two-law overlap retaining the positive jump diffusion. The full conditional bridge is complete, so no further covering work is currently needed. LI1–LI2 in label_insertion.md give a self-checked actual-path insertion comparison and transfer small posterior loss to a finite-rate inserted-jump experiment; its spatial mixing step remains unproved. BL1–BL3 in backward_label_probe.md test a backward caloric label and retain the same singular covariance defect. A singular-projection/Alberti or all-convex-entropy argument is being tested beyond the already insufficient finite moment hierarchy.

USER_STEERING (2026-10-23, received before observed 14:26:03Z): “Recover and continue. If it needs kakeya then we can also just prove d=2,3 first”. The full target is retained; spatial d=2,3 are authorized intermediate cases. A quantitative Kakeya/Nikodym interface is being checked, with spacetime dimension d+1 distinguished from spatial d. No Kakeya premise is assumed and no dimensional partial theorem is yet obtained.

## REJECTED_OR_PARKED_ROUTES

Naive divergence-form application fails the cancellation interface (ER3/CP3); freely transported constant-kernel plane waves are damped (CP2). Two forced jumps plus a small residual displacement gives open-set accessibility, not arbitrary-measurable-set hitting. Uniform full joint forward entropy/occupation is REFUTED by FT1–FT2; fixed-time spatial UI is REFUTED by N10. Generic slab-only averaging is REFUTED by AP2/AP3, although their examples omit lower diffusion. Direct projection of triangular-flow entropy loses its favorable diffusion by exact flux cancellation (N12). None refutes the target. Broad finite-dimensional coupling sweeps are now parked: KP15 supplies an audited necessary condition for every Levy coupling, but no impossibility result or full-contrast cost. Scalar/angular entropy requires one posterior coefficient across jump radii; DO1 and FT obstruct removing this condition by the same argument. Coupling small-path suppression and finite-rate reset at an exact transverse crossing fail for explicit reasons in coupling_probe.md.

## ARTIFACTS_AND_ACTUAL_WORKER_STATE

checkpoint.md was created first; launch_message.txt and the complete procedure were saved next. SUMMARY.md indexes research Markdown with source hashes. Successful API commits/pushes on main: 1c127012e9d41ffb2caf4788d7b2730ae9a86d41, d7d24919732010c5fb8b16eff686b005b96795c2, 6fb6645eae450d999397546bf6ee25ffbf6a792e, and 532e095df9a30fbd6af9360273c631e741e0de68 (observed 14:04:19Z). The local placeholder prevents ordinary local git operations; API tree/commit/ref updates preserve untouched repository files and use an expected-head lease. Newer files are being synchronized in the next milestone.

Last observed shell clock before this update: 2026-10-23T14:29:19Z; deadline remains 15:11:42Z. Active assignments: proof_route and finite_time_audit examine singular-projection/jump-insertion mechanisms; partial_audit tests actual-law label identities; theorem_interface checks local-to-nonlocal dual barrier transfer; counterexample_probe tests genuinely coupled focusing and branching tubes; conditional_bridge_audit completed CB7 review and now checks the quantitative Kakeya interface. No whole-target candidate or whole-target audit exists.

## NEXT_ACTION

Prove a quantitative multiscale escape or occupation estimate after an actual finite-rate velocity-jump insertion, using its Palm path-law comparison and retaining the full state-dependent future. Test whether the required weighted tube incidence estimate follows in spatial d=2 or3. Success must give a modulus independent of the microscopic kernel cutoff; fixed-cutoff bounds or full-dimension statements do not suffice.

## ALTERNATIVE_ACTION

Try nonseparable bounded smooth profiles satisfying the extremal sandwich at shrinking scales, using ER1 converse to realize any successful profile by a kernel.

