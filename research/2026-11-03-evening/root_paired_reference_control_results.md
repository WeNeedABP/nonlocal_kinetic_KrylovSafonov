# Two-anchor finite-chain diagnostic for the paired signed defect

Date: 3 November 2026. Author: `/root`.
Status: reproducible numerical diagnostic with exact discrete identity checks; no continuum conclusion.

## Question and model

The causal paired-curvature reference PCR has a signed residual B-aA and a nonnegative upper bound based on the smaller curvature-sign mass. BCMO shows that the latter cannot be paid from small original bracket alone. Here a finite model tests both quantities for genuinely distinct deterministic anchors and a common optimized state-dependent row, keeping the terminal readout and backward profile exact for that chain.

The code is `root_paired_reference_control_probe.py`. It imports the existing `../2026-11-03-window/communication_same_field_control_probe.py`. The model has periodic position and velocity grids, positive upwind transport, dyadic bands of symmetric velocity jumps, and a positive explicit-Euler time step. One common coefficient in [1,16] is optimized at each state, time and velocity band to increase terminal total variation between the two incoming point laws. The payoff is the indicator of the positive part of the final signed law. Its exact chain-backward continuation is then used to select a deterministic common additive band coefficient causally from the sign of the paired curvature.

The coefficient is constant within each finite mark band; consequently the displayed Jordan-mass bound is formed after summing the curvature within that band. This is the exact analogue of PCR for this restricted control class, not a numerical evaluation of all individual continuum marks. The optimization is local and nonconvex.

## Reproducible runs

Both principal runs used sigma=1, contrast=16, horizon=1, anchor position separation 0.25, equal initial velocity zero, and 100 accepted optimization iterations. Their complete outputs, objective histories, elapsed runtime, code SHA256 receipts and algebra checks are in the two JSON files named below.

| Quantity | 32 x 33 grid | 64 x 65 grid |
|---|---:|---:|
| Additive baseline terminal total variation | 0.312551735 | 0.314907432 |
| Optimized same-row terminal total variation | 0.593881222 | 0.610690111 |
| Sum of two original terminal classification errors | 0.406118778 | 0.389309889 |
| Common reference terminal mass | 0.687448265 | 0.688600772 |
| Exact paired signed defect | 0.317836766 | 0.368862505 |
| Nonnegative paired cancellation bound | 0.371951056 | 0.562585662 |
| Absolute reference charge | 0.445585339 | 0.525425589 |
| Actual velocity jump charge | 0.242493373 | 0.264532028 |
| Artificial upwind streaming charge | 0.083593540 | 0.050453774 |
| Euler bracket correction | 0.002475914 | 0.001458539 |
| Exact chain martingale bracket | 0.323610999 | 0.313527263 |
| Measured runtime, seconds | 24.213 | 108.711 |

Files: `root_pcr_c16_n32_v33_sep025.json` and `root_pcr_c16_n64_v65_sep025.json`. A 16 x 17 contrast-four sanity run is retained as `root_pcr_probe_small.json`.

Representative invocation:

```sh
python research/2026-11-03-evening/root_paired_reference_control_probe.py --nx 64 --nv 65 --sigma 1 --contrast 16 --horizon 1 --separation 0.25 --iterations 100 --output research/2026-11-03-evening/root_pcr_c16_n64_v65_sep025.json
```

## What was verified and learned

The exact identity `actual gap - reference gap = paired signed defect` has absolute error below 7e-16 in both principal runs. The bracket equals the sum of the two Bernoulli endpoint conditional variances within 4e-16 after retaining the artificial streaming contribution and subtracting the Euler correction. All forward masses remain one, every probability is nonnegative, and the backward profile remains in [0,1]. The PGC overlap inequality and the paired Jordan bound have the required nonnegative margins.

On the finer grid, remaining payoff ages between 1/2 and 1 contribute about 0.231916 of the signed defect, and ages between 1/4 and 1/2 contribute about 0.106755. Thus this instance's principal signed work lies at macroscopic remaining age. Its tiny-age signed bands substantially cancel, while their nonnegative upper bounds remain larger. This supports retaining signs in a proposed estimate; it does not supply such an estimate.

The two errors are not close to zero, and the bracket is not close to zero. These data therefore do not approximate a normalized sharp two-anchor failure family. Refinement increases the optimized variation slightly while reducing artificial spatial-jump energy, but two grids cannot establish a limiting law or rate.

## Exact limitations

Velocity is periodic; small continuum marks below the mesh and real exterior marks are absent. Upwind transport produces artificial spatial jumps. The optimization is a finite nonconvex local search, and its terminal indicator is not a smooth classical continuum payoff. There is no proved convergence theorem for the optimized controls, no rigorous extremal bound, and no fixed-contrast continuum counterexample. The computation is useful for checking algebra and locating signed work, and is recorded at precisely that scope.

## Follow-up: shrinking anchor separation and spatial refinement

The same sigma1/contrast16/horizon1 setup was optimized for 100 iterations at each displayed separation, starting from the additive row each time. These runs address whether the distinct-anchor diagnostic approaches the sharp small-error regime as the incoming points move together.

| Position x velocity grid | Initial spatial separation | Baseline TV | Optimized TV | Measured seconds |
|---|---:|---:|---:|---:|
| 64 x 65 | 0.5 | 0.531405041 | 0.758376210 | 120.835 |
| 64 x 65 | 0.25 | 0.314907432 | 0.610690111 | 108.711 |
| 64 x 65 | 0.125 | 0.169709280 | 0.486428287 | 123.643 |
| 64 x 65 | 0.0625 | 0.088974982 | 0.383069868 | 121.254 |
| 128 x 65 | 0.0625 | 0.091195356 | 0.420371248 | 203.238 |

Additional files are `root_pcr_c16_n64_v65_sep05.json`, `root_pcr_c16_n64_v65_sep0125.json`, `root_pcr_c16_n64_v65_sep00625.json`, and `root_pcr_c16_n128_v65_sep00625.json`. The last run refines position and time while retaining the velocity grid. It increases the optimized TV at the smallest common separation, so discretization remains material. Across these runs the exact discrete dual/bracket checks stay below 2e-15.

The observed terminal TV decreases as the initial separation decreases on the fixed grid, and the corresponding classification error increases. These local searches therefore provide no approach to a small-error sharp failure family. Neither a continuum decay exponent nor an upper bound on the true optimum is inferred. No further numerical job is active at this milestone.
