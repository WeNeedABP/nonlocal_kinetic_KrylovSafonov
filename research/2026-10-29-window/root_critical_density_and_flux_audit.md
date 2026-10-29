# Root reconstruction of the critical-pressure density bridge and flux diagnostic

Date: 2026-10-29. Reviewer: /root, distinct from /root/receiver_trace.
Review mode: written mathematical reconstruction, not formal verification.

CANDIDATE_VERSION: trace_critical_pressure_l2_label_exclusion.md, a4c810e084121bc9677b2090b217d15a1cdb2232; trace_pressure_flux_sign_obstruction.md, bd0902711a535feb4479ee14309272f6be00712c.
SCOPE_CHECKED_AND_NOT_CHECKED: all new interpolation, smoothing/limit, critical entropy identities, and explicit flux construction; the complete saved RLD proof was read and its bounded-jump use reconstructed. The original target-to-LSP/support and pair-curvature constructions remain explicitly inherited premises, not a fresh full audit of the original research reduction.
VERDICT: NO_GAP_FOUND within this scope.

## Critical density route

The interpolation p²=(p²theta)^(3/5)(p²theta^(-3/2))^(2/5) is exact. On p²/theta<2, p²<=p+2p²theta. Thus a uniform high-r negative-pressure budget on every smaller rectangle, together with the established pair-curvature budget, gives a local L² bound for the spatial Gaussian convolutions. Their distributional limit is the original time-retaining occupation, so reflexive weak compactness supplies a local L² density. Both tagged masses are dominated by that total density and belong to the dual pair L²,L².

I read rank_local_density_exclusion.md (b73a9df44e28a7ab6fe24439c0e070482d0aeb7b). Its CDF reconstruction gives a past-measurable cadlag velocity reference on a hypothetical staying event. The proof that an actual velocity cannot coincide with that reference uses only dt-diffuse annular compensators and the divergent rate in epsilon<|w|<R for a fixed retained R. Removing larger jumps leaves this contradiction intact. Full tagged spatial support is separately required, exactly as TCL states. No Markov property, full phase density, or unproved crossing-time absolute continuity was inserted.

The cutoff entropy has b_c=chi_*(r)p theta^(-3/2). The local balance
partial_t H_c+partial_x(uH_c-b_c C3)=-(b_c)_x C3-b_c a_source
has the correct signs. Integrating against eta gives TCL4.3 with eta_x(uH_c-b_cC3). Initial entropy, flux and boundary passages remain unresolved premises.

MOST_FRAGILE_STEP_RECONSTRUCTED: L² is needed only on one open patch, because RLD reconstructs a path on a positive-probability staying event without conditioning the actual dynamics on that future event. The removal of large jumps does not affect its infinite small-jump contradiction.

The previous statement that critical pressure only yields an L¹ rank derivative remains mathematically true. It does not prevent this different L² mass-density route. This is a valid reconciliation of the two saved research histories.

## Actual flux diagnostic

The five smooth velocity components have positive weights throughout the stated ranges. Directly summing their moments gives zero mean, variance theta and third moment kappa_3; the common even component variance contributes 3 kappa_2 times the zero mean and hence does not alter the third moment.

On the p=1 plateau, b(theta)=theta^(-3/2)log(e+1/theta), with
b'(theta)=-(3/2)theta^(-5/2)log(e+1/theta)-theta^(-5/2)/(e theta+1)<0.
The chosen variance oscillation and skewness therefore give a leading positive term of size n times integral a²cos²(nx), while the cutoff derivative term is bounded. Reversing the skewness reverses the sign. The initial entropy, moments, and source remain uniformly bounded because theta stays in a fixed positive compact interval and p is fixed.

The additive truncated stable process is an actual admissible bounded-jump martingale model, with fixed nonzero quadratic production. For each fixed n the smooth initial state justifies the instantaneous identity. Gaussian mixing preserves the zero mean and the variance bounds. Its entropy-active region is uniformly compact for small smoothing, so the stated small-smoothing limit is legitimate.

SCOPE LIMIT: this disproves only a favorable sign or universal instantaneous absorption of the cubic flux for all smooth actual states. It does not establish long-time flux growth, an immutable label, a target counterexample, or failure of the critical pressure budget.

