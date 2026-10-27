# nonlocal_kinetic_KrylovSafonov

**The exact all-order target remains open. A near-local order band is proved.**
The problem asks for uniform Euclidean interior Holder regularity of bounded
classical kinetic solutions with arbitrary measurable increment-even
stable-like kernels. Increment evenness is not source--receiver symmetry.
The complete authoritative statement is [launch_message.txt](launch_message.txt),
retained verbatim in [checkpoint.md](checkpoint.md).

## Read next

- [Checkpoint](checkpoint.md): exact target, latest state and obligations.
- [Source/hash index](SUMMARY.md): locate proofs and scoped reviews.
- [Research procedure](mathematical_research_goal.md).
- [Current research window](execution_window_20261027_8h_a.md):
  27 October12:12:52 to20:12:52 UTC; active. The previous window is closed
  and its full checkpoint is retained in [the prior checkpoint](checkpoint_before_20261027a.md).

## Strongest current results

The new [two-sided approximation theorem](two_sided_classical_viscosity_approximation_20261027a.md)
closes the saved classical-to-viscosity gap. It constructs classical
approximants with exact ellipticity, increment evenness and source bound
(including exact zero source), using one stable equation trapped between
smooth barriers. Its [independent audit](two_sided_approximation_independent_audit_20261027a.md)
checks existence, comparison, tails and the time-domain interface.
Consequently [classical regularity is equivalent to a positive-growth
viscosity Liouville theorem, and good parameters form an open set](good_parameter_openness_liouville_equivalence_20261027a.md).
This does not control a lower endpoint of that set.

The [near-local exact-target corollary](near_local_exact_target_corollary_20261026b.md)
proves that for every d,lambda,Lambda there is s_bar<1 such that the
requested estimate holds for s_bar<s<1, with exactly the allowed
hypotheses and dependencies. The threshold is existential and contrast
dependent. The chain consists of a
[local viscosity Pucci bridge](local_kinetic_viscosity_pucci_bridge_20261026b.md),
using the cited primary diffusion hitting estimates, and a
[weighted nonlocal blowup](near_local_weighted_holder_blowup_20261026b.md).
The [full-chain review](near_local_chain_independent_audit_20261026b.md)
checks one-sided time geometry, essential representatives, far tails and
the original-domain normalization. This does not cover every s in(0,1).

The [original classical interface](steering_classical_interface_20261026.md)
retains exact ellipticity, essential source bounds and actual exit values.
[Stopped harmonic replacement](stopped_solution_harmonic_replacement_20261026b.md)
uses actual terminal/exit values to give a source-free predictor.
Its [full-exit energy](harmonic_replacement_full_exit_energy_20261026b.md)
includes every outgoing jump. The [moment bound](posterior_energy_moments_and_control_rate_20261026b.md)
pays growing original-dominated reset rates. Actual same-time killed
spatial overlap still lacks a lower bound; its
[upper bound](killed_spatial_overlap_no_exit_floor_20261026b.md) is paid by
the near-extremal deficit. The earlier posterior formulation requires the
[transport-sign correction](stopped_posterior_transport_sign_addendum_20261026b.md).

## A major strategy obstruction

For every fixed sigma=2s, sufficiently unequal scalar constant stable
marginals admit no globally proper nonnegative sub-sigma-growth cost with
nonpositive optimized coupling generator. The
[proper-cost proof](qualitative_signed_truncation_proper_cost_20261026b.md)
allows every joint Levy coupling, including noncentral plans, and uses a
[corrected singular barrier](all_joint_high_contrast_axis_perturbation_20261026b.md)
with its [finite-cutoff interface](stable_corrected_barrier_finite_cutoff_interface_20261026b.md).
The [bounded-separation extension](bounded_separation_cost_obstruction_20261027.md)
also excludes costs comparable to min(rho^beta,1).
These are method obstructions; they construct no irregular PDE solution.
They rule out the proposed universal global coupling-cost route at high
contrast. Local, time-dependent or augmented-state constructions remain distinct.

The [signed transport controls](signed_whole_remainder_transport_20261026b.md),
[conditional-bin quantiles](conditional_bin_quantile_transport_20261026b.md),
and [direct conditional Holder bridge](doubled_contact_global_cost_holder_bridge_20261026b.md)
remain valid auxiliary results. The
[computational ledger](rank_coupling_computational_ledger_20261026b.md)
records rejected candidates and numerical limitations. Positive
constant-pair diagnostics fail expanded-adversary checks; no global
finite or continuum certificate is present.

## Current bottleneck and next action

Prove the estimate at fixed orders outside the near-local band. A concrete
analytic step is a uniform original-process critical-density hitting
estimate for nonlocal Pucci supersolutions. The
[one-sided Jensen residual lemma](nonlocal_jensen_uniform_residual_20261026b.md)
and the new two-sided construction supply the approximation interface.
The [fixed-order continuation reduction](fixed_order_viscosity_liouville_openness_20261027.md)
now gives genuine openness; lower-endpoint control of exponents/constants
or an endpoint viscosity Liouville theorem remains unproved. The
[positive-diffusion crossover estimate](all_order_positive_diffusion_crossover_20261027a.md)
quantifies a nonuniform regularization by epsilon A:D_v^2 and does not
remove that obligation. The alternative probability route still needs
same-time spatial overlap or payment of the full solution-dependent passive
current. Generic endpoint concentration and several frozen-prior shortcuts
are refuted; scoped code-family tests do not settle general hidden memory.

Supporting proofs, computational results and reviews are retained.
Separate LLM reviews are scrutiny, not formal verification.
