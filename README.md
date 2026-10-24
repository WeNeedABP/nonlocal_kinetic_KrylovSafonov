# nonlocal_kinetic_KrylovSafonov

Research on the interior Holder estimate for kinetic nonlocal equations with measurable increment-even stable-like kernels.

**Current status: the unrestricted target is unresolved.** No proof or counterexample for the full kernel class is claimed, including in spatial dimensions two and three.

## Start here

- [SUMMARY.md](SUMMARY.md): current research index, source hashes, claim scopes, and open obligations. Read this first on resumption.
- [checkpoint.md](checkpoint.md): exact target, execution record, current routes, and next concrete task.
- [launch_message.txt](launch_message.txt): preserved original instructions and target.
- [mathematical_research_goal.md](mathematical_research_goal.md): research procedure.

## Independently reviewed partial results

The following prove the target-shaped estimate in the explicit local C1 in time and position / C2 in velocity classical domain, with bounded measurable exterior velocity data and essential solution/source norms.

| Kernel restriction | Proof | Review | Additional constant dependence |
| --- | --- | --- | --- |
| Uniformly small perturbation of an arbitrary measurable time-dependent additive reference | [time_dependent_reference_holder.md](time_dependent_reference_holder.md) | [time_reference_audit.md](time_reference_audit.md) | Reference ellipticity bounds; no radial or time regularity norm |
| Arbitrary measurable base, radius and direction; sufficiently small ellipticity contrast | [small_contrast_holder.md](small_contrast_holder.md) | [independent audit](small_contrast_independent_audit.md), [second audit](small_contrast_holder_audit.md) | None beyond d, s, lambda, Lambda within the small-contrast regime |
| Independent of jump radius; arbitrary measurable base and angular dependence | [angular_holder.md](angular_holder.md) | [angular_holder_audit.md](angular_holder_audit.md) | None beyond d, s, lambda, Lambda |
| N fixed symmetric measurable increment regions | [finite_partition_holder.md](finite_partition_holder.md) | [finite_partition_audit.md](finite_partition_audit.md) | N |
| Summably separated radial and base/angular coefficients | [radial_factorization.md](radial_factorization.md) | [radial_factorization_audit.md](radial_factorization_audit.md) | The specified representation norm |

These are proper subclasses, in all spatial dimensions. The reviews are separate written LLM mathematical checks, not formal verification or external expert certification.

## Full-class work and intermediate notes

[conditional_holder_bridge.md](conditional_holder_bridge.md) proves the conditional route from a uniform projected spacetime occupation bound to Holder continuity. That occupation premise remains unproved. The alternative spatial-overlap route is recorded in [relative_variance.md](relative_variance.md) and [label_insertion.md](label_insertion.md).

The [Kakeya interface](kakeya_occupation_interface.md) identifies the additional quantitative measure-control step that a low-dimensional argument would need. Forward-density concentration and geometric toy constructions in this repository are explicitly scoped; they are not counterexamples to the requested backward Holder estimate.

Intermediate calculations, failed approaches, and audits are preserved as repository files and indexed in SUMMARY.md. The 2026-10-24 continuation is checkpointed with its actual timing and all completed proof/audit files. The earlier three-hour window ended and was not silently renewed.

### Current continuation notes

- [Refreshment comparison](refreshment_probe.md) and [actual/free-flight estimate](refreshment_audit_probe.md): quantitative results; modified-law overlap remains open.
- [Potential reformulation](near_local_potential.md), [projected-potential bridge](projected_potential_bridge.md), [Stein posterior estimate](posterior_flux_probe.md), and [Bessel linear-flux reduction](bessel_potential_bridge.md): audited one-dimensional reductions with a specific unresolved entropy term.
- [Temporal profiles](temporal_profile_probe.md), [stationary profiles](stationary_profile_extension.md), and [small correctors](lacunary_corrector_probe.md): checked exclusions of particular counterexample mechanisms.
- [Finite-cutoff overlap reduction](finite_activity_overlap.md): exact conditional inequality with explicit approximation errors.
- [Small-contrast probe](small_contrast_probe.md): an obstruction to one linear perturbative method, not to the target estimate.

- [Small-contrast Hölder theorem](small_contrast_holder.md) and [one-block coupling](small_contrast_coupling_lemma.md): a new checked partial theorem in all dimensions, with no radial regularity assumption.
- [Contrast continuation calculation](contrast_continuation_probe.md): exact limits of the present perturbative certificate; no refutation of arbitrary-contrast regularity.

- [Fixed additive reference](additive_reference_holder.md) and [measurable time-dependent reference](time_dependent_reference_holder.md): reviewed extensions to small perturbations of references with arbitrary radial shape and possibly large ellipticity contrast.

The corresponding audit files and frozen versions are listed in SUMMARY.md.
