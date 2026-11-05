# Interior-source-driven finite-grid steepening from zero data

Date: 26 October 2026. Status: exploratory local optimization, with source
algebra self-checked and array residuals verified separately from sparse
assembly. Independent team review is pending. No continuum conclusion follows.

**Finding.** With every initial/exterior/spatial datum zero and |h|≤1, the
optimized finite solutions develop large adjacent spatial increments by t=.75.
Those increments decrease under joint refinement. The optimal sources found
are nearly stationary spatial steps, and time-dependent kernels improve the
observed objectives only slightly over time-independent kernels. No new time
cascade or oscillatory source pattern was found.

## SDP1. The finite source problem

Use the exact finite stencil convention of `kinetic_spacetime_probe_20261026.md`,
with σ=1, λ=1/4, Λ=4. All initial values, all positive-time spatial boundary
values, all |v|≥1 values, and the far reservoir are fixed to zero. At every
interior time/space/velocity base impose

\[
 T_\Delta f=\sum_a w_a k_a D_a f+h,
 \qquad \lambda\le k_a\le\Lambda,\qquad |h|\le1. \tag{SDP1}
\]

The coefficient may depend on time, base point and increment radius, with the
same coefficient for each opposite-increment pair. The objective is
`J=f(.75,Δx,0)−f(.75,0,0)`. A comparison run restricts the coefficient to be
independent of time; **both** runs allow time-dependent source values. The
solutions themselves evolve from the zero initial state.

The artificial state restriction f∈[0,1] from earlier free-data experiments is
not imposed. The correct automatic bound is

\[
 |f^n_{i,j}|\le t_n\le3/4. \tag{SDP2}
\]

Indeed the arrays ±t_n, extended to all receiving and boundary nodes, have
zero velocity second differences and zero spatial transport; their backward
time differences are ±1. They are super/subsolutions of (SDP1) and dominate
the zero prescribed data. The finite M-matrix comparison principle proves
(SDP2) for every admissible source and kernel policy.

After t=.75, each saved candidate is actually continued to t=1 with source0,
coefficient λ and the same zero spatial/velocity-exterior data. Its absolute
value cannot exceed its attained maximum. The full discrete time interval is
therefore represented in every NPZ artifact.

## SDP2. Exact fixed-policy source optimum

For a fixed policy k, collect the interior unknowns at all time levels in u.
The implicit unscaled finite equation is `M_k u=h`, because all prescribed
data are zero. Let c give the minimized objective `cᵀu=−J`, and solve
`M_kᵀp=c`. Then

\[
 -J=p^Th,\qquad
 h_r=-\operatorname{sign}(p_r),\qquad
 J_{\max\,\text{at fixed }k}=\sum_r|p_r|. \tag{SDP3}
\]

The source bound is imposed in the original equation, not multiplied by Δt
twice: M_k already contains diagonal/backward coefficients ±1/Δt. As a direct
sanity check, setting the collision policy to zero leaves v=0 uncoupled;
the source optimizer returns exactly J=2(.75)=1.5 and max|f|=.75. This check is
only a time/source-algebra test, not an admissible elliptic candidate.

At a fixed selected source, the coefficient derivative of −J is
`p_r w_a D_a f`. The same formula supplies an envelope/subgradient choice when
the source is reoptimized; accepted updates are always checked by actually
resolving and reoptimizing h. For a time-independent kernel, sum this derivative
over time before selecting its bang-bang update. The dynamic search starts
from that static policy and allows separate time rows. This is a **local**
kernel search, even though the source optimization for each fixed kernel is
global and explicit.

Implementation: `kinetic_source_driven_probe_20261026.py`, importing the original
model unchanged. The earlier CLI's rejection of nonzero forcing was appropriate
for its f∈[0,1] state box. This new driver drops that box and uses (SDP2), so the
source-adjoint calculation is admissible here. Bounds assigned inside the model
are read only at prescribed nodes by the fixed-policy solver; this driver does
not invoke the old MILP builder with those placeholder interior bounds.

## SDP3. Main refinement results

The grids have Δx=1/m², Δv=1/m, Δt=1/(4m).

| m | fixed λ kernel J | static optimized kernel J | dynamic optimized kernel J | max|f| | J/(1+max|f|) |
|---:|---:|---:|---:|---:|---:|
| 3 | .810744140 | .927032323 | .927255786 | .546176451 | .599708905 |
| 4 | .699298494 | .883196084 | .883412703 | .561209081 | .565851630 |
| 5 | .606751700 | .831671701 | .832333173 | .569513827 | .530312737 |
| 6 | .532430455 | .781622981 | .782416684 | .574728109 | .496858270 |

The normalized column is only bookkeeping for the continuum estimate's
`||f||∞+||h||∞`; the optimization itself uses unnormalized (SDP1).
At m=6, the benefit of time-dependent kernels is .000793703. Only about4.31%
of its kernel entries vary over time. The source is time independent at every
interior (x,v) node for m=3,4; the fractions varying at m=5,6 are approximately
.91% and1.28%.

The finest source is predominantly `h=−1` on the left and `h=+1` on the right
of the observation interface, across all interior velocities. It is a single
spatial step, not a checkerboard or newly emerging high-frequency cascade.
The kernel's larger coefficients occupy narrow wedges near that interface.
The solution grows into a steep front from zero initial data. Nevertheless,
the finite velocity stencil, v=0 holding state, and discretized transport
remain possible sources of mesh bias; the observed source shape does not
remove those caveats.

## SDP4. Validation, artifacts and remaining scope

For every candidate the driver recomputes from arrays:

- `TΔ f−Σ w_a k_a D_a f−h` with the **selected** kernel and selected source;
- both finite Pucci inequalities with source allowance1;
- exact zero prescribed data, |h|≤1, λ≤k≤Λ, and the time barrier (SDP2).

The main table's equation residuals are below5.3×10⁻¹⁴. The zero-data errors
and time-barrier violations are zero. These are floating-point checks, not
interval certificates. The model's generic `linear_residual` field would
measure the source itself and is deliberately not used as an equation-error
claim in this driver.

Preferred prefixes are
`kinetic_source_m{3,4,5,6}_c16_20261026_{static,dynamic}`. Each JSON records
parameters, local-search history and checks; each NPZ records f, h, the selected
kernel, grids and the actual continuation. The main figures are
`kinetic_source_m6_c16_20261026_panels.png` and
`kinetic_source_refinement_20261026.png`, reproduced by
`kinetic_source_plots_20261026.py`.

```sh
python kinetic_source_driven_probe_20261026.py --nx 73 --vm 6 --nt 18 --output rerun_source_m6
python kinetic_source_driven_probe_20261026.py --nx 73 --vm 6 --nt 36 --output rerun_source_m6_timehalf
python kinetic_source_driven_probe_20261026.py --nx 51 --vm 5 --nt 15 --seed 1 --output rerun_source_m5_seed1
```

Both sensitivity runs are complete. At m=6 with Δt halved to1/48, the dynamic
objective increases slightly from .782416684 to .788044473 (static .787095652,
constant-λ .537266986), with residual below1.04×10⁻¹³ and the same exact
zero-data/source/barrier checks. Thus the large increment is not removed by
this time refinement. At m=5, random policy seed1 returns exactly the same
static and dynamic objectives as seed0. The prefixes are
`kinetic_source_m6_t36_c16_20261026_{static,dynamic}` and
`kinetic_source_m5_seed1_c16_20261026_{static,dynamic}`. No numerical process from
this block remains active. Independent team audit remains pending.

These computations do not yet supply a coherent sequence of classical
continuum solutions. In particular no interpolation/consistency estimate
keeps the continuum source uniformly bounded for these optimized mesh
profiles. A declining J with a large amplification factor can remain fully
compatible with some positive structural Hölder exponent. Conversely this
local search cannot exclude a different time-dependent global optimum. The
original research target remains open.
