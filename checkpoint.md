# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Target v1 UNRESOLVED. New research window ACTIVE. No complete all-order proof or admissible counterexample.

REPOSITORY: lukasniebel/nonlocal_kinetic_KrylovSafonov; remote branch main recovered at 6612122f04d0fb6c9613e2093ce3c4e904ce10ac. GIT_SYNC COMMIT_AND_PUSH. Selected files materialized at /workspace/scratch/a307264020d4/nonlocal_kinetic_KrylovSafonov. No pre-existing local working tree. Direct git cloning lacked credentials; the authorized GitHub connector is available. Preserve all unmaterialized files with base-tree commits and expected-head non-force ref updates. No AGENTS.md occurs in the complete 1629-entry base tree. README.md is the established overview; SUMMARY.md the source index.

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

Authoritative source: launch_message.txt. The marked target was compared byte-for-byte with the inherited checkpoint on 2026-10-27; exact match, including encoded spaces.

## CONTRACT

Prove the displayed Euclidean interior Holder estimate for every d>=1, s in(0,1), 0<lambda<=Lambda and every stated kernel/classical solution, with alpha,C depending only on those parameters. Its negation requires one fixed parameter tuple for which every alpha in(0,1) and finite C fail for some admissible kernel and bounded classical solution. Increment evenness is not source--receiver symmetry. Whole-velocity exterior values and h use essential norms. No regularity, small contrast, coercivity or packing condition may be silently added. Saved interfaces use locally C1(t,x), C2(v) classical functions with compact-continuous derivatives; broader conditional-PV interpretations are not silently covered.

## EXECUTION

NEW authorized PROJECT_WINDOW_BUDGET: 8 hours. Observed start 2026-10-27T12:12:52Z; FIXED DEADLINE 2026-10-27T20:12:52Z (all recorded times UTC). Orientation included. Explicit eight-hour field controls over the later four-hour template references. This deadline remains fixed across resumptions. AUTO research ACTIVE. Prior windows remain closed. See execution_window_20261027_8h_a.md.

## CHECKED_RESULTS_AND_EVIDENCE

Inherited claims below are navigation, not substitute proofs; current workers are inspecting precise supporting arguments.

- Near-local exact-target corollary NTC: for each d,lambda,Lambda there exists s_bar<1 such that the exact target estimate holds for s>s_bar. Source near_local_exact_target_corollary_20261026b.md, with local_kinetic_viscosity_pucci_bridge_20261026b.md and near_local_weighted_holder_blowup_20261026b.md. Primary-source and full-chain reviews are saved. Threshold existential and contrast dependent; lower orders remain open.
- FVO fixed-order openness (its viscosity premise is now supplied by TVA below): continuous-viscosity ancient nonlocal Pucci Liouville at sigma0=2s0 implies estimates for nearby orders. See fixed_order_viscosity_liouville_openness_20261027.md and its independent audit. Classical Holder implies only classical Liouville. Intermediate nonlocal tails survive.
- JSR one-sided smoothing residual: nonlocal_jensen_uniform_residual_20261026b.md. By itself it does not supply a common two-sided approximation; the new TVA construction does.
- Existing small-contrast all-order and one-dimensional stationary theorems, original-process approximation and source-free stopped replacement, and high-contrast global coupling-cost obstructions are retained in their proof files and the previous checkpoint. They do not resolve the full target.

## CURRENT_WINDOW_CHECKED_PROGRESS

Observed milestone 2026-10-27T13:16:28Z, elapsed 1h03m36s from the fixed start; research ACTIVE. The first substantive milestone was pushed and read back on main at 1d3f13562119bc09b4182e9ad736b05b8218ef6a, tree cab96a7b7a3b86978b14df5b7341066135380c6e.

- TVA: two_sided_classical_viscosity_approximation_20261027a.md constructs bounded classical approximants to a bounded continuous fixed-order viscosity Pucci sandwich. EXACT lambda/Lambda, increment evenness, whole-velocity bound M+o(1), and |h_n|<=H exactly, including h_n=0 for H=0. Separate independent and parent audits check existence, comparison, residual topology and time neighborhoods. TRC, two_sided_approximation_receiving_compacts_20261027a.md, permits independently prescribed equation and approximation compacts and supplies full receiving-tail convergence.
- GPO: good_parameter_openness_liouville_equivalence_20261027a.md proves classical Holder / positive-growth continuous-viscosity Liouville equivalence and joint openness in (sigma,lambda,Lambda), using TVA and FVO. No closedness assertion.
- QOC: quantitative_order_continuation_radius_20261027a.md gives explicit structural order continuation: from C^beta constant C0, estimates of exponent alpha<beta hold in a neighborhood at least (K C0)^(-Q/(beta-alpha)), with constant at most (K C0)^(Q/(beta-alpha)). Two separate audits reconstructed the smoothing, source/tail and finite-box accounting. Literal iteration can spend all exponent budget before reaching lower orders; an abstract degeneration model shows these sufficient rules alone do not imply closedness.
- PEC: parameter_continuity_and_endpoint_criterion_20261027a.md proves operator parameter continuity with explicit radial logarithmic integrals and an endpoint estimate when exponent/constants remain uniform. Audited in endpoint_parameter_and_fibre_independent_audit_20261027a.md. The uniform endpoint data are not established.
- ADC: all_order_positive_diffusion_crossover_20261027a.md gives an auxiliary all-order estimate after adding epsilon A:D_v^2, with loss C epsilon^(-beta/(2-sigma)); only an upper stable bound is needed for the remainder. Parent audit checks all tails and scaling. The estimate is not uniform as epsilon->0. Fresh near-local audit independently reconstructed the inherited exact-target band and primary-source geometry.
- ZEP/QPS: zero_exponent_contact_fibre_purity_20261027a.md and sharp_fibre_purity_projected_separation_20261027a.md establish O(alpha) weighted velocity-fibre deviations at both endpoints of a sharp normalized ancient contact, then a structural lower bound on their time/space separation. The sharp seminorm constant 1 is essential. Independent review is in endpoint_parameter_and_fibre_independent_audit_20261027a.md. VFC, actual_power_contact_velocity_flattening_20261027a.md, gives the finite-radius classical version with source and tail errors and an explicit narrow-hole obstruction to a pointwise upgrade; that obstruction is not a PDE counterexample.
- ELC/BPE/VCB: full_dimensional_elliptic_levy_coupling_20261027a.md constructs an exact joint Levy kernel with isotropic stable upper/lower bounds in twice the velocity dimension. buffered_pair_envelope_parabolic_20261027a.md and pair_envelope_viscosity_characteristic_buffer_20261027a.md give a bounded floored envelope satisfying an ordinary nonlocal upper parabolic inequality, including viscosity inputs and a transported spatial buffer. Two separate combined reviews are saved. The buffer error integrates to O(alpha B T^(1+sigma) r_x^(-sigma)); the crude far-velocity connection costs T^(1+sigma) r_x^(2d), leaving a spatial-power loss. There is no original-fibre comparison yet.
- SGP: stationary_subcritical_growth_profile_20261027a.md, particularly SGP7, constructs radial log-periodic stationary viscosity profiles in EVERY d. TVA yields genuine bounded classical admissible sequences, forcing any proposed exponent at sufficiently large contrast Gamma to obey alpha<=C_(d,sigma)/Gamma. Separate SGP7 audit is radial_log_plateau_profile_independent_audit_20261027a.md. This is an exponent ceiling, not a counterexample at fixed Gamma to all positive exponents.
- SD: fixed_order_small_jump_diffusion_occupation_20261027a.md establishes accelerated small-jump diffusion convergence and a coarse enlarged-set occupation bound. Returning to the original process pays exp(-C epsilon^-2); arbitrary moving microscopic sets remain uncontrolled.
- AVF: averaged_velocity_terminal_focus_interface_20261027a.md adapts the saved actual finite-shell focusing construction to deterministic X0 and one fixed full-dimensional initial velocity density, ruling out uniform fixed-terminal spatial Lebesgue minorization/UI. For the single-focus subclass it also proves mutual spatial overlap by contraction of translated initial focal laws. The general hidden velocity state prevents that representation. Separate interface audit is averaged_velocity_focus_independent_audit_20261027a.md, conditional on the precisely quoted saved FT1 input.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

The exact all-order target remains unresolved. TVA closes the former classical-to-viscosity gap; genuine parameter openness and explicit continuation are now available. What remains is a structural positive exponent at every fixed order, equivalently positive-growth ancient viscosity Liouville, including possible positive lower endpoints of the good set. Uniform endpoint exponent/constants would suffice but are not proved.

The contact route has reduced a small-exponent obstruction to two almost constant velocity fibres at separated physical time/space points. The floored parabolic envelope can select different spatial winners at each velocity. A comparison retaining physical winners or paying the rare-connection/localization loss remains missing. The probability route still needs unweighted projected physical-spacetime occupation, mutual actual killed spatial overlap, or another critical-density argument. Terminal concentration is not itself an obstruction to mutual overlap or to backward Holder regularity. No finite numerical result is a continuum certificate.

## ACTIVE_ROUTES_AND_WORKERS

Root: integrates and independently audits load-bearing proofs, tests continuation and contact alternatives, maintains navigation and remote milestones.
viscosity_approximation: TVA/TRC completed and audited; now tests a full-structure analytic/averaging route beyond already saved slab Fourier bounds.
near_local_audit: continuation, endpoint/fibre and VCB audits completed; now tests time-integrated averaged-fibre overlap, keeping terminal focusing separate.
direct_hitting: ELC/BPE/VCB completed and reviewed; now tests whether characteristic-window comparisons can control physical winners without the identified spatial-power loss.
Workers create distinct notes; root alone edits checkpoint/navigation and pushes. Separate LLM scrutiny is not formal verification.

## REJECTED_OR_PARKED_ROUTES

Do not restart universal global proper or bounded-separation coupling costs at high contrast: saved all-joint obstruction applies. Generic endpoint concentration, unweighted outflow uniform integrability, and several frozen-prior/passive-current shortcuts have explicit counterexamples. Two separately one-sided regularizations cannot be treated as a two-sided approximating sequence. Local source barriers do not automatically transfer to fractional operators. See checkpoint_before_20261027a.md and source-index entries for exact scopes.

## NEXT_ACTION

Use the genuine viscosity pair-envelope inequality to seek a transfer between the two ZEP/QPS fibres, explicitly tracking physical spatial winners and the rare-connection loss. In parallel test time-integrated mutual overlap for actual fibre-averaged laws and structural lower-endpoint control not already exhausted by QOC. Preserve exact hypotheses: neither forward concentration examples nor positive-exponent ceilings settle the target. Continue substantive research through the fixed active window.

## PRESERVATION

The complete inherited checkpoint is checkpoint_before_20261027a.md; supporting arguments remain intact. Initial new-window commit 433ec0b23e0a38760bbd57f5706912891cf84a43 and first substantive commit 1d3f13562119bc09b4182e9ad736b05b8218ef6a were advanced to main and read back. The second substantive milestone is being synchronized using the complete existing remote base tree and expected-head non-force update. Research remains active; no background continuation after a final response is claimed.
