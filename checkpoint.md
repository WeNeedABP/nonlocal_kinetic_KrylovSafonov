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

## CURRENT_CANDIDATES_AND_OPEN_OBLIGATIONS

PSM: phase_area_supermartingale_20261025c.md derives a positive Gram-regularizer derivative and a dynamic phase-area supermartingale for actual simultaneous-tail coupled populations, with positive-age future hitting bounds and carefully scoped stopping selection. Separate review active. Iid marginal convex transfer must not be confused with iid-path Doob bounds or rank reselection.

CLR: capped_reset_linear_energy_20261025c.md constructs an actual likelihood-capped added-reset law, keeps all original jumps, and claims linear near-extremal energy transfer plus an explicit overlap loss against the uncapped law. Whole separate review capped_reset_linear_energy_audit_20261025c.md found no gap in its explicit actual-law interface. Positive projected overlap itself remains unproved.

The signed-transport worker is testing a concrete multiscale posterior-loop obstruction to nonlinear higher-copy MHP monotonicity at constant mean; this is not yet accepted as a theorem. Root is checking MMP-based pressure corrections. The reset worker is deriving the exact time-synchronization charge after reset-state minorization. The radial worker is analyzing the posterior-ratio commutator while preserving the already known signed incoming/outgoing cancellation. The phase worker is examining convex measure-state transfer and its spatial conditioning charge.

## ACTIVE_ROUTES_AND_NEXT_ACTION

1. Derive and audit the exact nonlinear MHP circulation. If its two-scale failure is confirmed, park bare MHP monotonicity and use only the valid CND linearization/HSR identities; no extra local entropy can silently remove a demonstrated circulation.
2. For the mass/momentum correction, control the exact pressure pairing and weighted Hilbert commutator, especially with a low-spread weight. The constant-density Gaussian cancellation is only a diagnostic.
3. Use actual capped-reset laws to seek uniform positive projected overlap. The current obstacle is physical-time synchronization, not merely a spatial reset-state minorant.
4. Use PSM only with its actual coupled law or justified convex measure-state transfer; quantify every conditioning/reselection charge.

Alternative: derive a solution-specific oscillation estimate bypassing arbitrary-set projected occupation. No such full-class estimate is presently established.

## PARKED_ROUTES

Preserve existing scoped failures: full joint forward UI, general terminal spatial UI, generic spatial-drift absorption, instantaneous pressure-only transport control, frozen/moving unsigned radial-label information, pure phase-area moment-to-UI inference, contact-only causal envelopes, and fixed-support numerical profile searches. None refutes the exact target. Do not restart unchanged.

## ACTUAL_WORKER_AND_PERSISTENCE_STATE

Root owns README, SUMMARY, checkpoint and upstream updates. Live research workers: signed_transport, solution_overlap, phase_selection, radial_physical_entropy. Existing review workers audit_pas and audit_cantor are reused sequentially; their provenance is recorded in each audit. Separate LLM checks are mathematical scrutiny, not formal certification or expert review.

Initial upstream main d6bad21a0c0023af9102b8f5b9270936961c94df was rechecked unchanged before this milestone preparation. New files are saved locally; the pending first milestone update must be independently verified before claiming a successful push. Older progress remains in prior execution records and Git history. No background continuation is claimed after an eventual final response.
