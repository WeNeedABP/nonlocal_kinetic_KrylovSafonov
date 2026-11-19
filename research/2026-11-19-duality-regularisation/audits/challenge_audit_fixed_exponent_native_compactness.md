# Independent audit: fixed-exponent native contact compactness

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Candidate: `notes/mollification_fixed_exponent_native_contact_compactness.md`,
Git blob `a7891e9874695bb812581a646451052eaea9d408`.

Outcome: **NO_GAP_FOUND in the fixed sufficiently small exponent scope.**
The conclusion does not provide a radius uniform as `alpha` tends
to zero. That restriction is essential, not a cosmetic qualification.

## Complete inherited statements checked

The complete candidate and the following complete pinned sources
were read; the latter were retrieved directly at the pinned main
commit when not locally materialized:

- STF, `same_time_sharp_failure_profiles_20261027a.md`, blob
  `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`;
- NCI, `root_native_classical_failure_interface.md`, blob
  `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8`;
- ZBU32, `native_zero_birth_union_source_budget.md`, blob
  `13364903477669cc33c67f721b252a011b191c57`;
- VSG32, `native_velocity_only_synchronous_small_gap_gate.md`, blob
  `d886512797f8cd866949ad27751d2138b5a099c5`.

The audit uses these established inputs with their original scopes;
it is not an independent reproof of VSG's coupled-law construction.

## Time domain and rescaling

STF constructs the sharp profile on the entire ancient strip, with
continuous trace at zero. The common reflection in NCI therefore
gives the entire future strip, not merely a fixed short interval.
For each fixed dilation `r_n`, the interval
`[0,T0+r_n^sigma n]` is a finite original compact and is eventually
available in the original classical sequence. Thus the future
rescaling in (C7) is admissible. There is no need to extend the
equation past an unavailable finite future cap.

Bounded `a_n,c_n` and diverging `|v_n|` imply `|x_n|=O(|v_n|)`.
The spatial contribution to the eighth-power gauge is lower order,
so `r_n/|v_n|->1` and the rescaled position tends to zero.
Ballistic anchors remain in a fixed compact over `[0,T0]`; their
barriers consequently have ratio `B_j(t_n,z_n)/r_n^alpha->1`.
The low-field inequality gives the lower bound tending to one
in (C6), while the exact unit modulus gives its upper bound one.
The bounded reference value and the finite height disappear only
because `alpha` is fixed and `r_n^alpha` tends to infinity.

The vertical subtraction in (C7) is a constant for each rescaled
field. The kinetic dilation and time translation preserve the
reflected sandwich. Changing the sign exchanges its two inequalities
and is permissible. The global growth estimate, divided by
`r_n^alpha`, yields (C8) uniformly in `n`; the bounded original
times contribute only a bounded term divided by that factor.
STF's phase-envelope temporal argument applies to this uniformly
controlled family. Since `alpha<sigma`, the polynomial receiving
tails are uniformly integrable for patched-test stability. Local
uniform compactness therefore produces exactly (C9).

## Classical provenance and tails

NCI retains more than viscosity convergence: on every fixed
normalized compact the original classical same-time seminorm is
at most `1+o(1)`, and the original residual and far-receiver charge
tend to zero. For each already chosen `r_n`, one can therefore
choose a later original index meeting all finitely many enlarged
compact and error requirements in Section 4.

Under the second dilation the residual and far-tail charges gain
the same factor `r_n^(sigma-alpha)`. This factor is fixed before
the original index is selected. NCI's vanishing far-tail charge
can consequently be made smaller than `1/n` after that factor.
The original source and receiving boxes can simultaneously be
chosen with growing margins. Local approximation at the rescaled
reference controls its additive value uniformly on each new
compact time interval. The original expanding-box same-time
estimate then controls intermediate receiver velocities; the
remaining exterior is exactly the paid NCI tail. No global
original sup norm is incorrectly replaced by a bound at the
smaller dilation scale.

Subtracting the classical field's own reference value changes no
row or residual. Its local error differs from the corresponding
limit rescaling by at most twice the chosen approximation error.
The resulting classical diagonal has the required unit-sharp
limit and original-tail provenance. Thus applying MAP/ZBU/VSG
to the new limit does not assume an unproved post-limit smooth
realization or create a circular source construction.

## Use of VSG and transfer back to low contacts

VSG Section 7 first fixes a structural working time and then
excludes the stated exact native gate for every sufficiently
small fixed `alpha`. Its constants do not depend on the
particular native profile. The new pair has zero spatial gap
and unit velocity separation, with the exact sharp modulus and
the classical provenance just retained. It therefore meets that
excluded gate. This establishes the fixed-alpha compactness
conclusion.

For the corrected ZBU classical fields, inside the approximation
box their low values imply a low value of the limiting native
field up to the declared error. Outside the full `2R_j` box,
the correction is at least `2M_j`, the raw field is bounded by
`M_j`, and the opposite barrier diverges at fixed alpha. Thus
no low contacts can hide in the exterior as `j` tends to
infinity. The resulting common compact lies eventually inside
the original source box. The quadratic forecast penalty bounds
`a`, so it supplies attainment and local envelope continuity
once the proved velocity compactness is used.

A nondecreasing concave bounded cap that agrees with the field
below a larger level preserves these low contacts and the usual
upper source inequality. It must keep its actual capped receiving
values; the candidate does not replace them by a killed or
prejump value. Accordingly the zero-velocity-penalty construction
is justified on its guarded low strips in the stated order.

## Essential remaining limitation

The argument does not apply uniformly to `alpha_n->0` with
`r_n->infinity`: `r_n^alpha_n` may remain bounded, so the
finite-height error in (C6) need not disappear. No structural
receiving radius or lower receiving mass uniform in alpha
follows from this compactness theorem. The candidate correctly
leaves that comparison open.
