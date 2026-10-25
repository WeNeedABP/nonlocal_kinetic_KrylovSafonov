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
| Finitely many affine spacetime interfaces; each cell has an arbitrary affine-phase kernel | [finite_hyperplane_phase_holder.md](finite_hyperplane_phase_holder.md) | [whole audit](finite_hyperplane_phase_holder_audit.md) | Number N of interfaces; uniform over angles and offsets |
| Countably many affine-phase time pieces with uniform temporal packing; perfect Cantor cuts allowed | [affine_phase_packed_switching.md](affine_phase_packed_switching.md), [geometric gap condition](phase_gap_condition.md) | [whole audit](affine_phase_packed_switching_audit.md), [gap audit](phase_gap_condition_audit.md) | Packing A, theta, or the equivalent uniform gap fraction kappa |
| One affine spacetime phase at+b dot x; arbitrary measurable base velocity, radius and direction, in every dimension | [affine_phase_holder_all_dimensions.md](affine_phase_holder_all_dimensions.md), [occupation theorem](affine_phase_occupation_all_dimensions.md) | [whole combined audit](affine_phase_holder_all_dimensions_audit.md) | None beyond d, s, lambda, Lambda; uniform phase direction |
| Independent of position; arbitrary measurable time, base velocity, radius and direction, at arbitrary contrast | [spatially_homogeneous_holder.md](spatially_homogeneous_holder.md), [Fourier lemma](spatially_homogeneous_fourier.md) | [spatially_homogeneous_audit.md](spatially_homogeneous_audit.md) | None beyond d, s, lambda, Lambda |
| Countably many prescribed closed-focus phases, including geometric accumulations | [switched_focus_holder.md](switched_focus_holder.md) | [switched_focus_holder_audit.md](switched_focus_holder_audit.md) | A uniform time-partition packing exponent theta and bound A |
| One prescribed closed-focus phase x+(Tstar-t)v, arbitrary measurable phase and increment dependence | [closed_focus_holder.md](closed_focus_holder.md), [occupation lemma](closed_focus_occupation.md) | [closed_focus_audit.md](closed_focus_audit.md) | None beyond d, s, lambda, Lambda; uniform over real Tstar |
| Uniformly small perturbation of an arbitrary measurable time-dependent additive reference | [time_dependent_reference_holder.md](time_dependent_reference_holder.md) | [time_reference_audit.md](time_reference_audit.md) | Reference ellipticity bounds; no radial or time regularity norm |
| Arbitrary measurable base, radius and direction; sufficiently small ellipticity contrast | [small_contrast_holder.md](small_contrast_holder.md) | [independent audit](small_contrast_independent_audit.md), [second audit](small_contrast_holder_audit.md) | None beyond d, s, lambda, Lambda within the small-contrast regime |
| Independent of jump radius; arbitrary measurable base and angular dependence | [angular_holder.md](angular_holder.md) | [angular_holder_audit.md](angular_holder_audit.md) | None beyond d, s, lambda, Lambda |
| N fixed symmetric measurable increment regions | [finite_partition_holder.md](finite_partition_holder.md) | [finite_partition_audit.md](finite_partition_audit.md) | N |
| Summably separated radial and base/angular coefficients | [radial_factorization.md](radial_factorization.md) | [radial_factorization_audit.md](radial_factorization_audit.md) | The specified representation norm |

These are proper subclasses, in all spatial dimensions. The reviews are separate written LLM mathematical checks, not formal verification or external expert certification.

There is also a reviewed [one-dimensional stationary theorem](stationary_holder.md), with arbitrary radial/base dependence and arbitrary contrast; [its audit](stationary_holder_audit.md) checks the nonzero-velocity parabolic interface against the primary source. It imposes stationarity and does not settle the time-dependent target.

## Full-class work and intermediate notes

[conditional_holder_bridge.md](conditional_holder_bridge.md) proves the conditional route from a uniform projected spacetime occupation bound to Holder continuity. That occupation premise remains unproved. The alternative spatial-overlap route is recorded in [relative_variance.md](relative_variance.md) and [label_insertion.md](label_insertion.md).

The [Kakeya interface](kakeya_occupation_interface.md) identifies the additional quantitative measure-control step that a low-dimensional argument would need. Forward-density concentration and geometric toy constructions in this repository are explicitly scoped; they are not counterexamples to the requested backward Holder estimate.

Intermediate calculations, failed approaches, and audits are preserved as repository files and indexed in SUMMARY.md. The 2026-10-24 continuation is checkpointed with its actual timing and all completed proof/audit files. The earlier three-hour window ended and was not silently renewed.

The previous six-hour continuation is preserved in [execution_window_20261024_6h.md](execution_window_20261024_6h.md). A new authorized window is active on 25 October 2026,07:12:16Z–13:12:16Z; actual milestones are in [execution_window_20261025_6h.md](execution_window_20261025_6h.md).

New intermediate proofs include [first affine-phase capture](backward_coupling_20261025.md), [one-dimensional fiber-flatness rigidity](compactness_rigidity_20261025.md), [velocity-modulus interpolation](velocity_modulus_interpolation_20261025.md), [Legendre contacts](kinetic_abp_20261025.md), and [projected entropy observation](broad_velocity_entropy_20261025.md). Their audits and exact remaining gaps are indexed in SUMMARY.md. None is claimed as a proof of the unrestricted estimate.

Recent positive mechanisms: [logarithmic contact collision budget](moreau_contact_budget_20261025.md), [stopped near-high paths](stopped_envelope_budget_20261025.md), and [concave-fiber maximum estimate](concave_fiber_maximum_20261025.md). Each has a written whole review. [Moving-face identities](moving_face_budget_20261025.md) retain the signed term still blocking the envelope argument. [Feedback diagnostics](feedback_renewal_numerics_20261025.md) include scripts and raw results. These intermediate results do not resolve the full target.

The current leading route is an [all-shell actual jump emission budget](annular_emission_budget_20261025.md), with a [whole audit](annular_emission_budget_audit_20261025.md). A [smoothed conditional-center identity](mollified_center_tracking_20261025.md) identifies a local spatial expansion charge; the multiscale closure remains open. [Large-jump killing](annular_emission_killing_20261025.md) retains the exact source cancellation.

The proposed causal contact-only maximum estimate has been refuted by [rounded tents](causal_tent_budget_obstruction_20261025.md), including the [full all-contact source below order one](central_tent_all_contact_obstruction_20261025.md). These are audited obstructions to that proof route, not counterexamples to the requested estimate. Exact [Legendre contact measures](causal_legendre_measure_20261025.md) and [Monge–Ampere energy identities](kinetic_monge_ampere_energy_20261025.md) remain useful auxiliary results. The unrestricted theorem remains unresolved.

The latest checked full-jump mechanisms are [compact-score centers](robust_kinetic_center_20261025.md), [actual core-mass damping](kinetic_core_mass_damping_20261025.md), and an [exact core-entry flux](conservative_core_entry_flux_20261025.md). [Whole-solution gap budgets](causal_dynamic_gap_budget_20261025.md) and [jump-energy control](causal_dynamic_gap_energy_20261025.md) use the PDE on noncontact branches as well. The central remaining issue is a multiscale entry/spreading estimate. [Periodic fan bounds](periodic_velocity_fan_budget_20261025.md) give a positive full-class check against one explicitly ruled-out concentration mechanism.

Further checked results include [moment-free joint-core escape](joint_core_escape_20261025.md), [fractional pair dispersion](fractional_dispersion_core_transfer_20261025.md) with its [all-order barrier extension](sublinear_velocity_barrier_20261025.md), and [density-weighted emission coercivity](weighted_emission_spatial_energy_20261025.md). They improve spatial concentration bounds but still allow singular continuous projections. The [Gaussian core entropy](gaussian_core_entropy_20261025.md) and [inverse-deficit inequality](cutoff_core_deficit_entropy_20261025.md) retain an unproved zero-smoothing trace. None is a proof of the requested estimate.

The latest [multiscale spatial energy theorem](multiscale_spatial_energy_20261025.md) has passed a whole audit. The [normalized density interaction](normalized_density_pair_probe_20261025.md) isolates a still-unpaid signed transport term. A new [actual-time contact construction](rate_limited_tent_contacts_20261025.md) and [general finite-scale contact bound](transport_record_contact_coverage_20261025.md) also passed audits; their constants do not yet give the requested estimate.

The [adaptive collision certificate](adaptive_pair_collision_20261025.md) now isolates one precise unproved signed transport bound that would complete the one-dimensional estimate. The [future-label entropy budget](partition_drift_entropy_20261025.md) and [secant-density interaction](secant_density_bony_20261025.md) are checked auxiliary tools for that remaining problem. The requested uniform estimate is still unresolved.

The six-hour continuation is checkpointed. **The exact target remains unresolved.** Start with the [current report](continuation_report_20261025_6h.md), the [many-copy spread barrier](many_copy_log_spread_20261025.md), and the [precise conditional transport reduction](adaptive_pair_collision_20261025.md). No background continuation is claimed.

### Current continuation notes

- [Refreshment comparison](refreshment_probe.md) and [actual/free-flight estimate](refreshment_audit_probe.md): quantitative results; modified-law overlap remains open.
- [Potential reformulation](near_local_potential.md), [projected-potential bridge](projected_potential_bridge.md), [Stein posterior estimate](posterior_flux_probe.md), and [Bessel linear-flux reduction](bessel_potential_bridge.md): audited one-dimensional reductions with a specific unresolved entropy term.
- [Temporal profiles](temporal_profile_probe.md), [stationary profiles](stationary_profile_extension.md), and [small correctors](lacunary_corrector_probe.md): checked exclusions of particular counterexample mechanisms.
- [Finite-cutoff overlap reduction](finite_activity_overlap.md): exact conditional inequality with explicit approximation errors.
- [Small-contrast probe](small_contrast_probe.md): an obstruction to one linear perturbative method, not to the target estimate.

- [Small-contrast Hölder theorem](small_contrast_holder.md) and [one-block coupling](small_contrast_coupling_lemma.md): a new checked partial theorem in all dimensions, with no radial regularity assumption.
- [Contrast continuation calculation](contrast_continuation_probe.md): exact limits of the present perturbative certificate; no refutation of arbitrary-contrast regularity.

- [Fixed additive reference](additive_reference_holder.md) and [measurable time-dependent reference](time_dependent_reference_holder.md): reviewed extensions to small perturbations of references with arbitrary radial shape and possibly large ellipticity contrast.

- [Stationary crossing gap](stationary_crossing_gap.md): reviewed derivative-free one-dimensional stationary rigidity and an explicit slowly evolving profile consequence.
- [Approximate-profile bridge](approximate_profile_bridge.md): a reviewed conditional route to actual counterexamples; the required profile family has not been constructed, and the stationary one-dimensional version is now excluded.
- [Variable-reference stability obstruction](variable_reference_stability.md): disproves a proposed uniform coefficient-stability premise, including monotone perturbations; it is not a Holder counterexample.
- [Gaussian potential entropy](gaussian_potential_entropy.md) and [smooth velocity entropy](smooth_velocity_entropy.md): precise conditional rectangles retaining one unbounded signed mixed term.
- [Reset-label identities](reset_label_observability.md): reviewed actual-law moment and dissipation estimates; the required spatial overlap remains unproved.

- [Terminal velocity and moving-tube bounds](terminal_velocity_barrier.md): reviewed full-class estimates; arbitrary small receiving sets remain uncontrolled.
- [Sequential focusing cascade](sequential_focusing_cascade.md) and [periodic phase probe](periodic_phase_probe.md): reviewed exclusions of precisely stated time-dependent profile mechanisms.
- [Reset collision interaction](reset_crossing_interaction.md): actual trace estimates and an obstruction to shrinking-interval label charges.

- [Harmonic energy gap](harmonic_energy_gap.md): reviewed frequency-uniform exclusion of arbitrary-amplitude single harmonics in one dimension.
- [Finite-label flux](finite_label_flux.md) and [additive amplitude gain](finite_label_amplitude.md): checked physical-time information estimates with their smoothing and independence restrictions explicit.

The corresponding audit files and frozen versions are listed in SUMMARY.md.

- [All-order spatial derivatives](all_sigma_spatial_derivatives.md) remove the first-moment restriction for position-independent coefficients. [Continuous-label flux](continuous_label_spatial_flux.md), [closed-focus flux](closed_focus_spatial_flux.md), and [countable concatenation](focus_flux_concatenation.md) retain their stated structural assumptions.
- [Finite temporal degree gap](finite_harmonic_gap.md) now has a complete separate review; its constants depend on the degree.

- [Terminal affine barriers](terminal_affine_barrier.md) now give full-class spatial-slab and affine velocity-graph anti-concentration. They do not control arbitrary measurable receiving sets.
- [Small transport tracking](small_transport_tracking_obstruction.md) rigorously blocks generic transport-error absorption; [sharp collision energy](full_class_collision_energy_sharp.md) and [Gaussian-label potential](gaussian_label_potential.md) retain exact positive information for the unresolved flux problem.
- [Finite convex-cover profile gap](convex_cover_profile_gap.md) includes dimensions two and three, with its additional profile geometry explicit.

- [Nonlinear terminal graph bounds](terminal_nonlinear_graph_bound.md) and [convex-slice occupation](convex_slice_occupation.md): reviewed full-kernel estimates with explicit receiving-geometry restrictions.
- [Radial relay probe](radial_relay_probe.md): reviewed limits of two proposed memory mechanisms; general correlated relays remain open.
- [General Gaussian matrix obstruction](gaussian_matrix_no_go.md): a reviewed limitation of one entropy absorption method, not a target counterexample.

- [Borel OSL graphs](dissipative_graph_barrier.md), [stationary BV graphs](stationary_bv_graph_occupation.md), and [separable moving BV graphs](moving_bv_graph_occupation.md): reviewed full-kernel tube estimates with explicit graph hypotheses.
- [Convex-geometry obstruction](convex_osl_geometry_obstruction.md): a zero-diffusion example shows why moment equations and convexity alone do not supply the missing graph regularity.

- [Finite affine-phase switching](affine_phase_switching.md): reviewed Holder estimate for at most N deterministic time pieces, with N-dependent constants.

- [Time-freezing reduction](time_freezing_reduction.md): full d1 Holder follows conditionally from occupation uniform over the number of autonomous time pieces; that premise UTA remains unproved.
- [Terminal-switching obstruction](terminal_switching_obstruction.md): the stronger terminal spatial estimate fails uniformly over those finite-piece families. This is not a Holder counterexample.
