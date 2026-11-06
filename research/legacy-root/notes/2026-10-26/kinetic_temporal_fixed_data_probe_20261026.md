# Fixed smooth data: time-dependent versus time-independent kernel search

Date: 26 October 2026. This computational block ended at the observed clock
11:52:35Z. It is an exploratory finite-grid follow-up to
`kinetic_spacetime_probe_20261026.md`, not a continuum proof or counterexample.

**Outcome.** With every datum fixed to the same smooth physical function,
optimized kernels amplify a late adjacent spatial increment. The amplification
increases on the tested joint refinements, but the increment itself decreases.
Allowing time-dependent kernels gives only a small improvement over locally
optimized time-independent kernels. No new cascade or non-Hölder mechanism
appears in these runs. Local optimization is an essential qualification.

## TNP1. Exact scope and optimization

Use the same h=0 finite Pucci stencil, implicit time stepping, upwind transport,
velocity quadrature and [0,1] bounds as the earlier note. Here **all** initial
values, all positive-time spatial boundary values, all velocity-exterior values,
and the far-velocity reservoir are prescribed by

\[
 g(x)=\frac{1+\tanh(4x)}2. \tag{TNP1.1}
\]

This is exactly the same physical function on every grid: its center is zero,
its width is 1/4, and neither depends on the mesh. Only the coefficient policy
is optimized. The target remains `f(.75,Δx,0)−f(.75,0,0)`; the attained state is
explicitly continued to t=1 with constant coefficient λ and frozen boundary
values. The source is zero throughout this finite evolution.

The script `kinetic_spacetime_temporal_policy_20261026.py` imports the original
model without modifying it. For a kernel constrained to be independent of t,
sum the fixed-policy adjoint derivative `p[n,i,j] w_a D_a[n,i,j]` over n before
choosing a bang-bang update. The full time-dependent candidate then starts from
that optimized static policy and allows each time row to change independently.
Every accepted step improves the same objective; no global optimum is claimed.
“Static kernel” here means coefficient independence of t, **not a stationary
solution**. Both candidate solutions evolve through the full time grid.

The main family has λ=1/4, σ=1, m=3,4,5,6,

\[
 \Delta x=1/m^2,\qquad\Delta v=1/m,\qquad\Delta t=1/(4m).
\]

The two fixed contrasts are Λ=1 and Λ=4. All table entries use initial policy
λ. A second random initial policy was also run at m=5 for each contrast.

## TNP2. Actual results

| m | initial J | Λ=1 static J | Λ=1 dynamic J | dynamic/initial | Λ=4 static J | Λ=4 dynamic J | dynamic/initial |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | .208660825 | .271015393 | .271098785 | 1.2992 | .400671067 | .401014023 | 1.9218 |
| 4 | .122459331 | .192273512 | .192449942 | 1.5715 | .334886644 | .336704797 | 2.7495 |
| 5 | .079324252 | .145428986 | .146257572 | 1.8438 | .289891001 | .291023243 | 3.6688 |
| 6 | .055328055 | .115282720 | .116639787 | 2.1081 | .256113590 | .257368760 | 4.6517 |

At m=6, time dependence increases the objective by .001357067 for Λ=1 and
.001255170 for Λ=4. Respectively 5.39% and 20.86% of coefficient entries vary
over time, but those counts include states with little influence on the chosen
observation. They do not measure a new cascade. The two m=5 seed-one runs
converged to the **same dynamic objectives** as seed zero, while their static
objectives differed slightly. This is a useful local reproducibility check,
not a global-search guarantee.

The selected-kernel and Pucci residuals are below 4×10⁻¹³ throughout the main
table. Bounds hold up to ordinary roundoff. Independent audit
`kinetic_temporal_policy_audit_20261026.md` reports **NO_GAP_FOUND** for the source
algebra and the frozen m=6, Λ=4 static/dynamic arrays. Its separate checker verifies
all fixed data against (TNP1.1), exact time independence of the static policy,
the stated objectives and amplifications, the original finite equation, and
the actual t=.75→1 continuation. This is floating-point validation only.

A coarse m=2 full time-dependent MILP was attempted for 45 seconds with a
requested 1% gap. It retained the feasible policy value .4248478153, but its
floating-point dual upper bound was .9178836210, a 116.05% relative gap. It
terminated at the time limit. This is **not** a useful global comparison, and
the requested tolerance was not met. The full solver log is retained. The
earlier narrow coarse MILP bound for free controls cannot be imported into
this different fixed-data problem.

The main comparison figure is `kinetic_temporal_fixed_comparison_20261026.png`,
reproducible with `kinetic_temporal_comparison_plot_20261026.py`. It plots the
actual increments and amplification without fitting a Hölder exponent. The
finest high-contrast profile/control panels are
`kinetic_temporal_fixed_m6_c16_20261026_dynamic_panels.png`.

## TNP3. Artifact manifest and reproduction

The preferred main prefixes are
`kinetic_temporal_fixed_m{3,4,5,6}_c{4,16}_20261026_{static,dynamic}`.
Every prefix has a JSON report and NPZ arrays including its actual policy,
canonical realizing kernel, prescribed controls, and continuation. Each JSON
records the imported model's SHA1 and its complete numerical configuration.
The seed checks are
`kinetic_temporal_fixed_m5_c{4,16}_seed1_20261026_{static,dynamic}`.
The coarse MIP prefix is `kinetic_temporal_fixed_m2_c4_20261026_milp`, with JSON,
NPZ and log, alongside its static/dynamic warm-start records.

The earlier `kinetic_temporal_smooth_*` prefixes are preliminary runs whose
smooth profile was centered at Δx/2. They have uniformly fixed width, but their
physical centers vary with mesh. They are preserved, explicitly superseded by
the exactly fixed-center `kinetic_temporal_fixed_*` family, and are not the
source of the table above.

Example exact reproduction:

```sh
python kinetic_spacetime_temporal_policy_20261026.py --nx 73 --vm 6 --nt 18 --upper 4 --output rerun_fixed_m6_c16
python kinetic_spacetime_temporal_policy_20261026.py --nx 51 --vm 5 --nt 15 --upper 4 --seed 1 --output rerun_fixed_m5_c16_seed1
python kinetic_spacetime_temporal_policy_20261026.py --nx 9 --vm 2 --nt 6 --milp-seconds 45 --mip-gap .01 --output rerun_fixed_m2_c4
```

No run from this block remains active. The previous note's continuum caveats
remain in force: a finite velocity stencil is not the full stable kernel, the
optimized arrays have no uniform classical consistency proof, and finite
refinement data cannot refute every positive Hölder exponent. Increasing
amplification of a smooth initial gradient is compatible with a positive
Hölder modulus. The near agreement of these two local searches does not prove
that time-dependent controls can never do better. Another numerical block is
worthwhile only if it tests a specific new multiscale/time-switching mechanism
or substantially strengthens the global bound; merely repeating these front
profiles is presently low priority.
