# Full two-space, two-velocity adversarial screening

Date: 22 November 2026 UTC. Author: `/root/proof_challenge`.
Identifier: **F2S35**.
Status: **executed numerical diagnostic; no continuum theorem, exponent,
or target counterexample is claimed**.

The full 2x+2v experiment found a curved spatial-front branch that the
preceding x2-invariant experiment could not represent. Releasing four
different initial patterns produced discrete gaps between 0.68479 and
0.69844. A velocity/mark refinement substantially reduced the value of
the frozen coarse row, but reoptimization on that finer grid recovered
0.69045. Its initial field remained almost independent of velocity.
Spatial and velocity replays both show appreciable discretization error.
The evidence therefore motivates a geometric front test; it does not
establish a continuum mechanism or exclude other optimizing branches.

## 1. Fixed tuple, actual discrete problem, and timing

The tuple is d=2, sigma=1, lambda=1/2, Lambda=5, with the stable measure
`nu(dw)=|w|^(-3)dw`. Both spatial coordinates have period 2; both velocity
coordinates have period 4. The transport speed in coordinate i is vi on
`|vi|<=1.25`, with the explicitly implemented smooth periodic taper
outside that band. The objective is

    f(1,(1/8,0),(0,0))-f(1,(0,0),(0,0)),   0<=f_initial<=1.

One common coefficient field is used for the two observations. It may
depend on time block, both spatial coordinates, both velocity coordinates,
and the paired mark. The multiplier is in [1,10], so the row bounds are
[1/2,5]. Pairing enforces source-even marks without imposing receiver
symmetry. This is a finite periodic discretization, not a classical
solution of the repository target.

The main screen uses 16 cells in EACH spatial coordinate, 8 cells in EACH
velocity coordinate, 128 Strang macro steps, eight time blocks, and
34 independent paired-mark controls per source and block. One central
control is shared by the two central-square quadratic corrections.
The other controls resolve separate even receiving-cell pairs.

The row was optimized with four initial patterns: a vertical front, a
spatial checkerboard, crossed forecasts, and a multiscale phase pattern.
For each seed the initial field was first fixed and then released to its
exact discrete optimum for the current row. Each phase had a 240-second
and 120-iteration cap. All eight main phases reached the iteration cap.
The observed launch clock was **13:47:46 UTC**. The batch records
**1724.233003468 seconds** of actual monotonic execution; completed output
was observed at **14:26:01 UTC**. These are separate observations, not a
claim that the wall-clock interval equals the recorded compute time.

A bounded follow-up optimized the checker branch on 12 cells per velocity
coordinate, with 74 independent mark controls and the same spatial grid,
time blocks, target separation, and 128 macro steps. It stopped at its
900-second runtime cap after evaluation 90: the recorded phase time is
**908.869573101 seconds**, and total wrapper time is
**919.681398035 seconds**. Its final record was reviewed at
**14:36:29 UTC**. No new large experiment is pending in this batch.

## 2. Achieved coarse-grid values and the geometry comparison

| Seed | Fixed initial field | Released initial field | Final FW directional gap | Same-row gain from allowing x2 and v2 in the initial field |
|---|---:|---:|---:|---:|
| Vertical | 0.6752578174 | 0.6847891965 | 0.0005060580 | 0.0103596648 |
| Spatial checker | 0.5667819674 | 0.6984443449 | 0.0000544281 | 0.0250098810 |
| Crossed forecast | 0.5598102011 | 0.6901672728 | 0.0002558272 | 0.0176288581 |
| Phase checker | 0.5593110727 | 0.6877606475 | 0.0004449469 | 0.0128806212 |

Every comparison in the last column holds the row fixed. If rho0 is its
exact discrete backward covector, the free initial optimum is the sum of
its positive entries. The optimum among fields independent of x2 and v2
is the sum of the positive entries AFTER summing rho0 over those axes.
No separate coefficient maximization is performed in this comparison.
The FW gap is a first-order directional stationarity diagnostic for a
nonconvex optimization problem, not a global upper certificate.

For the best coarse checker row, the best initial field depending only
on x1 gives **0.6734344638501956**. Allowing both spatial coordinates but
no velocity gives **0.6983357745833322**, within 0.0001085703 of the free
value. The other released rows likewise have small gains from initial
velocity dependence: 0.0001571439, 0.0001342498, and 0.0005733964 for the
vertical, crossed-forecast, and phase-checker seeds. Thus the discovered
advantage is mainly spatial curvature of the initial front, rather than
a substantial initial velocity code. This describes the achieved rows
and seeds only.

The matched x2-invariant optimization on the same 8x8 velocity grid gave
**0.6657291945432083**, with final FW gap 1.171922969e-5. At 12x12 velocity
it gave **0.673688299812169**, with final FW gap 5.160558208e-5. These are
independently obtained local optima in a restricted row class. Their
differences from the full-grid runs are not certified differences between
global optima. The invariant runs took 29.632734751 and 141.088795504
seconds respectively, including both phases.

## 3. Frozen velocity/mark replay and the finer-grid optimization

The checker row was converted to ONE periodic multilinear interpolant in
the source velocity coordinates AND the physical receiving-mark
coordinates, and sampled on new grids. Mark inversion symmetry is
preserved. The row was not reoptimized during this replay. Cell masses
are exact for the declared approximation, but multiplying them by a
sampled interpolant value is not exact integration of a variable
coefficient over a new cell. The initial field was bilinearly interpolated
in velocity; the free-initial optimum for each new frozen row is also
reported. All cases below use 512 macro steps and the same separation 1/8.

| Velocity cells per coordinate | Mark controls | Interpolated fixed-field gap | Free-initial gap for the same frozen row | Same-row transverse gain |
|---|---:|---:|---:|---:|
| 8 | 34 | 0.6982429681 | 0.6982429778 | 0.0250772305 |
| 12 | 74 | 0.6417068379 | 0.6417662969 | 0.0185783940 |
| 16 | 130 | 0.6413019731 | 0.6413831370 | 0.0170336065 |

The 8-to-12 change is material. The smaller 12-to-16 change is useful
evidence for this particular interpolated row, but does not certify a
continuum limit, especially with spatial resolution fixed. The complete
three-case replay took 25.405216364 seconds. Forward/backward discrepancies
were below 2.8e-15 and the fields remained within [0,1].

Starting from that interpolated 12x12-velocity row, but with 128 macro
steps, the independently optimized finer row improved its initial free
gap **0.6421149696605006** to **0.6904487349773428**. Its final FW gap is
**0.00004183394913555708**. The maximum-principle range at the terminal
time is [0.002026472943854496, 0.997157977450249]. Its same-row restricted
initial optima are:

| Initial-data restriction | Achieved exact discrete optimum for the final finer row |
|---|---:|
| None | 0.6904487349773428 |
| Independent of all velocity | 0.6902841193341674 |
| Depending only on x1 | 0.6716049533026615 |
| Independent of x2 and v2 | 0.6716049533026613 |

The transverse gain remains 0.0188437817, while allowing initial velocity
dependence adds only 0.0001646156. This supports the same curved-spatial
interpretation at the tested finer velocity grid. It is not a claim of
joint spatial/velocity convergence of the optimized solution.

## 4. Frozen spatial/time replay exposes numerical diffusion

A separate replay used the vertical-seed released row, with one periodic
bilinear interpolant in both spatial source coordinates. The velocity
grid remained 8x8. The physical separation stayed 1/8, so it spans more
cells on the finer spatial grids. The initial field was interpolated;
the free-initial optimum was separately computed for the same frozen row.

| Spatial cells per coordinate | Macro steps | Fixed-field gap | Free-initial gap |
|---|---:|---:|---:|
| 16 | 128 | 0.6847891965 | 0.6847891965 |
| 16 | 512 | 0.6844409252 | 0.6844409485 |
| 32 | 512 | 0.7051655954 | 0.7062199096 |
| 64 | 512 | 0.7335858636 | 0.7348445481 |

At the last grid the best x1-only initial value is 0.7312373715200722;
the gain from allowing x2 and v2 is 0.0035635429. Thus refining spatial
upwind diffusion changes both the magnitude and the apparent transverse
advantage. These four runs took approximately 0.79, 1.95, 7.36 and
36.29 seconds. The velocity grid remains coarse throughout. This replay
cannot be read as a convergence study of the finer optimized checker row.

## 5. Discretization and executed verification

The collision primitive, central-square correction, C++ paired update,
and full-tail approximation are inherited byte-for-byte from TVS35,
`challenge_two_velocity_adversarial_screening_results.md`. Noncentral
cell masses use the exact rectangular primitive
`-sqrt(w1^2+w2^2)/(w1*w2)`. Physical aliases in [-32,32]^2 are summed.
The exact TOTAL mass outside that alias square is retained but its
distribution among periodic receiving cells is homogenized. The central
singular square uses its quadratic moments, with a shared central control.
Neither step claims exact equality to the continuum nonlocal operator.

Transport is the exact semigroup of the tensor sum of two positive
spatial upwind generators, evaluated by a two-dimensional FFT. It retains
upwind spatial diffusion. Collisions use positive Euler substeps inside
Strang splitting. The maximal outgoing Euler mass is below 0.7; at the
12x12 finer optimization it is 0.579451850271825. The field is periodic,
and transport is tapered outside the stated central velocity band.

The new full-dimensional verification records:

* Transport transpose discrepancy 3.55e-15; positive adjoint output and
  mass discrepancy 2.27e-13.
* Actual row-gradient central finite-difference discrepancy 9.43e-13
  at the best tested increment.
* Exact x2-invariant reduction to the independently implemented 1x+2v
  solver, with discrepancy 7.77e-16.
* A two-spatial-mode benchmark against the independent dense exponential
  of the SAME discretized constant-row generator: errors 0.0166712,
  0.0167430, and 0.00825848 at 8, 16, and 32 macro steps. The first two
  cases share collision step 0.009375; the last halves it.
* A separate check of the actual 12x12-velocity gradient gives discrepancy
  2.13e-12 at the best tested increment, with forward/adjoint agreement
  5.55e-17 and covector mass 4.86e-16.

The inherited velocity tests independently checked the rectangular
primitive, paired update, alias tails, and Fourier symbols. In particular
the lowest continuum Cauchy-symbol errors at 8,16,32 velocity cells per
coordinate are about 0.39044, 0.23671, 0.12756. These checks validate
implementation identities and expose resolution errors; they do not
provide a continuum enclosure for an optimized rough row.

## 6. Lossless files, exact reproduction, and continuation

`../numerics/full_two_dimensional/manifest.json` records the exact data,
source inputs, byte sizes and hashes. Every final optimization stores its
row, initial/terminal fields and backward covector in an NPZ, plus its
complete JSON/JSONL trace. The scripts retain the hashes of their executed
dependencies. The older exploratory geometry PNG is preserved but marked
noncanonical: its image extent has a half-cell axis placement, so it is
not used for a quantitative geometric claim.

The largest NPZ is also preserved as a byte-shuffled, DEFLATE-compressed
archive. `challenge_lossless_npz_archive.py` records every uncompressed ZIP
member hash and all relevant ZIP metadata, reverses the shuffle, rebuilds
the original NPZ, and verifies its WHOLE-FILE SHA256. This uses no rounding,
quantization, or altered array dtype. The validated Python/zlib versions,
compressed size and exact roundtrip result are in
`lossless_archive_verification.json`. The original NPZ remains intact.
Reconstruct with:

```sh
python research/2026-11-22-rigorous-transfer/scripts/challenge_lossless_npz_archive.py decode research/2026-11-22-rigorous-transfer/numerics/full_two_dimensional/checker_refined_n16v12b8.byte_shuffled.zip restored_checker.npz
```

The decoder refuses a whole-file checksum mismatch; reproducing the exact
DEFLATE bytes requires a compatible recorded zlib encoder. Every raw NPY
member is separately verified before rebuilding the ZIP.

The actual main command was:

```sh
python research/2026-11-22-rigorous-transfer/scripts/challenge_full_two_dimensional_screen.py --nx 16 --nv 8 --steps 128 --blocks 8 --contrast 10 --pattern all --phase-seconds 240 --iterations 120 --output research/2026-11-22-rigorous-transfer/numerics/full_two_dimensional/n16v8b8
```

The bounded refined command and its source hash are recorded by
`checker_refined_n16v12b8_initialization.json` and the wrapper script.
No theorem about a universal front geometry, sharp exponent, or failure
of the target follows. A further numerical claim would require joint
frozen-row spatial/velocity refinement at fixed physical separation,
followed by a controlled separation study; no such extra large batch is
claimed here. The unrestricted mathematical target remains open.
