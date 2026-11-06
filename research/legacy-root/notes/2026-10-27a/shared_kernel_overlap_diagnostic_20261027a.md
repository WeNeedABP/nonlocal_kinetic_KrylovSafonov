# Shared-kernel projected occupation: finite-chain diagnostic

Date: 2026-10-27. Author: `/root`.
Status: computational diagnostic with an independently reconstructed finite
Markov-chain algorithm. No continuum theorem or counterexample is claimed.

## Question and exact scope

The canonical same-clock reduction asks whether two actual kinetic laws,
under ONE state-dependent increment-even kernel and one common initial
velocity density, have a uniformly positive common projected occupation
measure. This experiment models that shared-kernel constraint explicitly.
The policy is indexed by time, position, velocity, and absolute jump bin;
it cannot read the hidden initial-population label. The two starts are
at positions -D/2 and D/2, with common uniform velocity mass on
[-2,-1] union [1,2]. Unless specified, D=0.5 and the time horizon is one.

The model has atomic velocity states, paired positive/negative jumps,
exact lattice transport after collision, killing at a finite velocity
boundary, and one common cemetery state. Its transport sign is equivalent
to the backward convention by spatial reflection. The smallest jumps
are omitted, except in the explicitly identified second-moment closure
run. This is not a discretization with a proved uniform error bound for
arbitrary rough kernels.

The optimized objective is the L1 contrast of the two projected
occupation measures, including cemetery, PLUS twice the total physical
occupation mass. The survival bonus discourages producing contrast by
simply killing one population. It is not the same as directly minimizing
the physical common mass or its normalized fraction. The early smoke
run used bonus zero and its saved metadata explicitly records that fact.

## Algorithm and verification

`shared_kernel_overlap_probe_20261027a.py` imports the finite-chain
machinery in `fibre_occupation_bellman_probe_20261027a.py`. Given an old
forward law, a reverse time-slice sweep optimizes each shared policy bit
against the updated future adjoint. The output decoder is then updated.
This is exact coordinate ascent for the finite objective. It is not a
global optimization certificate. The shared policy remains the same for
both populations throughout.

The separate dense-matrix reconstruction in
`shared_kernel_overlap_direct_audit_20261027a.py`, including cemetery,
agrees with the production calculation to 2.22e-16 on its audit case.
The report is `shared_kernel_overlap_algorithm_audit_20261027a.md` and
the numerical audit output is the corresponding JSON. Across all twelve
production records the largest forward/backward objective discrepancy
is 6.22e-15. Small floating-point negative decoder gains are at rounding
scale; no material coordinate-ascent failure occurred.

## Results

The overlap fraction is twice the physical common mass divided by the
sum of the two physical occupation masses. Except for the last row,
lambda=0.25 and Lambda=2, so the contrast is eight. The table reports
the final iterate, not the best possible policy in the model.

| sigma | velocity step | velocity bound | variation | overlap fraction |
|---|---:|---:|---|---:|
| 1 | 0.5 | 6 | standard | 0.323824 |
| 1 | 0.25 | 6 | standard | 0.318741 |
| 0.5 | 0.25 | 6 | standard | 0.341422 |
| 1.5 | 0.25 | 6 | standard | 0.302279 |
| 1 | 0.25 | 6 | random initial policy | 0.318802 |
| 1 | 0.25 | 6 | second-moment small-jump closure | 0.325724 |
| 1 | 0.25 | 4 | standard | 0.295153 |
| 1 | 0.125 | 4 | standard | 0.294245 |
| 1 | 0.25 | 4 | CFL 0.5 | 0.297844 |
| 1 | 0.5 | 6 | Lambda=8, contrast 32 | 0.150597 |

For the finer velocity-bound-four run, the two physical masses are
0.439508 and 0.433225, and the common mass is 0.128399. The coarser run
at the same velocity bound has common mass 0.129485. This mesh comparison
does not show collapsing overlap at contrast eight, but it cannot prove
a positive continuum lower bound. The contrast-32 experiment also has
positive overlap and does not test failure at a single fixed tuple for
every exponent. The identical-start sanity case has overlap exactly one.
The bonus-zero smoke test is excluded from the main comparison table.

The coarse time grid observes a window of length 0.470588 in some runs,
where finer grids observe length 0.5. The complete JSON records retain
the actual observation lengths, time steps, velocity grids, source
parameters, iteration counts, mass checks, and objective histories.
No timing from an individual computation is a measurement of the whole
research window.

## Reproduction and retained material

For example, from the repository directory:

```bash
python shared_kernel_overlap_probe_20261027a.py --output shared_overlap_sigma1_dv025_v4_survival_20261027a.json --sigma 1 --dv 0.25 --vmax 4 --iterations 15
python shared_kernel_overlap_direct_audit_20261027a.py
python shared_kernel_overlap_plot_20261027a.py
```

Each saved run's `config` gives its precise options; use those options
to reproduce a particular result. The twelve matching JSON/NPZ pairs
retain scalar histories and full projected arrays; selected runs also
retain packed policies. `shared_kernel_overlap_summary_20261027a.json`
collects the comparisons. `shared_kernel_overlap_diagnostic_20261027a.png`
shows the baseline and optimized projected label fields, the overlap
through time, and final spatial profiles. Lattice stripes visible in
the image are a reason to retain the atomic-model qualification.

The useful conclusion is methodological: the shared-kernel constraint
is implemented and checked, and these searches did not produce evidence
of overlap collapse under the tested refinements. Blind additional mesh
refinement is parked while the analytic actual-evolution criterion is
investigated.
