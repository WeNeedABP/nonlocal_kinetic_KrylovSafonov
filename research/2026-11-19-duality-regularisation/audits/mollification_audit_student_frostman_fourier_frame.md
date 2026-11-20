# Independent audit of every-output Frostman and Fourier estimates

Date: 19 November 2026 UTC. Auditor: `/root/kinetic_mollification`.

Candidate read in full:
`../notes/challenge_student_conditional_frostman_and_fourier_frame.md`,
blob `32e1a4957bc5cf07352ae829217f1745716d6db2`.
Complete inputs reopened and read:

- SM, `duality_student_observed_relative_cohort_moments.md`,
  `53de48491cca197fec21a7b1fc1d045650522173`;
- PTC, `research/2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`;
- NGB, `research/2026-10-30-window/scalar_noisy_position_arbitrary_hyperplane_bound.md`,
  `4c9f15064d9f5327c4c54b5ef6d42d48163d9508`;
- KCS26 v2, `research/2026-11-16-evening-continuation/notes/native_last_large_mark_conditional_velocity_spread.md`,
  `0122ccf44a308c0f833da3ceb8aa4bbbf0fd6cf9`.

Result: **NO_GAP_FOUND in F1--F7 and their declared original killed-cohort scope.**
The nonlinear moving-observation denominator and unsmoothing remain open.

## Actual cohort and every-output normalization

PTC supplies the scalar velocity slab estimate conditionally on the
actual birth history, uniformly in its initial value and in every
birth-measurable normal and center. At a fixed output y, the arbitrary
Borel fields eta(y),b(y) are simply deterministic parameters for that
conditional estimate. The age buffer `t-s>=eta_0 epsilon^sigma`
converts its scale to epsilon with only an eta_0-dependent constant.

The likelihood ratio in F2 is bounded by a polynomial of the SAME
small-mark maximal martingale, on the alive event. Its arbitrary
finite moments follow from SM, without conditioning the process on
future survival. Holder, conditional on the birth history, therefore
bounds the killed weighted slab numerator by the FULL original slab
probability to power 1-1/p times the killed likelihood p-moment.
This gives F4 with exponent theta(1-1/p).

F3 is a pointwise lower bound relative to the SAME Student/heat
birth density. Its proof intersects survival with a small-martingale
good event by a union bound; no independence is needed. Integrating
both numerator and denominator over the actual birth cohort preserves
this exact reference density. It cancels upon division, even at rare
outputs and for arbitrarily small cohort mass. Thus F5 has the stated
every-output scope. The additional heat convolution preserves the
Student translation comparison, uniformly in its age.

Integrating `P(|eta.V-b|<r)<=C(r/epsilon)^gamma` on r<epsilon and
using total mass one outside gives F6 for every zeta<gamma. No
conditional Lebesgue density follows or is used.

## Fourier norm and hidden labels

For a hidden-history label B, replace B by its conditional expectation
given V. This preserves the Fourier transform and decreases its
L2 norm. Gaussian inversion gives the symmetric positive kernel
`c K exp(-K^2 |eta.(V-V')|^2/4)` on L2(nu_y).
F5 with the center eta.V' bounds every row integral by
`C K min(1,(K epsilon)^(-gamma))`; the same bound holds for columns.
Schur's inequality yields exactly F7 with the actual squared L2 label
norm. Both the low-frequency factor K and the high-frequency gain
K^(-gamma) are retained. A mere bounded-label statement would indeed
be weaker than the claimed operator estimate.

The probability law nu_y and its denominator depend on the chosen
observation. Changing the forecast lag changes both. The candidate
does not reuse F7 with a frozen denominator for the nonlinear
posterior potential. Its natural Student blur, birth-age buffer and
literal killing source remain visible; no source-free concatenation
of fresh cohorts or original spatial density is inferred.
