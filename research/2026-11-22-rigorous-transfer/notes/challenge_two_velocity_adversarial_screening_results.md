# Two-velocity adversarial screening at Cauchy order

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **TVS35**.
Status: **executed finite-grid numerical diagnostic; no target theorem or
counterexample is claimed**.

The first screen with two velocity coordinates, while varying one spatial
coordinate, did not find a persistent advantage from coding the initial
field in the transverse velocity. Three materially different released
seeds reached gaps close to 0.57103; a fourth stopped at 0.56848. For each
of those frozen rows, forbidding dependence of the initial field on the
second velocity coordinate changed the optimal discrete gap by only
about 0.00003--0.00004. This conclusion is restricted to the executed
finite grid, common row family, seeds, and bounded optimization runs.

## 1. What was actually executed

The physical operator being approximated is d=2, sigma=1, with

    nu(dw)=|w|^(-3)dw,       lambda=1/2,       Lambda=5.

The normalization makes the constant-row one-coordinate marginal equal
to the earlier one-dimensional Cauchy normalization. Only x1 varies;
the field and row are independent of x2, while both v1 and v2 vary.
The domain is periodic with x1 period 2 and velocity periods 4 in both
coordinates. The transport speed is v1 on |v1|<=1.25 and has the declared
smooth periodic taper outside that band. The observed target is the
signed difference at t=1, v=(0,0), x1=0 and x1=1/16.

The grid is 32 spatial cells and 16 cells in EACH velocity coordinate,
128 Strang macro steps, eight independent temporal control blocks, and
130 independent even mark controls at every source grid point and block.
One central control is shared by the two isotropic central-square second
moment corrections; each other paired receiving cell has its own control.
The coefficient multiplier stays in [1,10]. Thus the two observation
points always use one common time/space/velocity/mark-dependent discrete
row; no separate maximizing row is selected for the two evaluations.

Four patterned initial fields were held fixed while optimizing the row,
then released to their exact discrete optimum for the current row:
vertical front, transverse-velocity checkerboard, a velocity-coupled
forecast pattern, and a multiscale transverse pattern. Each phase had a
240-second runtime cap and a 120-iteration cap. The eight phases stopped
at the runtime cap after 52--57 evaluated iterations. This is a local
nonconvex row search, not a certified global maximization.

The launch clock was observed at **13:26:32 UTC**. The completed batch
records **1950.315793894 seconds** of monotonic execution time, including
phase saves and setup. Completion was first observed by the research
agent at **14:01:40 UTC**. No idle time was added to this execution.

## 2. Achieved results

| Initial seed | Fixed-field gap | Released-field gap | Final released FW directional gap | Gain allowed by dependence on v2 for that same row |
|---|---:|---:|---:|---:|
| Vertical | 0.5693636394 | 0.5710176147 | 0.0000415051 | 0.0000352782 |
| Transverse checkerboard | 0.4571690814 | 0.5684840538 | 0.0001689540 | 0.0000374423 |
| Forecast code | 0.4626948708 | 0.5709896943 | 0.0000534957 | 0.0000371966 |
| Multiscale transverse | 0.5517059467 | 0.5710310907 | 0.0000422816 | 0.0000291549 |

The last column is computed exactly from the discrete backward covector:
its unrestricted positive part is compared with the positive part AFTER
summing that covector over v2. Thus it is a genuine restricted-initial-data
comparison for the SAME frozen row. It is not a comparison between global
optima in two different coefficient classes. The FW directional gap is
only a first-order stationarity diagnostic; it is not a global upper
bound for this nonlinear optimization problem.

For the best achieved row, the optimal initial field independent of all
velocity has gap 0.5710006366. The optimal vertical half-period field has
the same value. Its unrestricted initial field has gap 0.5710310907.
This is evidence that the discovered branch is nearly a vertical front
in this restricted one-spatial-coordinate experiment. It is not an
exclusion of other two-dimensional mechanisms. A separate full 2x+2v
experiment was launched to test that limitation directly; its data and
interpretation are not folded into this completed batch.

All executed forwards remained within the numerical maximum-principle
bounds, all controls remained admissible, and forward/backward objective
agreement was at roundoff scale. Exact final values, iterations, source
hashes, control arrays, fields and covectors are saved in the batch files.

## 3. Discretization and genuine limitations

For every noncentral velocity receiving cell the Cauchy mass is integrated
by the exact rectangular primitive

    -sqrt(w1^2+w2^2)/(w1 w2),

using corner differences. Physical periodic aliases in a square of
indices [-32,32]^2 are summed. The exact TOTAL mass outside the resulting
physical square is then included, but its distribution among periodic
receiving cells is homogenized. This last step is a declared tail
approximation; it is not exact pointwise integration of the full
periodized kernel. Increasing the alias square checks its size.

The singular central physical square is replaced by its exact quadratic
second-moment correction. Each axis moment is
2 hv log(1+sqrt(2)), and the same central coefficient controls both axes.
This is a consistent positive finite-grid correction, not an assertion
that the original singular operator equals a local nearest-neighbor
operator at this finite resolution.

Collisions use positive explicit Euler substeps. The largest possible
outgoing Euler mass is 0.5795701386, below the imposed cap 0.7. Transport
uses the exact semigroup of the positive spatial upwind generator, with
Strang half steps. It therefore retains spatial upwind numerical diffusion.
The source coefficients are grid values held over temporal blocks.

In particular the finite experiment does not itself supply a bounded
classical continuum solution of the exact target. No continuum limit,
error enclosure for the optimized row, domain exhaustion, exponent bound,
or all-exponent counterexample is established. The velocity torus,
transport taper, cell lumping, time discretization, and outer-tail
homogenization are all retained limitations.

## 4. Executed verification

The complete checks are in `../numerics/two_velocity/verification_v2.json`.
They include an independent NumPy reconstruction of the paired C++ step,
transpose and mass tests, finite differences of the actual row gradient,
constant-row Fourier modes, and independent adaptive quadrature checks
of the cell primitive. Representative recorded errors are:

* C++/NumPy step difference: zero at the executed test values.
* Collision transpose discrepancy: about 7.1e-15; adjoint mass discrepancy:
  about 5.7e-14, with a positive adjoint output.
* The best central finite-difference gradient discrepancy: about 2.2e-13.
* Constant-row velocity Fourier discrepancy: about 3.3e-16.
* Cell primitive versus adaptive quadrature: below 4e-15.
* Periodized-cell kernel L1 difference for alias radii 16 to 32:
  7.9650874e-6; for 32 to 64: 1.0467352e-6.

A coupled spatial Fourier block was also compared with the dense matrix
exponential of the SAME spatially discretized generator. At 8 and 16
macro steps the collision Euler substep happened to remain 0.009375,
and the maximum errors were 0.01719 and 0.01721. At 32 macro steps the
collision substep halved and the error fell to 0.00851. Thus the data
explicitly show why merely increasing macro-step count need not improve
the collision error unless its actual substep changes.

The continuum constant-row symbol is -pi|xi| in this normalization.
For the lowest coordinate Fourier mode, the absolute discrete symbol
errors at 8, 16 and 32 velocity cells per coordinate are approximately
0.39044, 0.23671 and 0.12756. At the executed 16-cell grid the lowest
symbol error is still several percent. These tests identify a visible
velocity-resolution limitation rather than certifying continuum accuracy.

## 5. Exact files and reproducibility

The manifest `../numerics/two_velocity/manifest.json` records Git blob,
SHA256 and byte count for all completed data and source inputs. The main
executed script is `../scripts/challenge_two_velocity_screen.py`, SHA256
**02ab69f53bb95401623b3a0e9d07f61b30fce9ea2bcb02dee8c0cd8ad1176315**.
Its C++ paired-mark kernel is `../scripts/challenge_two_velocity_accel.cpp`,
SHA256 **c57f6a91adf43543cbfd7cb5be02de7477410e0ff7045d4e3445bcd0ac03784c**.
It compiles without fast-math and with floating-point contraction off.
The frozen base solver and branch-search sources are also in the manifest.

The first verification used an earlier script before the extra Fourier
checks were added. Its exact bytes are preserved in
`../versions/challenge_two_velocity_screen_7a807811.py`, SHA256
**7a8078117b3d92c4ca2385eeba911db5e92afccbbc1fd4dc7d2b85e709b48d3b**.
That predecessor did not produce the optimized batch. Its initial
verification record remains separately preserved.

The new executable mathematical test is the full two-spatial-coordinate
screen, followed by frozen-row spatial/time and velocity/mark refinement.
The present batch alone supplies no reason to infer a universal front
reduction or a positive Hölder exponent for the unrestricted equation.
