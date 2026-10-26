# Independent audit of the checkpointed global finite search

Date: 2026-10-26. Reviewer: `/root/clock_variance`.

**NO_GAP_FOUND in the inspected driver, bound signs, and frozen witness.**
The solver was still running during this audit. No final global optimum
or rigorous arithmetic certificate is asserted.

Complete source inspected: `kinetic_global_milp_20261026.py`, SHA1
`7b7c0b0761a39d4680c3f61432c9b84b013fea65`. It imports the previously
audited model at `6addbaaf5a844b4d2b5e635627fcdf59df250ecd`.
The fixed run2 witness checked is
`kinetic_global_fixed_m2_c16_run2_20261026_incumbent_0001.npz`, SHA1
`8c035f2cdc72d8031b8cfb964c33d282700092f3`.
Its JSON, the run2 checkpoint, and the written solver options were read.

## Reconstruction is a feasible-witness operation

At each raw candidate, the direct validator reconstructs coefficients
in [lambda,Lambda] using the scalar interval of attainable collision
values. If a raw transport lies outside that interval by numerical
tolerance, the reconstruction clips it to an endpoint. The subsequent
fixed-policy solve is therefore essential: it solves the complete
linear finite system with those admissible coefficients and the
UNCHANGED prescribed controls. The M-matrix property from the base
audit supplies uniqueness and preserves the value bounds for zero
forcing. The result is a new finite witness to floating-point accuracy;
the driver correctly records its objective change from the raw candidate.
It need not retain an inaccurate raw objective as a feasible lower bound.

The selected kernel saved in the witness is the raw candidate's realizing
kernel used in this solve. The additional canonical kernel is reconstructed
from the repaired values. Their separate meanings are consistent. Only
an improvement of the repaired objective creates a new saved witness.

All initial, spatial boundary, velocity-exterior and far values are
fixed to the same profile (1+tanh(4x))/2 in the checked run. The override
uses the correct spatial index for both ordinary and far variables.
The repair does not optimize or alter any such fixed data.

An independent raw-array calculation, without importing the optimization
model, found:

- repaired objective .4990527613130838;
- exact agreement of all fixed controls with the prescribed profile;
- selected-kernel residual 1.843e-14;
- reconstructed raw kernel agreement to 1.34e-15;
- maximum solution change during repair 5.56e-16;
- selected coefficients in [.25,4], and values between
  .000335350130466483 and .9996646498695335.

The numerical output is saved in `kinetic_global_witness_audit_20261026.json`.
This particular incumbent is the warm start, not a new MILP improvement.
The driver checks subsequent candidates by the same route, but later
files are outside this frozen-array audit. Unlike the earlier temporal
driver, the global witness file itself stops at .75 and contains no
saved continuation; no explicit continuation is certified here.

## Solver options and objective bounds

The written options confirm threads=1, parallel=off, random_seed=0,
time_limit=7200, relative gap=.01 and primal/MIP feasibility tolerances
1e-8. All explicit option assignments check for successful acceptance.
These are fixed single-thread settings, not a promise that different
hardware or wall-clock-limited executions produce identical histories.

The MILP minimizes c=-J, where J is the desired adjacent increment.
Consequently a primal feasible cost gives the LOWER bound -c on max J,
whereas a dual lower bound d on min c gives the UPPER bound -d on max J.
Both callback and final report use these signs correctly. Raw solver
primal bounds and repaired-witness values are recorded separately.
The solver relative gap is its own reported gap; it is not silently
recomputed using the repaired objective.

For the checkpoint observed at 2026-10-26T12:02:07.153225Z, the solver
had run 207.122686 seconds, reported 3123 nodes, a primal lower bound
.49905276131308385 and dual upper bound .9562424657429449, with relative
gap .9161149679383104. Status was running. These numbers do not certify
global optimality, and the checkpoint may subsequently improve.

Atomic JSON replacement makes the checkpoint a complete snapshot. The
append-only progress file and separately numbered witnesses preserve
earlier records. A stop file is checked by the solver interrupt callback;
this audit did not interrupt, restart, or change the running solver.

## Optional radius-independent restriction

Also inspected in full: `kinetic_radial_independent_probe_20261026.py`,
SHA1 `6c4b1d0448da2ca89b640a106e314b998c6eb53f`.
Summing the per-radius adjoint derivatives is the correct derivative
for one common coefficient at a base point. The update broadcasts this
coefficient over every radius, including the tail. Summing again over
time gives the stated time-independent subclass. Initialization and
convex line-search updates preserve these equalities.

The m6 contrast16 dynamic file, SHA1
`8aca5079ed54a741637a55b75d682ca48663bef0`, has exactly zero coefficient
spread across radii. Independent array checks give objective
.2250190129287845, residual below 2.89e-13, exact prescribed controls,
and valid saved continuation to1 with residual below 5.21e-14.
Outputs are in `kinetic_radial_witness_audit_20261026.json`.
The smaller value than the full-radius local candidate .2573687595255843
is a comparison between these computed candidates, not a certified gap
between globally optimized subclasses.

All conclusions remain finite-grid and floating-point. No continuum
consistency, classical-solution realization, or Holder counterexample
is supplied by this audit.
