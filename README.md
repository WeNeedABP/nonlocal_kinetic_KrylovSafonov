# nonlocal_kinetic_KrylovSafonov

**The exact all-order target remains unresolved. A near-local order band is proved.**
The problem asks for uniform Euclidean interior Holder regularity of bounded
classical kinetic solutions with arbitrary measurable increment-even
stable-like kernels. Increment evenness is not source--receiver symmetry.
The complete authoritative statement is [launch_message.txt](launch_message.txt),
retained verbatim in [checkpoint.md](checkpoint.md).

## Read next

- [Checkpoint](checkpoint.md): exact target, current results and obligations.
- [Source/hash index](SUMMARY.md): locate complete proofs and scoped reviews.
- [Research procedure](mathematical_research_goal.md).
- [Active window](execution_window_20261027_8h_a.md): 27 October 2026,
  12:12:52 to 20:12:52 UTC. The fixed deadline includes orientation.
- [Inherited checkpoint](checkpoint_before_20261027a.md): prior detailed state.

## Strongest established results

The [near-local corollary](near_local_exact_target_corollary_20261026b.md)
proves the exact target for every fixed d, lambda, Lambda and all s sufficiently
close to 1. Its [weighted blowup](near_local_weighted_holder_blowup_20261026b.md)
uses the [local viscosity bridge](local_kinetic_viscosity_pucci_bridge_20261026b.md).
A [fresh full-chain review](near_local_chain_fresh_audit_20261027a.md) checked
that chain and its primary diffusion source. The threshold is existential
and depends on contrast; this is not an all-order theorem.

The new [two-sided classical approximation](two_sided_classical_viscosity_approximation_20261027a.md)
closes the saved classical-to-viscosity gap with exact ellipticity,
increment evenness, whole-velocity bounds and exact source control,
including zero source. [Independent](two_sided_approximation_independent_audit_20261027a.md)
and [parent](two_sided_approximation_parent_reconstruction_20261027a.md)
reviews checked existence, comparison, tails and time neighborhoods.
Consequently [classical Holder regularity is equivalent to a positive-growth
viscosity Liouville theorem, and good parameters form an open set](good_parameter_openness_liouville_equivalence_20261027a.md).

[Quantitative continuation](quantitative_order_continuation_radius_20261027a.md)
now gives an explicit structural neighborhood from a known estimate,
with a chosen loss of exponent. Its radius can degenerate at a positive
lower endpoint. The [endpoint criterion](parameter_continuity_and_endpoint_criterion_20261027a.md)
passes estimates when exponent and constant remain uniform; it does not
prove that uniformity. [Positive local diffusion](all_order_positive_diffusion_crossover_20261027a.md)
gives an auxiliary all-order estimate with a quantified, nonuniform loss
as the added diffusion vanishes.

## Same-time contact and occupation reduction

Failure can now be reduced to [ancient profiles with sharp same-time
contacts](same_time_sharp_failure_profiles_20261027a.md).
The [weighted characteristic pair envelope](weighted_characteristic_pair_envelope_20261027a.md)
is globally nonnegative after taking the deficit and satisfies an ordinary
nonlocal parabolic supersolution inequality with source O(alpha).
Its [independent review](weighted_characteristic_pair_envelope_direct_audit_20261027a.md)
checks the full-tail and viscosity interface. An
[instantaneous estimate](instantaneous_weighted_pair_deficit_20261027a.md)
also bounds its stable-weighted deficit by O(alpha).

An [exact full-dimensional Levy coupling](full_dimensional_elliptic_levy_coupling_20261027a.md)
supplies the joint elliptic velocity operator. [Local contact extraction](parabolic_near_contact_extraction_20261027a.md)
and [near-extremal fibre purity](near_extremal_parabolic_contact_projected_separation_20261027a.md)
give genuine contacts, but their spatial winners can differ.
The [backward-range lemma](weighted_extrema_backward_range_20261027a.md)
supplies a fixed almost-[0,1] range on a backward strip. With TVA, the
[first independent jump formula](sharp_anchor_clipping_first_jump_overlap_20261027a.md)
then gives an O(alpha) upper bound for the common part of actual projected
occupation measures under one residual kernel retaining a full stable lower bound.
The [canonical same-clock reduction](canonical_same_clock_overlap_reduction_20261027a.md)
fixes both initial velocity laws, one kernel, the domain and horizon.
A [logarithmic separation budget](logarithmic_near_meeting_budget_20261027a.md)
also yields a weaker transport-cost criterion. The required **uniform
positive lower overlap bound remains open**.
The next action is to test this same-clock actual-law criterion, including
common full-dimensional initial velocity averaging, and alternative control
of the physical spatial winners.

## Constraints and parked routes

[Log-periodic stationary examples](stationary_subcritical_growth_profile_20261027a.md)
force an inverse-contrast upper ceiling on any admissible exponent in
every dimension. They do not refute existence of a smaller exponent at
any fixed contrast. [Initial-velocity averaging](averaged_velocity_terminal_focus_interface_20261027a.md)
still allows fixed-terminal spatial concentration; time-integrated
occupation and mutual overlap are different questions.
The [finite-chain occupation diagnostic](fibre_occupation_bellman_diagnostic_20261027a.md)
records code, fourteen runs and mesh/CFL checks; its atomic grids do not
certify a continuum assertion. A [diffusion comparison obstruction](diffusion_bridge_no_exponent_gain_20261027a.md)
shows that generic unsigned jet-error payment with the present added-diffusion
estimate loses, rather than improves, the available exponent.

The [all-joint proper-cost obstruction](qualitative_signed_truncation_proper_cost_20261026b.md)
and [bounded-separation extension](bounded_separation_cost_obstruction_20261027.md)
exclude universal global contractive coupling costs at high contrast.
They are method obstructions, not irregular PDE solutions. The original
stopped-law and posterior-energy results remain available in the inherited
checkpoint; same-time killed spatial overlap and the full passive current
are still unpaid. Do not restart a parked shortcut without a new reason.

Supporting proofs and computations are retained. Separate LLM reviews
are scrutiny, not formal verification.
