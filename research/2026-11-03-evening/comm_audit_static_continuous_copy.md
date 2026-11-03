# Independent audit of the static continuous-row copy countertest

Date: 2026-11-03. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND** in the stated static scope.

Complete source inspected: `root_static_continuous_kernel_copy_obstruction.md`,
blob `c19c51e067f7838deebd7a47255e8ce00cc6f75e`.

For the two sources at the same X and velocities 0 and 3R, the smooth
profile is constant at its own label on each entire radius-R receiving
ball. Hence both source errors and both source jump energies are exactly
zero for the SAME continuous truncated stable row. No discrete/lattice
kernel is used.

For epsilon=C R^2 the Gaussian outgoing means differ by
`(3R epsilon,3R)`. Direct inversion of the integrated kinetic covariance
gives `d^T Sigma_epsilon^(-1) d=36/C`. With covariance `2a Sigma`,
the Gaussian relative entropy is `9/(a C)`, and Pinsker gives
`TV<=3/sqrt(2a C)`. Thus a fixed sufficiently large C makes TV at most
one half. For balanced labels, the Bayes Brier risk satisfies

    integral [p_0 p_1/(2(p_0+p_1))] >= (1-TV)/4 >= 1/8.

Discarding the velocity observation cannot lower that risk. This verifies
the spatial-marginal conclusion as well.

The source correctly limits the assertion to one time. It supplies no
positive-time actual-law evolution, small source along such an evolution,
or normalized opposite-anchor classical profile. It refutes a static
energy-to-coarse-Gaussian-purity inference, not the missing dynamical
trace or the unrestricted target.
