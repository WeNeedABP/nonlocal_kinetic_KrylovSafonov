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

NEW authorized PROJECT_WINDOW_BUDGET: 8 hours. Observed start 2026-10-27T12:12:52Z; FIXED DEADLINE 2026-10-27T20:12:52Z (Europe/Zurich 13:12:52 to21:12:52). Orientation included. Explicit eight-hour field controls over the later four-hour template references. This deadline remains fixed across resumptions. AUTO research ACTIVE. Prior windows remain closed. See execution_window_20261027_8h_a.md.

## CHECKED_RESULTS_AND_EVIDENCE

Inherited claims below are navigation, not substitute proofs; current workers are inspecting precise supporting arguments.

- Near-local exact-target corollary NTC: for each d,lambda,Lambda there exists s_bar<1 such that the exact target estimate holds for s>s_bar. Source near_local_exact_target_corollary_20261026b.md, with local_kinetic_viscosity_pucci_bridge_20261026b.md and near_local_weighted_holder_blowup_20261026b.md. Primary-source and full-chain reviews are saved. Threshold existential and contrast dependent; lower orders remain open.
- FVO fixed-order openness (its viscosity premise is now supplied by TVA below): continuous-viscosity ancient nonlocal Pucci Liouville at sigma0=2s0 implies estimates for nearby orders. See fixed_order_viscosity_liouville_openness_20261027.md and its independent audit. Classical Holder implies only classical Liouville. Intermediate nonlocal tails survive.
- JSR one-sided smoothing residual: nonlocal_jensen_uniform_residual_20261026b.md. By itself it does not supply a common two-sided approximation; the new TVA construction does.
- Existing small-contrast all-order and one-dimensional stationary theorems, original-process approximation and source-free stopped replacement, and high-contrast global coupling-cost obstructions are retained in their proof files and the previous checkpoint. They do not resolve the full target.

## CURRENT_WINDOW_CHECKED_PROGRESS

Observed milestone2026-10-27T12:29:29Z, elapsed16m37s from the fixed start; research ACTIVE.

- TVA: two_sided_classical_viscosity_approximation_20261027a.md constructs one sequence of bounded classical approximants to every bounded continuous fixed-order viscosity Pucci sandwich on compact interior cylinders. EXACT lambda/Lambda, increment evenness, whole-velocity bound M+o(1), and source bound |h_n|<=H exactly, including h_n=0 if H=0. It solves a smooth finite-jump nonlinear remainder over a full stable baseline between ordered one-sided barriers. Independent audit two_sided_approximation_independent_audit_20261027a.md and parent reconstruction two_sided_approximation_parent_reconstruction_20261027a.md found no material gap; BUC topology and closed-time-neighborhood details are explicitly repaired. This is not formal verification.
- GPO: good_parameter_openness_liouville_equivalence_20261027a.md proves the precise classical/continuous-viscosity Liouville equivalence and joint openness in(sigma,lambda,Lambda), using TVA and FVO. Root checked the parameter-tail passage. No closedness assertion is made.
- ADC: all_order_positive_diffusion_crossover_20261027a.md proves an all-order auxiliary estimate with added epsilon A:D_v^2 and loss C epsilon^(-beta/(2-sigma)); only an upper stable bound is needed for the jump remainder. Parent reconstruction adc_parent_reconstruction_20261027a.md verifies the entire tail, crossover and interpolation calculation. This loss is an upper bound, not a proved necessity, and is not uniform as epsilon->0.
- Fresh near-local audit: near_local_chain_fresh_audit_20261027a.md independently reconstructed NLB/VP/NTC and primary Hao--Zhang geometry; no material gap found in the proper near-local theorem.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

The all-order estimate remains open. The former FVO classical-to-viscosity approximation gap is CLOSED by TVA. Fixed-order classical regularity and existence of a positive-growth continuous-viscosity Liouville exponent are equivalent, and the good parameter set is open. The remaining continuation obligation is lower-endpoint control of constants/exponents, or a direct Liouville theorem at a potentially bad endpoint, to reach all(0,2). Direct probability route: uniform unweighted projected physical-spacetime occupation or another critical-density hitting estimate; actual killed spatial overlap and full passive-current payment remain unproved. No finite numerical coupling result is a continuum certificate.

## ACTIVE_ROUTES_AND_WORKERS

Root: target recovery, proof integration, independent bottleneck derivation and preservation.
viscosity_approximation: TVA completed and audited; now investigates almost-zero-exponent ancient profiles.
near_local_audit: near-local/TVA audits and ADC completed; now investigates quantitative parameter continuation without jet-dependent losses.
direct_hitting: actual doubled Holder contact and buffered-annulus comparison; tests whether the small exponent forces velocity flatness.
Workers may create distinct notes; root alone edits this checkpoint and navigation files. Separate LLM scrutiny is not formal verification.

## REJECTED_OR_PARKED_ROUTES

Do not restart universal global proper or bounded-separation coupling costs at high contrast: saved all-joint obstruction applies. Generic endpoint concentration, unweighted outflow uniform integrability, and several frozen-prior/passive-current shortcuts have explicit counterexamples. Two separately one-sided regularizations cannot be treated as a two-sided approximating sequence. Local source barriers do not automatically transfer to fractional operators. See checkpoint_before_20261027a.md and source-index entries for exact scopes.

## NEXT_ACTION

Use the now proved TVA/GPO bridge to attack lower-endpoint control: quantify perturbation of order without dependence on uncontrolled approximation jets, or derive a contradiction for normalized ancient profiles with arbitrarily small positive growth. In parallel test an actual doubled-contact comparison that converts the alpha transport factor into uniform velocity flatness, retaining spatial localization and nonlocal tails. Continue substantive research within the fixed window.

## PRESERVATION

The full inherited checkpoint is preserved as checkpoint_before_20261027a.md; supporting arguments remain untouched. Initial new-window navigation update was committed, advanced to main, and read back at433ec0b23e0a38760bbd57f5706912891cf84a43. First substantive milestone is being synchronized. No background continuation is claimed.
