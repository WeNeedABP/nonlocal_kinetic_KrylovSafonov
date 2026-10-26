# Time-dependent finite-grid Pucci search, 26 October 2026

**Status:** exploratory floating-point computation. No continuum counterexample,
Hölder estimate, or rigorous computer-assisted certificate is obtained. The
strongest observed pattern is a steep interface sustained by sharp bounded
velocity-exterior data. Refining the space/velocity grid decreases its adjacent
jump, and fixing smooth exterior data substantially weakens it. No coherent
space-time cascade was found. This probe addresses the time-dependent target in
`launch_message.txt`; it does not restrict the optimization to stationary states.

The main implementation is `kinetic_spacetime_milp_20261026.py`, with plotting in
`kinetic_spacetime_plots_20261026.py`. The source is self-contained apart from
NumPy, SciPy 1.17.0 and Matplotlib. Coarse MILP solves use the HiGHS 1.8.0 binding
bundled privately with SciPy; policy-only runs do not use that private binding.
This first saved probe block was closed at the observed clock
2026-10-26T11:39:34Z in the current fixed research window. Subsequent work should
check file timestamps rather than infer elapsed research time from this note.

## N1. Exactly which finite problem was solved

Here d=1, σ=2s=1, λ=1/4, and Λ is either 1 or 4. Unknown values
`f[n,i,j]` and a far-velocity reservoir `e[n,i]` lie in [0,1]. The grids cover
0≤t≤3/4, −1≤x≤1 and −2≤v≤2, with uniform spacings Δt, Δx, Δv.
For every n≥1, interior spatial node, and |v_j|<1, impose

\[
 T_\Delta f=\frac{f^n_{i,j}-f^{n-1}_{i,j}}{\Delta t}
 +\begin{cases}
 v_j(f^n_{i,j}-f^n_{i-1,j})/\Delta x,&v_j>0,\\
 v_j(f^n_{i+1,j}-f^n_{i,j})/\Delta x,&v_j<0,\\
 0,&v_j=0,
 \end{cases}
 \qquad M^-_\Delta f\le T_\Delta f\le M^+_\Delta f. \tag{N1.1}
\]

Both the upwind transport and the collision operator are implicit at time n.
Initial data, positive-time spatial boundary values, and |v|≥1 values are free
bounded controls unless a sensitivity run fixes them. The far reservoir is
shared by all v-receivers outside [−2,2] at the same (t,x), so it describes a
consistent bounded exterior function, rather than a separately chosen value
for each PDE row. There is **no zero-exterior killing assumption**.

Let m=1/Δv, k=1,…,3m and

\[
 D_k=f(v+k\Delta v)+f(v-k\Delta v)-2f(v),\qquad
 w_k=\int_{(k-1/2)\Delta v}^{(k+1/2)\Delta v}r^{-1-\sigma}\,dr.
\]

The missing interval 0<r<Δv/2 is represented by the quadratic small-increment
approximation, adding
`(Δv/2)^(2−σ)/((2−σ)Δv²)` to w₁. A final positive tail weight
`((3m+1/2)Δv)^(-σ)/σ` multiplies `D_tail=2(e−f)`.
Receivers outside the stored velocity interval use e. With these positive
weights,

\[
 M^-_\Delta f=\sum_a w_a[\lambda D_a^++\Lambda D_a^-],\qquad
 M^+_\Delta f=\sum_a w_a[\Lambda D_a^++\lambda D_a^-], \tag{N1.2}
\]

where D⁻=min(D,0). Since the image of the coefficient box
`[λ,Λ]^{number of radii}` under `a↦Σ w_a a_a D_a` is exactly the interval
[M⁻,M⁺], (N1.1) is **equivalent for this finite stencil** to existence of
increment-even coefficients a_a∈[λ,Λ] realizing TΔf. Coefficients may depend
arbitrarily on n,i,j and radius; no receiver/base-point pair symmetry is imposed.
All saved preferred runs use h=0. The CLI rejects nonzero `--forcing`, because
the current unconstrained adjoint source-control shortcut would not enforce
state bounds when h≠0.

The objective is

\[
 J=f(3/4,\Delta x,0)-f(3/4,0,0). \tag{N1.3}
\]

Thus both observation points lie in the desired late interior for every
reported grid. New outputs also explicitly evolve the attained state from
t=3/4 to t=1 with constant coefficient λ, using the same monotone implicit
scheme and freezing all attained spatial/exterior values. Continuation arrays,
times and residuals are saved. This is a numerical full-time continuation; it
is not a construction of a classical continuum solution.

## N2. Optimization and checks

The mixed-integer formulation is exact for (N1.1): introduce P=max(D,0) and
binary z, using D∈[−2,2],
`P≥D`, `P≥0`, `P≤D+2(1−z)`, `P≤2z`. The Pucci inequalities then become linear.
Only the PDE rows are scaled for the solver; checks use unscaled expressions.

For larger grids, fix a coefficient policy and optimize initial/boundary data
by a sparse M-matrix adjoint. If M is the interior matrix and B the boundary
matrix, solve `Mᵀp=c_interior`; the objective's boundary gradient is
`c_boundary−Bᵀp`. Selecting the appropriate endpoint of each allowed boundary
interval gives the global optimum for that **fixed** coefficient policy. The
coefficient derivative is `p_row w_a D_a`. Move toward the corresponding
bang-bang policy, accepting only objective improvements, with a finite
backtracking line search. This is a local policy search over variable kernels,
not a proof of global optimality. The run stops if no tested step improves J
by more than 10⁻⁹, or at the requested iteration cap.

Every candidate is checked again by array arithmetic, independently of sparse
constraint assembly: backward time difference, signed upwind transport,
symmetric receiving differences, and both Pucci bounds are recomputed. The
validator also constructs an explicit realizing kernel. If `mid=(M⁺+M⁻)/2`
and `rad=(M⁺−M⁻)/2`, use

\[
 \theta=\operatorname{clip}((T_\Delta f-\mathrm{mid})/\mathrm{rad},-1,1),\qquad
 a_a=\frac{\lambda+\Lambda}{2}
       +\frac{\Lambda-\lambda}{2}\theta\operatorname{sign}D_a. \tag{N2.1}
\]

For rad=0 use θ=0. The NPZ field `kernel` stores this canonical realization;
newer outputs additionally store `selected_kernel`, the actual optimized
policy when policy iteration supplied the candidate. Neither field is inferred
from a plot. JSON files contain bounds, Pucci and realization residuals, policy
history, parameters, software version and actual elapsed solver time.

The independent audit `kinetic_spacetime_numerical_audit_20261026.md` and its
array-only checker, when present, give a separate verification record. Floating
point residuals and MIP bounds are **not interval/rational certificates**.

## N3. Results and observed pattern

The free-control contrast-four refinement series is:

| Δx | Δv | Δt | constant-λ optimum | optimized J | method |
|---:|---:|---:|---:|---:|---|
| 1/4 | 1/2 | 1/8 | .774387128 | .934080355 | warm MILP / policy |
| 1/8 | 1/2 | 1/16 | .655480287 | .884528463 | policy |
| 1/9 | 1/3 | 1/12 | .545641665 | .823033091 | policy |
| 1/16 | 1/4 | 1/16 | .390476801 | .711976915 | policy |
| 1/25 | 1/5 | 1/20 | .292296972 | .619704541 | policy |
| 1/36 | 1/6 | 1/24 | .228265227 | .546950811 | policy |

The first coarse warm MILP terminated at its requested 2% relative gap:
feasible J=.9340803546 and floating-point dual upper bound .9526629103.
HiGHS's `kOptimal` status here means that tolerance was met, not that the exact
global optimum was certified. The finer rows are local-search lower bounds on
the discrete maximum. Their maximum recomputed Pucci violations are below
1.8×10⁻¹³. Small value excursions up to about 10⁻¹⁵ are roundoff.

At Δx=1/16, Δv=1/4, halving Δt from 1/16 to 1/32 and then 1/64 changes J from
.711976915 to .708653590 and .707055905. At fixed Δx=1/16 and Δt=1/32, halving
Δv from 1/4 to 1/8 lowers J from .708653590 to .654803206. This makes the
velocity-grid effect visible separately from the time-grid effect.

For λ=1/4, Λ=4 (contrast sixteen), J=.948475578 on
(Δx,Δv,Δt)=(1/16,1/4,1/32), and J=.884088888 on
(1/36,1/6,1/24). The apparent larger persistence is consistent with a much
weaker possible Hölder exponent; finite values do not decide that question.

All sensitivity rows below have Δx=1/16, Δv=1/4, Δt=1/32. “Smooth” means the
fixed profile `(1+tanh((x−Δx/2)/.25))/2`, with width .25 independent of Δx.
Unless the last column says smooth/constant, positive-time spatial inflow
values remain free bounded controls.

| velocity exterior | initial data | spatial boundary | J, Λ=1 | J, Λ=4 |
|---|---|---|---:|---:|
| free | free | free | .708653590 | .948475578 |
| constant .5 | free | free | .244577842 | .345898096 |
| smooth | free | free | .319312502 | not run |
| smooth | smooth | free | .195160612 | .343197297 |
| smooth | smooth | smooth | .195160499 | .343197006 |
| constant .5 | constant .5 | constant .5 | not run | <10⁻¹⁴ |

The sharp free-exterior candidate starts from a spatial step and largely
preserves it. Its low-radius coefficient policy is approximately organized by
the sign of x·v; the exterior step remains sharp at every time. The time–space
panel shows no cascade of newly forming scales. With smooth initial and
velocity-exterior controls, contrast-four J instead grows from .124353002 at
t=0 to .195160612 at t=.75; variable coefficients can sharpen a smooth profile
on this finite grid, but this does not provide an unbounded refinement sequence.

The requested compact figures are:

- `kinetic_spacetime_sensitivity_free_c16_20261026_panels.png`: strongest current
  J, actual selected coefficients at radii .25, .5 and 1.5.
- `kinetic_spacetime_policy_n73_m6_t18_c4_20261026_panels.png`: finest simultaneous
  contrast-four refinement; canonical realizing coefficients are labeled.
- `kinetic_spacetime_sensitivity_both_smooth_20261026_panels.png`: smooth initial
  and velocity-exterior controls, free spatial boundary.

## N4. Preferred artifacts and exact reproduction

The following stable prefixes each have a JSON report and compressed NPZ arrays:

1. `kinetic_spacetime_warm_n9_m2_t6_c4_20261026`: coarse MIP bound, plus `.log`.
2. `kinetic_spacetime_policy_n19_m3_t9_c4_20261026`,
   `kinetic_spacetime_policy_n33_m4_t12_c4_20261026`,
   `kinetic_spacetime_policy_n51_m5_t15_c4_20261026`,
   `kinetic_spacetime_policy_n73_m6_t18_c4_20261026`: main refinement series.
3. `kinetic_spacetime_sensitivity_free_20261026` and
   `kinetic_spacetime_sensitivity_free_c16_20261026`: main continued examples.
4. `kinetic_spacetime_sensitivity_constant_20261026`,
   `kinetic_spacetime_sensitivity_smooth_20261026`,
   `kinetic_spacetime_sensitivity_both_smooth_20261026`, and the existing
   `_c16_20261026` variants: exterior-control tests.
5. `kinetic_spacetime_sensitivity_all_smooth_20261026`,
   `kinetic_spacetime_sensitivity_all_smooth_c16_20261026`,
   `kinetic_spacetime_sensitivity_all_constant_c16_20261026`: all-boundary tests.
6. `kinetic_spacetime_time_n33_m4_t48_c4_20261026`,
   `kinetic_spacetime_velocity_n33_m8_t24_c4_20261026`, and
   `kinetic_spacetime_policy_n73_m6_t18_c16_20261026`: separate resolution checks.

Items 1–2 predate explicit t=.75→1 continuation storage, so their arrays stop
at .75. They solve the stated full time-dependent finite problem up to that
time; the monotone extension is available but was not executed in those files.
Items 3–6 include actual continuation arrays and residuals. Rerunning any prefix
with the current script adds continuation without changing the earlier problem.

Historical `kinetic_spacetime_lp_n17_m2_t12_20261026` and
`kinetic_spacetime_lp_n19_m3_t9_20261026` came from an earlier general LP solver
and have unscaled residuals 8.6×10⁻⁵ and 2.1×10⁻⁵. They are retained as failed
numerical records and superseded by the adjoint-policy implementation; do not
use them as high-accuracy feasible candidates. The first unseeded coarse MIP
`kinetic_spacetime_n9_m2_t6_c4_20261026` found an incumbent worse than its fixed
λ baseline and is superseded by the warm-start file. The `lp_n13` artifact has
residual 1.1×10⁻⁸ and is likewise not a preferred candidate.

Example reproduction commands, from the repository root:

```sh
python kinetic_spacetime_milp_20261026.py --nx 9 --vm 2 --nt 6 --time-limit 45 --gap .02 --output rerun_coarse
python kinetic_spacetime_milp_20261026.py --nx 73 --vm 6 --nt 18 --policy-only --policy-iterations 40 --output rerun_fine
python kinetic_spacetime_milp_20261026.py --nx 33 --vm 4 --nt 24 --upper 4 --policy-only --policy-iterations 40 --output rerun_free_c16
python kinetic_spacetime_milp_20261026.py --nx 33 --vm 4 --nt 24 --exterior-mode smooth --initial-mode smooth --spatial-mode smooth --policy-only --policy-iterations 40 --output rerun_all_smooth
python kinetic_spacetime_plots_20261026.py rerun_fine rerun_free_c16 rerun_all_smooth
```

No optimization run remains active from this reported block. Further runs
should be added explicitly, with their parameters and actual outputs.

## N5. Why this does not settle the target

The exact realizability statement is for the finite symmetric stencil, not the
continuum integral. The mesh still has finitely many velocity states, a v=0
holding state, upwind numerical diffusion, and quadrature/subgrid modeling.
No uniform consistency estimate is established for this optimized family.
Interpolating its arrays would not produce a classical solution with a source
bounded independently of the mesh; jumps in coefficients, sharp exterior data,
and growing derivatives would have to be handled quantitatively.

A counterexample would require fixed λ,Λ,σ and a coherent sequence of actual
classical continuum solutions defeating **every** candidate positive exponent.
A declining finite-grid J, even a slowly declining one, does not do that.
Conversely failure of this local search to find a cascade does not establish
regularity. The concrete next numerical action, if needed, is a jointly refined
smooth-input run with several initial policy seeds and a fixed-grid MIP bound,
followed by analysis of any genuinely new time-dependent structure. Repeating
the sharp exterior step alone is presently a low-priority route.
