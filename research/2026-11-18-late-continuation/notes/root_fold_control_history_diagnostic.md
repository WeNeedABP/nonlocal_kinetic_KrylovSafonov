# Controlled history diagnostic and its resolution limits

Date: 2026-11-18 UTC. Author: /root.
Identifier: FHC31, version 1.
Status: completed finite-grid experiment. **No continuum theorem or
counterexample is inferred.** The focused mathematical audit is
`../audits/native_audit_fold_control_history_diagnostic.md`,
blob `14da2d64f20a16b33b11edb00f4b8b21d98f4ef2`.

## 1. Question and exact finite experiment

The question was whether a sender-dependent outward control could
retain large oscillation through a full finite history, rather than
only make a frozen entropy current negative. This experiment is a
diagnostic of that question and is not the original CPB law.

The code is `../computations/fold_control_history_probe.py`,
blob `89cbf6c8c79a713f7ab193fcb017160ce687cb4a`.
It evolves a finite periodic x/v grid, with periods 2 and 8 respectively,
from W(0,x,v)=1/2+0.49 sin(4 pi x). It uses positive linear interpolation
for W_tau-v W_x and a positive explicit paired collision update.
For each positive mark the coefficient is the lower rate if its paired
increment points toward the middle of [0,1], and the upper rate otherwise.
The upper rate is one. The final diagnostic time is two.

The full positive velocity-mark ray is folded over ALL periodic aliases
using the exact Hurwitz-zeta difference (digamma at sigma=1).
The unresolved central cell is a nearest-neighbor Hessian proxy.
The maximum collision CFL is at most 0.6, or 0.3 in the time-refinement
run. Both substeps are convex combinations, so the checked [0.01,0.99]
range preservation is an algebraic property of the actual scheme.

The velocity periodicity, the corresponding sawtooth transport
coefficient, the central-cell proxy, and the hard branch selection are
all artificial features requiring separate control before any PDE
interpretation. No convergence theorem or residual certificate was
proved. The coefficient is increment-even at each finite sender.

## 2. Material outputs

The following are final discrete oscillations on the velocity rows
|v|<=1. They are recorded observations, not continuum norms.

| sigma | lower rate | 128 x 64 | 256 x 128 | 512 x 256 |
|---|---:|---:|---:|---:|
| 1 | 1 | 5.85e-10 | 5.70e-10 | not run |
| 1 | 0.1 | 0.005863 | 0.002539 | not run |
| 1 | 0.01 | 0.605936 | 0.418381 | 0.422856 |
| 1 | 0.001 | 0.934309 | 0.899107 | 0.899887 |
| 0.5 | 0.01 | 0.695017 | 0.692242 | not run |
| 0.5 | 0.001 | 0.946951 | 0.946580 | not run |
| 1.5 | 0.01 | 0.162787 | 0.106840 | not run |
| 1.5 | 0.001 | 0.821308 | 0.784262 | not run |

Three targeted refinement checks addressed concrete remaining risks in
the initial output. At sigma=1, lower=0.01:

| Grid / maximum CFL | Final oscillation | Final RMS about 1/2 | Advection-only RMS |
|---|---:|---:|---:|
| 256 x 128 / 0.6 | 0.418381 | 0.123714 | 0.279372 |
| 512 x 128 / 0.6 | 0.415926 | 0.141118 | 0.327767 |
| 512 x 256 / 0.6 | 0.422856 | 0.137851 | 0.310858 |
| 256 x 128 / 0.3 | 0.419128 | 0.106006 | 0.235275 |

The smaller time step also changes the cumulative interpolation
diffusion. Near agreement of the extrema does not amount to convergence
of the profile: the RMS and the advection-only control both change.
No further broad numerical sweep was justified by these records.

## 3. What the audit changed

The dimensional velocity scale at the LOWER rate is

    ell_v=(lower/(pi mode))^(1/(1+sigma)).

Thus the relevant ratio is dv/ell_v, not the unit-rate ratio recorded
under `velocity_resolution_in_kinetic_units` in the original code.
For sigma=1, lower=0.01 the ratio is 4.431, 2.216, 1.108 on the three
jointly refined grids. For lower=0.001 it is 14.012, 7.006, 3.503.
Even the finest completed run does not resolve that layer at high
contrast. This is a scale warning, not a proved description of the
nonlinear solution's layer. Retention at the v=0 row is compatible
with grid locking.

The hard selector also has a genuine midpoint problem. At W=1/2
both complementary values use the same one-sided tie rule; if the
paired curvature is nonzero, their coefficients need not agree.
Small roundoff perturbations near that discontinuity can therefore
cause finite selector changes. The half-wave complement error is
REPORTED, not asserted small by the program. It reached 0.1654 in
one sigma=0.5 initial run. In the finest sigma=1 runs it was about
0.00029, while the 256 x 128, lower=0.01 run reached 0.01019.
These values prevent claiming a symmetry-preserving continuum test.

The grid mean is a recorded statistic, not a conservation check:
a sender-dependent nondivergence row need not conserve the uniform
grid measure. The range assertion is the check that actually passed.

## 4. Exact output provenance and reproducibility

All output files are in `../computations/`:

| File | Git blob |
|---|---|
| fold_control_sigma1_history.json | d8b2e0275488d60a0e81c38b94c80fe0da724c2a |
| fold_control_other_orders.json | 189c2654e8427ca96286d7317ef318aa36b564fd |
| fold_control_finer_velocity.json | b118f0b893da62e041057634e9a3e151c5b3761a |
| fold_control_finer_spatial.json | 0dabe4a7287ab655ca1f5351d3b8eba9581ca331 |
| fold_control_finer_time.json | 79e65bb0cd043f78c2a30c01fa0b7ae001c1bd70 |

Each JSON contains the full scheme scope, grid/parameter values,
time-step/CFL data, nine recorded times including both endpoints,
range and complement diagnostics, and measured compute duration.
The preserved code was not silently modified after producing them.
The completed commands, from the repository root, were:

    python research/2026-11-18-late-continuation/computations/fold_control_history_probe.py --grids 128x64 256x128 --sigmas 1 --lowers 1 .1 .01 .001 --horizon 2 --out research/2026-11-18-late-continuation/computations/fold_control_sigma1_history.json
    python research/2026-11-18-late-continuation/computations/fold_control_history_probe.py --grids 128x64 256x128 --sigmas .5 1.5 --lowers .01 .001 --horizon 2 --out research/2026-11-18-late-continuation/computations/fold_control_other_orders.json
    python research/2026-11-18-late-continuation/computations/fold_control_history_probe.py --grids 512x256 --sigmas 1 --lowers .01 .001 --horizon 2 --out research/2026-11-18-late-continuation/computations/fold_control_finer_velocity.json
    python research/2026-11-18-late-continuation/computations/fold_control_history_probe.py --grids 512x128 --sigmas 1 --lowers .01 --horizon 2 --out research/2026-11-18-late-continuation/computations/fold_control_finer_spatial.json
    python research/2026-11-18-late-continuation/computations/fold_control_history_probe.py --grids 256x128 --sigmas 1 --lowers .01 --horizon 2 --cfl .3 --out research/2026-11-18-late-continuation/computations/fold_control_finer_time.json

The first audit reconstructs the weight, core, transport, and CFL
formulas. Its narrower initial-output scope is explicit; this note
adds the already completed refinement records without promoting
their convergence status.

## 5. Research consequence

The finite scheme demonstrates delayed loss of oscillation when the
contrast increases, but exposes unresolved low-rate velocity scales
and hard-switch sensitivity. It provides no fixed-tuple classical
family defeating all positive Holder exponents. Any renewed numerical
counterexample search must first resolve the lower-rate kinetic layer,
regularize the midpoint selector with a controlled limit, control
the artificial velocity boundary, and certify the full original PDE
residual. These are concrete missing obligations, not inferred results.

