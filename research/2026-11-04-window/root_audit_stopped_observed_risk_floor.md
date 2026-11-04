# Review of the selected-time observed-risk consequence

Date: 2026-11-04. Reviewer: `/root`.
Candidate: `regularization_stopped_observed_risk_floor.md`, Git blob
`b5869d8e77a80ca6850a8013c5c7abd7a9d468c6`.
Frozen input RSP: `1be435e9c74916b3378e985133aae4434c2d5835`, independently
reconstructed in `core_audit_repeated_stopped_prefix.md`.
Verdict: NO GAP FOUND in this consequence of the stated RSP theorem.

The final time is common on success because the coupled outcome includes
time, and on failure because both branches use the same last grid. The
completed observed laws therefore have overlap at least one half while
retaining the exact time coordinate. This is not merely an overlap of
time-forgotten phase laws.

For equal isotropic Gaussian covariances, integrating the derivative along
the displacement proves a total-variation bound C|h|/a. One may take a
dimension-free C by using the one-dimensional directional Gaussian
derivative. Conditioning on each same-time original/completed path pair
then gives the indicated TV bound by the expected completion error.
The continuous-time maximum in RSP pays optional selection of that error.
No stopped centering is required.

The triangle inequality gives TV at most 1/2+2Ce_r(N)/a. The balanced
binary testing identity gives classification risk at least
1/4-Ce_r(N)/a, hence the stated fixed positive floor. The posterior
variance and absolute-posterior-loss comparisons have the correct factors.
The algebra solving r^kappa sqrt(log(e/r))<=ca gives the displayed
polynomial log-time horizon and its logarithmic correction.

The consequence preserves the distinction between a bounded stopping
index in the constructed stage filtration and a stopping time in an
unenlarged marginal filtration. It supplies neither a faithful original
profile decoder at that observation nor a replacement for a preselected
fixed-terminal posterior. The exponential physical horizon and large
successful velocities remain material restrictions on any application.
