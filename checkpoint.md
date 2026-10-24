# Research checkpoint

PROJECT_STATE_AND_TARGET_VERSION: Active continuation, target v1, UNRESOLVED. Four proper-subclass Holder theorems and several auxiliary reductions are independently checked. No complete full-target candidate exists.

REPOSITORY: /workspace/scratch/b282e7b5b8aa; GitHub lukasniebel/nonlocal_kinetic_KrylovSafonov, branch main; GIT_SYNC COMMIT_AND_PUSH. The local .git is a read-only placeholder. Authorized commits use GitHub tree/commit/ref APIs with an expected-head lease, preserving untouched files.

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

Prove the displayed Euclidean interior Holder estimate for every stated kernel and bounded classical solution, with constants only d,s,lambda,Lambda, or refute it at one fixed parameter tuple for every positive exponent. Increment-evenness is not pair symmetry. Exterior velocity data are bounded on the entire strip; the equation is local in x and base velocity. No radial regularity or small contrast is allowed in the full target. Existing partial theorems use the explicit local C1(t,x)/C2(v) classical domain with compact-continuous derivatives; no extension to merely conditionally convergent PV is claimed.

## EXECUTION

The original genuine three-hour window was 2026-10-23T12:11:42Z to 2026-10-23T15:11:42Z, with closing checkpoint at 15:12:02Z. That window is complete. User's new “Recover and continue” authorized the present interactive block, first observed 2026-10-24T14:05:55Z. It does not automatically renew a three-hour window. Actual timing is observed through shell clocks; no unattended continuation is assumed. Current milestone clock is 2026-10-24T15:13:01.868545+00:00; research is active. The small-contrast candidate has passed two written reviews; a fixed-additive-reference extension is being checked.

## CHECKED_RESULTS

**New arbitrary-radial small-contrast Holder theorem.** SH1–SH6 in small_contrast_holder.md, with complete SCC1–SCC4 coupling in small_contrast_coupling_lemma.md, establish the target-shaped estimate in all dimensions when (Lambda-lambda)/(Lambda+lambda)<=epsilon_*(d,s). The radius, direction and base dependence are otherwise arbitrary measurable. Two separate written audits, small_contrast_holder_audit.md and small_contrast_independent_audit.md, found NO_GAP_FOUND at frozen main proof 4962c5331f142199a498714e2e0ec9a2bd78e2bb and companion 6b5f84f0efb856192bf0f1fa46554a55ecce124a. The proof uses fractional-distance contraction over shrinking synchronized blocks, own-exit Lyapunov telescoping without a false coadaptedness claim, and extremal/cutoff comparisons preserving essential norms. It has no extra radial-complexity constant, but DOES impose small contrast and the stated classical domain. This is not the unrestricted target.

**Partial Holder theorems, all d including d=2,3.** AH1–AH7 in angular_holder.md prove the target-shaped estimate for radius-independent measurable base/angular coefficients, with no extra constant dependence. FP1–FP4 in finite_partition_holder.md allow N fixed symmetric measurable increment cells, with constants additionally depending on N. RF1–RF5 in radial_factorization.md allow a summable separated radial/base-angular expansion, with constants additionally depending on its representation norm L. Each has a separate written audit indexed in SUMMARY.md. These proper subclasses retain essential source/solution norms and bounded measurable exterior velocity data. factorization_norm_probe.md and its audit show that the minimum L cannot be bounded solely by ellipticity.

**Conditional full-class Holder bridge.** CB1–CB7 in conditional_holder_bridge.md, independently checked in conditional_bridge_audit.md and support_audit.md, prove PO -> OS -> the target within the stated classical domain. PO concerns stopped projected (t,x) occupation uniformly over interior starts and every kernel equal to lambda below a microscopic cutoff and arbitrary admissible above it. CB7 constructs those actual processes and handles essential norms. PO remains unproved.

**New potential reductions, d=1 and 1<sigma=2s<2.** NP1–NP6 in near_local_potential.md give a compact probability velocity potential, scalar collision coefficient and exact special transport flux. PP1–PP5 in projected_potential_bridge.md show that uniform entropy of this velocity-smoothed killed law implies PO and isolate one signed flux absorption inequality; projected_potential_audit.md checks the complete reduction, including finite signed sources and the horizon-killing atom. PF1–PF4 in posterior_flux_probe.md give a positive Stein potential and an O(2-sigma) integrated posterior-variance budget, with a disclosed shared-context audit. BP1–BP3 in bessel_potential_bridge.md give another positive potential whose commutator is exactly linear: Tg=A_beta(ag)-beta partial_x partial_v (1-partial_vv)^(-1)g + finite measure source. Two separate reconstructions in bessel_potential_audit.md found no gap. Neither potential route estimates the decisive mixed entropy term.

**New full-class qualitative exclusions.** TP1–TP4 in temporal_profile_probe.md exclude nonconstant bounded backward selfsimilar and logperiodic focusing profiles in their specified classical domains. SP1 in stationary_profile_extension.md excludes bounded stationary kinetic-degree-zero puncture profiles in every dimension. LC1 in lacunary_corrector_probe.md rules out uniformly small velocity correctors for a steep spatial oscillation with bounded source. Separate audits verify these restricted no-go results. They do not exclude general scale-dependent counterexamples or establish a uniform modulus.

**New actual-law mixing reductions.** FR1–FR6 in refreshment_probe.md give finite-rate likelihood comparison, quantitative transfer of modified-law overlap to original label loss, and local confinement. RR1–RR3 in refreshment_audit_probe.md compare actual refreshed dynamics to free flight in transport distance, not total variation. FA1–FA4 in finite_activity_overlap.md give a rigorous finite-cutoff posterior identity and a spatial-overlap reduction with initial-overlap and small-jump errors explicit. Their audits are indexed; the required actual spatial overlap is still open.

**Important older support and obstructions.** ER1–ER3 give extremal realization and scaling. Velocity-slab occupation, moving-projection bounds, the monokinetic structure of a singular projected part, and scoped label insertion are checked in the indexed notes. Actual forward joint concentration (IM/FT) and terminal projected concentration (N10) do not refute backward Holder regularity. SC1–SC4 in small_contrast_probe.md, separately audited, show that a particular linear Lp perturbation/graph-norm absorption fails at every fixed positive contrast. This does not exclude a nonlinear coupling proof at small contrast.

## CONDITIONAL_RESULTS_AND_OPEN_OBLIGATIONS

The unrestricted target remains unresolved, including in d=2,3. Sufficient alternatives are: cutoff-uniform projected occupation PO; actual two-law spatial overlap plus the verified local/full-rate interfaces; or direct uniform oscillation reduction OS. Failure of PO alone would not refute the target. A disproof requires a bounded classical family defeating every positive exponent at a single fixed ellipticity tuple.

For the potential route, PP5.4 asks, uniformly over the actual CB7 cutoff laws, interior starts and epsilon>0,

    I_epsilon <= theta integral_0^T H(S_epsilon g_t) dt + C, theta<1,
    I_epsilon = -integral_0^T integral_epsilon^1 integral (S_h F) partial_x log(1+S_h g).

This precise signed inequality would yield PO for d=1, s>1/2 in the stated classical domain. The Bessel version has F=-beta partial_v Rg, R=(1-partial_vv)^(-1), so the remaining term is beta integral partial_v(Rp_h) partial_x log(1+p_h). No such bound has been proved. The small posterior budget alone is insufficient.

## ACTIVE_ROUTES

User permits proving d=2,3 first if Kakeya is needed. The quantitative Kakeya interface in kakeya_occupation_interface.md has been checked, but actual measure domination and directional budget remain unproved; spatial d corresponds to ambient d+1. Full-dimensional Kakeya conclusions or mere path proximity cannot replace those obligations.

The arbitrary-radial small-contrast shrinking-block argument is now a checked partial theorem, as recorded above. contrast_continuation_probe.md gives explicit calculations showing why scalar re-centering, a direct variable-reference coupling, the existing Holder norm, and literal iteration of the same contraction certificate do not remove the extra contrast condition. These are method obstructions, not target counterexamples.

A focused extension to small perturbations of an arbitrary fixed translation-invariant even reference kernel is under construction. Its reference can have large fixed ellipticity contrast and arbitrary radial shape. The missing check is uniform weighted reference-density control after kinetic scaling without homogeneity, then the same localization/comparison interfaces. This is an extension of the proper subclass, not arbitrary base oscillation.

The potential route above remains a separate active analytic mechanism. The reset route has quantitative comparison estimates, but no verified modified-law overlap.

## REJECTED_OR_PARKED_ROUTES

Do not restart naive divergence cancellation, full joint forward entropy, fixed-terminal spatial UI, slab-only averaging, direct local-barrier transfer, moment-only closure, the refuted linear small-contrast Lp absorption, or broad numerical coupling sweeps without a new mechanism. Exact obstructions and reopening conditions are indexed in SUMMARY.md. No geometric toy in this repository is an admissible full-target counterexample.

## ARTIFACTS_AND_ACTUAL_WORKER_STATE

The exact target was saved first; launch_message.txt preserves the filled launch. Procedure blob 64805277286a091ae28f0cbea6b485e5fb8ce8d3 remains unchanged and has been read completely. SUMMARY.md indexes research Markdown with source hashes. No full-target audit_packet.md exists because there is no complete full-target candidate.

The prior block's final main commit is 61e68fa47552c2a4d718dcf1c6eae035c1dcfb03. This block pushed and verified milestones 476c021bd71f04d2e086bb0bc341aeed4ad3b8c1 and 31e8fce50f992c5f08eafadd8a2038e29de842ae. The README now exposes the research navigation, answering the user's request to store intermediate work visibly in the repo. The potential notes and audits were subsequently pushed and verified at a14c9e7cb229593fccf3615afb4c99e3ec9a62f5. Root now pushes the completed small-contrast proof, both audits and continuation obstruction. Root owns checkpoint/SUMMARY; theorem_interface writes the fixed-reference extension and small_contrast_independent_audit checks it. Other new proofs are frozen and reviewers completed. No work is promised after this execution block ends.

## NEXT_ACTION

Complete and audit the fixed-additive-reference extension, explicitly controlling the family of rescaled Levy densities. Then retain the exact full-target bottleneck: uniform contraction/spreading for unrestricted measurable base variation, without relying on an unproved variable-reference stability estimate. All newly checked intermediate results must be pushed and indexed before handoff.

## ALTERNATIVE_ACTION

Estimate the exact signed Bessel entropy flux above, using its linear resolvent structure and actual-law equation. A valid estimate must be uniform in the microscopic cutoff and auxiliary smoothing scale; arbitrary-prior pointwise drift bounds are not sufficient.
