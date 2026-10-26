# Reconstruction of the stationary separator source cost

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Frozen source: `stationary_receiver_separator_source_cost_20261026b.md`,
blob `d9bd7b839ae2caf20185cc1148102b5dafc53ca7`.
Outcome: NO_GAP_FOUND in SSC1--3 as scoped.

This is a coauthor-aware reconstruction, not an independent audit:
the reviewer proposed the mixing-time/Dynkin mechanism and corrected
the final scope wording. The written proof was prepared by
`/root/entropy_flux/tube_adjoint`.

SSC1 uses the two finite smooth circle measures H and mu_N. Smooth
approximation of the small-set indicator in their sum measure yields
g_N with mean at least 7/8 under H and at most 1/8 under mu_N. For each
fixed N, microscopic averaging of the fixed smooth real initial density
H0 gives initial mean at least 3/4 once epsilon_N is decreased. This
does not assert derivative bounds uniform in N and is consistent with
the previous ASB small-period choices.

The reset coupling gives total variation at most 2 exp(-gamma t)
in the unscaled circle clock. At t_N=(log16/gamma) epsilon_N^sigma,
the discrepancy is at most 1/8, so the terminal g_N mean is at most
1/4. Dynkin for the individual smooth periodic function G_N therefore
forces ||L_base G_N||infinity >=1/(2t_N). The process is the explicit
finite-shell base process; all its generator integrals for this fixed
smooth function are finite.

Finally h_N=-a(v)L_base G_N for the stationary kinetic field G_N.
The base generator is 2pi epsilon_N-periodic, every phase occurs inside
|v|<1 for the prescribed epsilon_N, and a>=1/8. Hence
||h_N||_(L-infinity(Q)) >=(16 C_mix)^(-1) epsilon_N^(-sigma).
Continuity of the generator makes the supremum/essential-supremum issue
harmless; no favorable measure-zero phase is being used.

The conclusion concerns the source cost of these unit-amplitude
stationary phase separators. It blocks their direct use as the
small-source low/high colors in ASB. It does not compare their normalized
Holder seminorm to the target right-hand side, and does not rule out
other nonstationary solution-specific constructions.
