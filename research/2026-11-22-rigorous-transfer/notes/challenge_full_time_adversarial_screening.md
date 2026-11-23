# Full-time common-row adversarial screening at Cauchy order

Date: 22 November 2026. Author: `/root/proof_challenge`.
Status: **NUMERICAL_DIAGNOSTIC; the exact target remains open.**

## 1. Question and strongest supported finding

The experiment maximises a final spatial point difference for a **single
common source-even row** in a genuinely time-dependent kinetic evolution.
It first uses five fixed physical mark bands, then allows independent
coefficients on **every paired receiving offset** of the velocity grid,
with 8 and 32 independent time blocks. The coefficient contrast is fixed
within each run; the main comparison uses `lambda=1`, `Lambda=10`,
`sigma=2s=1`.

On the completed local-ascent runs, increasing the radial control family
and the number of time blocks gives a modest improvement. At spatial
grids 32 and 64, the best completed paired-mark values are approximately
`0.583196` and `0.461914`, for separations `1/16` and `1/32`. These are
**achieved finite-grid values**, not certified maxima. A random start on
32 reaches `0.582364`; it does not expose a distinct larger branch.

The initial classifier selected by the exact discrete dual problem is
almost a single vertical half-period step. Replacing it by that step loses
only about `1.17e-5` and `2.18e-4` of the achieved objective on the two
paired-mark grids. Thus the completed searches favour one spatial front.
They have not found a new full-time multiscale mechanism that defeats the
target. No continuum Hölder exponent is inferred from the table.

This probe builds on, but differs from,
`research/2026-11-15-continuation/code/common_row_resolved_kinetic_probe.py`,
exact `869a022794e8329b1eb04f55a09c0b41d340af5e`. That earlier probe optimises
spatial Brier discrimination between two velocity-smoothed laws. Here the
objective is the exact discrete operator norm of one final point
difference, with a free initial bounded field; cell-integrated marks,
central-cell correction, full paired controls, and independent frozen-row
checks are explicit.

## 2. Model, common row, and admissible exterior choices

The spatial period is 2, the velocity period is 4, and `T=1`. Grid sizes
are `(nx,nv)=(32,64),(64,128),(128,256)`. The final points are
`(x,v)=(0,0)` and `(dx,0)`. The transport speed is a smooth periodic
function `b(v)` equal to the actual velocity `v` for `|v|<=1.25`, smoothly
cut off outside that region. The target imposes its equation only for
`|v|<1`, so this is a legitimate choice of exterior evolution in a
corresponding continuum model. It is not a claim about a full-line kinetic
equation imposed at every exterior velocity. Periodic bounded receiving
values are allowed by the target's global-in-velocity sup norm.

The underlying full-line mark density is **unnormalised** `|w|^(-2)`.
All source controls lie in `[1,Lambda]` and are shared by both final-point
laws. They depend on physical time, source position, source velocity, and
the chosen even mark class. No receiver-symmetry assumption is inserted.

The first control family is constant on physical radial bands

\[
 [0,1/4),\ [1/4,1/2),\ [1/2,1),\ [1,2),\ [2,\infty).
\]

The resolved family has one independent coefficient for each paired
nonzero receiving offset of the periodic velocity grid. That coefficient
is repeated on all physical mark cells that wrap to the same paired
offset; the central cell is tied to the nearest-pair coefficient. This
defines an even stable-comparable full-line coefficient before numerical
quadrature. There are 32 and 64 independent mark controls on the main
32 and 64 spatial grids. Their number grows with resolution, so this
comparison does not remain in one fixed finite radial family.

The finite grid itself has an atomic jump generator. It is not an
admissible classical solution of the continuum target. The row extensions
above explain what is being approximated; they do not supply the missing
continuum convergence or classical-solution certificate.

## 3. Positive discretisation and the exact discrete dual objective

Let `P=4`, `hv=P/nv`. The total mass of a nonzero periodic receiving cell
centred at `j hv` is integrated exactly:

\[
 W_j=\frac\pi P\left[
 \cot\frac{\pi(j-1/2)}{n_v}
 -\cot\frac{\pi(j+1/2)}{n_v}\right].
\]

Finite physical bands are integrated cell by cell; the full remaining
tail is the difference from these periodised masses. The singular central
cell is replaced by its positive second-moment correction

\[
 \int_0^{h_v/2}\!w^2|w|^{-2}\,dw\,
 \frac{f(v+h_v)+f(v-h_v)-2f(v)}{h_v^2}
 =\frac1{2h_v}\delta_{h_v}^2f.
\]

Remote cells that wrap to the same grid velocity are mass-lumped to zero,
as in ordinary receiving-cell quadrature. The correction does not make
the full quadrature second order; its low-frequency constant-row error
is empirically first order in `hv`.

Each collision substep is

\[
 u^+=u+\Delta s\sum_b a_bL_bu,
 \qquad
 \rho^+=\rho+\Delta s\sum_bL_b(a_b\rho).
\]

The second formula is the true transpose. Moving `a_b` outside its
receiving action would be a different, incorrect adjoint. The global
outgoing Euler mass is at most 0.7. Transport uses the exact positive
semigroup of the upwind spatial generator, with Strang half steps around
the collisions. Constants are preserved and the field map is a positive
contraction in the discrete sup norm.

For a frozen row, pull back the terminal signed covector
`delta_(dx,0)-delta_(0,0)` through the true adjoint. If its initial value is
`rho0`, then

\[
 \max_{0\leq u_0\leq1}
    \{u_T(dx,0)-u_T(0,0)\}
   =\sum (\rho_0)_+
   =\frac12\sum|\rho_0|.
\]

The maximising initial field is selected exactly as `1_(rho0>0)` for
every row trial. The row derivative at a collision substep is
`Delta s rho_after L_b u_before`; it is accumulated over each time
block. Box-constrained Frank–Wolfe ascent with a sufficient-increase line
search changes the **same** row for both laws. The objective is nonconvex
in the collection of time-block coefficients. Its recorded directional
gap is not an upper bound on the unknown global optimum.

The optional C++ loops implement these same paired operations without
large intermediate arrays. They change the evaluation cost, not the
discretisation. The pure NumPy implementation remains available.

## 4. Completed achieved values

### Fixed five physical mark bands, eight time blocks

| Spatial × velocity grid | Contrast | Separation | Achieved gap | Last directional gap |
|---|---:|---:|---:|---:|
| 32 × 64 | 2 | 0.0625 | 0.1457331175 | 9.23e-4 |
| 32 × 64 | 4 | 0.0625 | 0.3038350068 | 4.64e-4 |
| 32 × 64 | 10 | 0.0625 | 0.5795655743 | 1.02e-3 |
| 64 × 128 | 2 | 0.03125 | 0.0910261578 | 1.14e-4 |
| 64 × 128 | 4 | 0.03125 | 0.2095534133 | 3.82e-4 |
| 64 × 128 | 10 | 0.03125 | 0.4574539637 | 1.18e-3 |
| 128 × 256 | 10 | 0.015625 | 0.3407390339 | 5.92e-3 |

The 128 run stopped after 11 updates at its bounded runtime, and is
visibly less optimised. The 32 contrast-2 run used 12 updates; the other
32/64 fixed-band runs used 30. These differences matter when comparing
achieved values.

### Every paired mark, contrast 10

| Grid | Mark controls | Time blocks | Achieved gap | Last directional gap |
|---|---:|---:|---:|---:|
| 32 × 64 | 32 | 8 | 0.5827800694 | 8.63e-6 |
| 32 × 64 | 32 | 32 | 0.5831958309 | 1.59e-5 |
| 64 × 128 | 64 | 8 | 0.4617664111 | 2.91e-6 |
| 64 × 128 | 64 | 32 | 0.4619139398 | 8.00e-6 |
| 32 × 64, random seed 42 | 32 | 32 | 0.5823642588 | 7.89e-4 |

Warm starts use the exact positive-weight embedding of the fixed-band
operators into the paired family. It reproduces the original source
operator, its transpose, and the whole free-initial-field objective before
ascent. The random run instead starts from an independently sampled
interior row. Its unfinished directional gap is substantially larger.

Temporal controls are not literally stationary: their normalised,
rate-weighted root-mean-square variation across the 32 blocks is about
0.211 and 0.249 on the two grids. The meaningful simpler observation is
about the initial classifier: a vertical half-period indicator gives
`0.5831890290` and `0.4618132082`, almost all of the achieved values.

## 5. Frozen physical rows, time refinement, and continuous-position checks

Mesh changes are not interpreted by silently changing the row. For a
frozen paired row, the saved source coefficients are bilinearly prolonged,
and each fine receiving cell gets the exact periodised-Cauchy average of
the **same coarse physical mark coefficient**. The central correction is
treated consistently. The transfer matrix has nonnegative entries and
row sums one; on an unchanged velocity grid it is the identity.

| Frozen row | State grid | Fixed physical separation | Free initial gap | Prolonged saved initial gap |
|---|---|---:|---:|---:|
| Paired 32, 32 blocks | 32 × 64 | 0.0625 | 0.5831958309 | 0.5831958309 |
| Same row | 64 × 128 | 0.0625 | 0.5787625123 | 0.5786678935 |
| Same row | 128 × 256 | 0.0625 | 0.5883984795 | 0.5882876066 |
| Paired 64, initial 3-update row | 64 × 128 | 0.03125 | 0.4611151335 | 0.4611151335 |
| Same row | 128 × 256 | 0.03125 | 0.4505827673 | 0.4505630292 |

These are useful consistency probes but are not a certified convergence
study. The nonmonotonic changes and the remaining differences are kept.
For the same 64 row on the same state grid, doubling macrosteps from
128 to 256 and halving the collision CFL changes the gap from
`0.4611151335` to `0.4582883865`.

A separate event-driven diagnostic removes **spatial upwind diffusion
and time splitting**. It keeps the finite velocity chain, evolves position
continuously by the exact transport between events, uses uniformisation
at a constant dominating rate, and accepts paired marks with the actual
common source coefficient. Coefficients are evaluated in reversed
physical-time order when pulling the final value back to the initial
field. Shared proposal times, marks, and acceptance uniforms couple the
two marginals without changing either marginal law. The saved initial
sign field is linearly interpolated in position; it is not re-optimised.

| Saved row and field | Monte Carlo gap | Standard error | Paired trajectories |
|---|---:|---:|---:|
| Paired 32, 32 blocks | 0.6180826078 | 0.0016842 | 100,000 |
| Paired 64, initial 3-update row | 0.4579510788 | 0.0018468 | 100,000 |
| Fixed-band 128, 11-update row | 0.3417157266 | 0.0018899 | 100,000 |

The 99% bounded-variable Hoeffding radius for each displayed difference
is `0.010294`; the smaller standard errors are empirical sampling
diagnostics. These intervals do not include velocity quadrature or
continuum modelling error. In particular, the 32 result exposes a
material difference from its upwind approximation. There is no claim
that upwind error always has one sign, and the interpolation of the saved
initial field is part of the stated continuous-position experiment.

## 6. Verification and numerical limitations

The full details are in the JSON verification records.

* Random-direction adjoint checks against central finite differences
  agree to approximately `1e-12` in fixed-band mode and `1.7e-13` in
  paired mode. The test includes a coarser source-control grid and its
  true interpolation transpose.
* Constants, positivity, sup bounds, positive adjoint mass, and the
  forward/adjoint objective agree to floating-point accuracy. The optional
  native loops reproduce the NumPy full gradient to about `8.2e-17` in
  the direct small-grid comparison. Larger repeated evaluations have
  errors up to roughly `5.5e-14`, which are retained in their logs.
* The constant periodic Cauchy symbol is compared with `-pi |eta|`.
  First-mode relative errors for velocity sizes 32, 64, 128, 256, 512 are
  about `0.02954, 0.01521, 0.00771, 0.00388, 0.00195`.
* Exact finite-dimensional matrix exponentials benchmark the full
  semidiscrete kinetic time evolution. When collision time steps are
  decreased as well as macrosteps, the tested errors decrease. An earlier
  fixed-CFL run had plateaus in collision step size; its nonmonotone
  output is preserved rather than relabelled as time convergence.
* Continuous-position uniformisation is independently checked against
  exact velocity-matrix Fourier evolution. One case is constant-row;
  the other has noncommuting time blocks and source-velocity dependence,
  so it checks both time ordering and source/receiver orientation. The
  observed difference errors are about `-1.45` and `0.25` empirical
  standard errors, respectively.

The exact upwind transport semigroup still has artificial spatial
diffusion of size about `|b(v)| dx/2`. Treating its exact time evaluation
as exact continuum transport would be wrong. The separate event-driven
check addresses that issue for saved rows, but leaves the velocity grid
and small-mark quadrature. All controls and initial fields are finite
dimensional; no optimisation over arbitrary measurable rows is certified.
Even apparent power-law decay over three changing grids would therefore
not establish a target exponent or refute every positive exponent.

## 7. Reproducibility, provenance, and the next useful action

The main implementation is
`scripts/challenge_adversarial_kinetic_oscillation.py`, exact Git blob
`667b6015b04af02fae65aa44de357446631a1539`. Supporting files are
`challenge_paired_accel.py/.cpp`, `challenge_frozen_row_replay.py`, and
`challenge_continuous_x_uniformization.py/.cpp`. Their exact hashes,
result hashes, and warm-start dependencies are recorded in
`results/challenge_adversarial_run_manifest.json`. Saved NPZ files retain
the actual rows, initial fields, final fields, and pulled-back signed
covectors; replay-only NPZ files retain fields and the mark-transfer matrix.
Compilation products are reproducible and stored outside the repository.

The first 128 fixed-band run was launched under the preserved script
SHA256 `683e966a...`. Its old `save()` implementation re-read the script
file while a later paired-mode extension was being written, so its raw
JSON records the later source hash `36d7116f...`. This is a provenance
error, not a change to the running Python code or its numerical values.
The manifest explicitly records the executed version. Current code
captures its source hash on import, and the saved 128 row is separately
replayed under the current unchanged fixed-band algorithm. Earlier script
versions, including the exact first fixed-CFL version, are preserved.

The numerical jobs used bounded runtime budgets, with checks between
iterations; one expensive iteration can overrun its budget, and the
actual elapsed values are logged. They ran concurrently during the fixed
project window beginning 08:09:04 UTC. This note does not sum concurrent
job times as elapsed research time.

The next numerical action with a concrete mathematical purpose would be
to seed a genuinely different multiscale spatial/velocity classifier and
ask whether the full paired family finds a branch with greater retained
separation. The present vertical-front branch is already well represented
by the ordinary half-period initial indicator. A proposed analytic
reduction from arbitrary classifiers to such fronts would need a proof;
these computations do not provide a rearrangement theorem. The separate
theoretical investigation should continue to use the original source
law and the audited contact/reset ledgers, whose communication step is
still open.
