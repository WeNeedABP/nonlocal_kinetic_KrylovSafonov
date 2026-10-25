# nonlocal_kinetic_KrylovSafonov

**The unrestricted target remains unresolved.** The problem asks for a uniform
Euclidean interior Holder estimate for bounded classical solutions of kinetic
nonlocal equations with arbitrary measurable increment-even stable-like
kernels. Increment evenness is not pair symmetry. The complete authoritative
statement is in [launch_message.txt](launch_message.txt), copied verbatim in
[checkpoint.md](checkpoint.md). No extra radial, small-contrast, or geometric
assumption may be added to the requested result.

## Navigation

- [checkpoint.md](checkpoint.md): exact target, fixed execution deadline,
  current results, and next mathematical obligation.
- [SUMMARY.md](SUMMARY.md): source hashes and scoped summaries of all research
  notes. Use it to locate proofs; inspect the supporting arguments before reuse.
- [mathematical_research_goal.md](mathematical_research_goal.md): procedure.
- [Previous continuation report](continuation_report_20261025_6h.md): the
  completed six-hour investigation and its remaining interfaces.
- [Current execution record](execution_window_20261025_4h.md): new four-hour
  window, 25 October 2026, 18:35:03–22:35:03 UTC. The deadline stays fixed.

## Strongest established results

The target-shaped estimate has written proofs and separate LLM reviews for
proper subclasses: [small ellipticity contrast](small_contrast_holder.md),
[radius-independent angular coefficients](angular_holder.md),
[position-independent kernels](spatially_homogeneous_holder.md),
[one affine spacetime phase in every dimension](affine_phase_holder_all_dimensions.md),
and [finitely many affine interfaces](finite_hyperplane_phase_holder.md).
The last case has an additional interface-count dependence. Countable phase
switching requires the [specified temporal packing condition](affine_phase_packed_switching.md).
Other restricted results and reviews are indexed in SUMMARY.md. The precise
classical domain used in these proofs is local C1 in time/position and C2 in
velocity, with essential norms and bounded measurable exterior velocity data.

Full-class auxiliary results include [multiscale spatial energy](multiscale_spatial_energy_20261025.md),
[many-copy logarithmic spread](many_copy_log_spread_20261025.md),
[moment-free inverse-spread estimates](many_copy_fractional_spread_20261025.md),
and [kinetic spread barriers](many_copy_kinetic_log_signed_20261025.md).
They do not imply arbitrary-set projected occupation. Fixed particle
populations must not be silently replaced by changing spatial groups.

The new [fractional crossing supermartingale](fractional_rank_supermartingale_20261025b.md)
has a [separate whole review](fractional_rank_supermartingale_audit_20261025b.md).
It gives a moment-free crossing budget for fixed populations even with
predictably coupled kernels. Spatial reselection remains unpaid.

## Conditional routes and current bottleneck

[Projected occupation implies Holder](conditional_holder_bridge.md) in the
stated classical domain. [APC](adaptive_pair_collision_20261025.md) reduces
the one-dimensional occupation estimate to the exact signed time-integrated
transport bound AT_theta. This premise is unproved.

The reviewed [bounded convex spread entropy](bounded_convex_spread_entropy_20261025b.md)
has bounded endpoints, singular collision dissipation, and conditional
density-power coercivity. The simpler reviewed [critical pair entropy](critical_pair_log_entropy_20261025b.md)
uses only two copies and gives projected L log L under its signed transport
premise, which would already suffice. Both retain an unpaid physical-time
weighted Fisher term; neither is a completed occupation theorem.

The new [tail transport coupling](tail_transport_coupling_20261025b.md)
gives arbitrary inverse powers for sufficiently many simultaneous copies.
The reviewed [linear-baseline bridge](linear_tail_baseline_bridge_20261025b.md)
constructs actual measurable-coefficient approximants with correct classical
test limits. [Convex tangent transfer](convex_tail_transfer_20261025b.md),
currently under whole review, transfers the stronger collision bound to the
original law after iid posterior averaging. It is not the refuted pointwise
independent-coordinate inequality.

**Next concrete action:** control the signed transport integral using actual
time evolution. A [critical quantile endpoint](quantile_secant_endpoint_20261025b.md)
removes a previous endpoint divergence, while retaining signed secant and
collision costs. A separate [solution-specific overlap reduction](extremal_solution_occupation_overlap_20261025b.md)
uses near-extremal backward energy; its required overlap lower bound is open.
Current review scopes are recorded in SUMMARY.md.

## Parked approaches

General terminal spatial integrability, full joint forward integrability,
generic spatial-drift absorption,
instantaneous pressure control of transport, and contact-only causal envelope
estimates have explicit scoped obstructions in SUMMARY.md. They do not
refute the target. Positive Riesz energy permits singular continuous
concentration. Existing local second-order results do not settle arbitrary
radial nonlocal kernels; the [source/interface check](local_source_radial_interface_20261025b.md)
retains the radial-label reselection charge. [Random-clock Gaussian smoothing](two_clock_gaussian_smoothing_20261025b.md)
still has a critical scale cost; covariance and covariance-derivative matrices
must not be confused. The [nonlinear commutator](nonlinear_smoothing_commutator_obstruction_20261025b.md)
cannot be absorbed instantaneously by Fisher plus pressure. Fixed-support
[profile numerics](extremal_profile_numerics_20261025b.md) have a forced tail-killing
gap and do not test a whole-space counterexample. Reviews are additional LLM
mathematical scrutiny, not formal verification or external expert certification.
