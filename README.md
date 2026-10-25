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

The new [bounded convex spread entropy](bounded_convex_spread_entropy_20261025b.md)
integrates many-copy inverse powers over their regularization scale. It has
bounded endpoints, retains singular collision dissipation, and yields a
density-power estimate conditionally on its signed transport bound. Its
dual transport estimate reduces the remainder to the already paid pressure
and a weighted spatial Fisher term. Its current review status is recorded
in the note/index; the Fisher/transport premise remains open.

**Next concrete action:** control that signed transport integral using actual
time evolution, or pay the spatial group-selection flux in the many-copy
method. A nonlinear mass-based smoothing has the desired Fisher weight but
creates a cubic commutator; the [exact countercheck](nonlinear_smoothing_commutator_obstruction_20261025b.md)
rules out instantaneous absorption by Fisher plus pressure.

## Parked approaches

General terminal spatial integrability, generic spatial-drift absorption,
instantaneous pressure control of transport, and contact-only causal envelope
estimates have explicit scoped obstructions in SUMMARY.md. They do not
refute the target. Positive Riesz energy permits singular continuous
concentration. Existing local second-order results do not settle arbitrary
radial nonlocal kernels; the [source/interface check](local_source_radial_interface_20261025b.md)
retains the radial-label reselection charge. Reviews are additional LLM
mathematical scrutiny, not formal verification or external expert certification.
