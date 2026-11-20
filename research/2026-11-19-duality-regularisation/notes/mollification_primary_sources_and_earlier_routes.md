# Kinetic regularisation: source checks and existing route boundaries

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: primary-source applicability check and targeted repository recovery.
No new nonlocal Aleksandrov theorem is asserted.

## Primary source checks

1. Loher--Mooney--Mouhot--Niebel--Silvestre--Zhu,
   *An Aleksandrov estimate for kinetic equations with rough coefficients*,
   arXiv:2610.13921v1 (9 October 2026),
   <https://arxiv.org/html/2610.13921v1>.
   Inspected Theorem 1.1, Sections 3--4, and Sections 7--8, particularly
   equations (31)--(45). The operator is local and second order in v.
   Its flowed coefficient is the finite-matrix quotient
   `(A rho)_h/rho_h`. The auxiliary Gaussian covariance creates a
   favorable physical diffusion matrix; a two-solution entropy pays
   derivatives of that quotient. This does not directly bound an
   arbitrary continuum of same-physical-mark coefficients of the target.
   Section 8 supplies a small-power alternative to logarithmic entropy
   within the same local setting.

2. Lukas Niebel, *A new proof of the transfer of regularity for kinetic
   equations*, arXiv:2605.13582v1,
   <https://arxiv.org/html/2605.13582v1>.
   Inspected the critical trajectories, kinetic mollification defect,
   Theorem 3.1 and Theorem 4.1. For a divergence source
   `Tf=div_v S0+S1`, the estimates require `grad_v f,S0 in Lp` and
   the stated critical Lebesgue control on S1; they transfer that
   regularity to x. Neither a velocity gradient nor an appropriate
   divergence source norm follows from the target's nondivergence
   stable equation merely by renaming its operator. The accessible
   v1 HTML is the version checked. The v2 HTML/PDF requests failed;
   no v2 theorem has been imported from search metadata.

The first source was already checked in ASC28; the present inspection
confirms its exact finite-matrix interface. The second source supplies
the geometric defect representation but not the missing input norm.

## Prior nonlocal duality work recovered

- FRA, `../../legacy-root/notes/2026-10-27a/finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  blob `2f510031b18ab0f23d485fe1b806a6c45185c454`: actual-law occupation
  entropy under a uniformly bounded separated coefficient factorization.
  The full file was retrieved; Sections FRA1--FRA5 and source/law scope
  were read for this check. No assertion here re-audits the complete
  global entropy proof.
- HFA, `../../legacy-root/notes/2026-10-27a/hilbert_factorization_adjoint_entropy_20261027a.md`,
  blob `c925537ab77f4b2a0c4c42ca44f89dcf37324e93`: Hilbert-valued extension
  and a Walsh-matrix obstruction to a structural factorization norm.
  A bounded even multiplier does not imply the extra factor bound.
- TSA v2, `../../2026-11-09-signed-current/notes/two_slope_stable_auxiliary_flow_and_energy_interface.md`,
  blob `8fb435cafe4fab800edaa3892540d08d269b0fa7`: positive stable
  auxiliary commutator and Lévy-measure domination. A two-step
  directional comparison changes the density prior at the intermediate
  point; Fourier coercivity alone does not pay that change.
- TAF32, `../../2026-11-19-morning-continuation/notes/receiving_triangular_stable_auxiliary_flow.md`,
  blob `88b7ad126f2be716c60122ff614419979e816454`: the triangular observer
  has the exact extra own-amplitude dissipation `C_h-A_h=(m/h)M_h`.
  Its diagonal coefficient energy still uses the same physical mark w
  as the velocity jump. A fixed-feature potential does not identify
  this continuum of labels with one bounded potential.
- SCM32, `../../2026-11-19-morning-continuation/notes/alternative_semiconcave_uniform_mollification_source.md`,
  blob `b4c68977385d1d6a635f03053c869feba41cf9d7`, with its exact root
  audit: uniform all-order positive Jensen error for a nonnegative
  semiconcave compatible envelope. Its new-law source retains averaged
  original contacts; it is not the original unshifted hinge source.

These are genuinely prior attempts in the requested direction. The
current continuation should target their unpaid interfaces, not claim
the positive auxiliary-flow idea or the SCM source estimate as new.

## Why the unrestricted adjoint cannot be assumed phase absolutely continuous

The complete HPS and AVS notes were read:

- HPS, `../../2026-10-28-continuation/row_shell_resonance_pure_phase_singularity.md`,
  blob `8f244906d70a0c2a365decf155a6e44f2c2261c4`.
- AVS, `../../2026-10-28-continuation/row_autonomous_velocity_singularity_smooth_space.md`,
  blob `5f78f1e140f75db3cb166590e10f0c04935012a6`.
- Root scope audit,
  `../../2026-10-28-continuation/row_autonomous_phase_singularity_root_audit.md`,
  blob `7accef03725849c9c91f068a64f6c149249432ec`.

HPS's mechanism is explicit: a source-even coefficient correlates a
velocity Fourier mode with its own shrinking increment shell. For
`b_j=-n_j^(-sigma)L exp(i n_j v)`, one gets a fixed positive constant
plus a uniformly bounded high-frequency remainder. Testing the forward
equation and then the absolutely continuous part forces that part to
vanish. AVS adds an independent smooth spatial starting variable and
uses `X_t=X0+integral_0^t V_s ds`. This gives purely singular phase
occupation while the spatial marginal remains smooth.

The actual-law existence dependency of HPS/AVS remains their cited
interlacing/limit construction; it was not independently rebuilt here.
The oscillatory annihilation proof itself and the independent-X0 lift
were reconstructed. This is sufficient to keep an unproved generic
phase Lq premise out of the proposed continuation. It does not rule out
projected X-time regularity or solution-dependent dual estimates, and
it does not refute the classical Hölder target.

## Concrete new work in this continuation

See `mollification_source_scaling_and_forecast_fibers.md` for:

- explicit fixed-T and moving-T SCM error schedules;
- a forecast-only inf-envelope with full-tail source
  `C Lambda b^(sigma/2)`;
- its exact contact displacement and source/localization tradeoff;
- the remaining original-field and same-history obligations.
