# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 13:36:00 UTC, elapsed 07:10:40. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `ab2696e6ea7b8c5aa4de59ed62710e3e7ac71099`.
  Publication records and externally verified head are reported separately.
- Authority `launch_message.txt`, blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`.
  The full marked block below agrees byte-for-byte with
  `docs/research/TARGET.md` and the previous checkpoint.
- For every fixed tuple, find an exponent and constant valid for every
  admissible kernel and bounded classical solution. A disproof must defeat
  every positive exponent and finite constant at one fixed tuple.
  Preserve the Euclidean metric, paired PV, full receiving tails, actual
  classical hypotheses, true exits, laws, observation times and order of limits.

## Results, open boundaries and next action

The [dated source index](research/2026-11-18-morning-continuation/SOURCE_INDEX.md) gives the exact proof and corresponding review versions.

- **Exact original hypotheses at small orders.** ASH29 proves the original Euclidean Hölder estimate in every dimension for \(\sigma\le c_d(\lambda/\Lambda)^2\), with exponent \(c'_d(\lambda/\Lambda)^2\sigma/(1+\sigma)\). LSH29 proves a range and exponent linear in \(\lambda/\Lambda\) in dimension one. Independent checks cover the original source and exterior tails, fixed-exponent sharp blowup, separate stopped costs and the order dependence. [Full proof](research/2026-11-18-morning-continuation/notes/root_all_dimension_small_order_original_holder.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_all_dimension_small_order_original_holder.md) · [One-dimensional proof](research/2026-11-18-morning-continuation/notes/native_one_dimensional_small_order_holder.md) · [Quantitative scalar exponent](research/2026-11-18-morning-continuation/notes/root_quantitative_low_order_and_partial_spatial_regularity.md)
- **The full interception argument.** A first true tag produces smooth full-dimensional velocities with a common initial time distribution. For small \(\sigma\), \(|x|^{-(d-1/2)}\) is superharmonic for every original frozen row. Thus the actual future spatial potential stays uniformly bounded on the scale of its free flight. A full-vector shell average in Fourier space gives large overlap of the second-tag *entire spatial intercept*, with exactly matched postvelocity. Summing disjoint first and second records yields mass \(\gtrsim_d(\lambda/\Lambda)^2\) at an exponentially short clock lag. The proof compares two own-stop budgets without a coadapted joining. [Preparation](research/2026-11-18-morning-continuation/notes/native_riesz_forecast_contraction_broad_first_cohorts.md) · [Common sublaw and contradiction](research/2026-11-18-morning-continuation/notes/root_all_dimension_small_order_original_holder.md) · [Marginal upper budgets](research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md)
- **Other results.** DPC29, KTV29 and XLP29 give all-order proper coefficient classes. KFR29 proves a Hausdorff lower bound for the true scalar free phase with ordinary time integrated out. FHP29 bounds the exceptional external horizons. Actual one-dimensional transverse crossings force large jump work under the crossing law. [Regular patches](research/2026-11-18-morning-continuation/notes/receiver_mean_frequency_kinetic_patches_classical_holder.md) · [Exchange defects](research/2026-11-18-morning-continuation/notes/root_kinetic_tube_volume_exchange_defect_holder.md) · [Furstenberg estimate](research/2026-11-18-morning-continuation/notes/root_discretized_furstenberg_true_kinetic_phase_dimension.md) · [Singular horizons](research/2026-11-18-morning-continuation/notes/reviewer_frostman_external_horizon_projection_densities.md) · [True crossing trace](research/2026-11-18-morning-continuation/notes/geometry_transverse_secants_and_native_crossing_trace.md)
- **Next executable comparison.** At an intermediate order, start from the two marked cohorts sharing the full label \((X_t-tV_t,V_t)\). Compare their true continuations at a common physical clock and test for a positive common measure, including the original future marks. Alternatively replace the superharmonic Riesz bound by an ordinary-time energy estimate and quantify the remaining sharp-clock lower gain. Neither consequence currently follows for arbitrary contrast and order. [Exact use of small order](research/2026-11-18-morning-continuation/notes/root_all_dimension_small_order_original_holder.md) · [Sampling obstruction](research/2026-11-18-morning-continuation/notes/geometry_actual_curvature_work_sampling_calibration.md) · [Open obligations](docs/research/OPEN_PROBLEMS.md)

## Exact target (verbatim)

<TARGET_PROBLEM_BEGIN>

```latex
Fix $d\geq 1$, $s\in(0,1)$, and $0<\lambda\leq\Lambda$.
Write $B_r=\{z\in\mathbb{R}^d:|z|<r\}$ and set
\[
&#x20;   D=[0,1]\times B_1\times\mathbb{R}^d,
&#x20;   \qquad
&#x20;   Q=(0,1]\times B_1\times B_1.
\]
Let $K(t,x,v,v')\geq 0$ be a measurable kernel satisfying
\[
&#x20;   K(t,x,v,v+w)=K(t,x,v,v-w)
\]
for every $(t,x,v)\in Q$ and $w\in\mathbb{R}^d\setminus\{0\}$,
together with the ellipticity bounds
\[
&#x20;   \lambda |v'-v|^{-d-2s}
&#x20;   \leq K(t,x,v,v')
&#x20;   \leq \Lambda |v'-v|^{-d-2s}
\]
for every $(t,x,v)\in Q$ and $v'\neq v$.
No continuity or small-oscillation assumption is imposed on the
dependence of the kernel on $(t,x,v)$.

Suppose that $f:D\to\mathbb{R}$ is bounded and is a classical solution of
\[
&#x20;   \partial_t f(t,x,v)+v\cdot\nabla_x f(t,x,v)
&#x20;   =
&#x20;   \operatorname{P.V.}\!\int_{\mathbb{R}^d}
&#x20;   \bigl(f(t,x,v')-f(t,x,v)\bigr)
&#x20;   K(t,x,v,v')\,\mathrm{d}v'
&#x20;   +h(t,x,v)
&#x20;   \qquad\text{in }Q,
\]
where $h\in L^\infty(Q)$ and the principal value is taken at $v'=v$.

Do there exist constants $\alpha\in(0,1)$ and $C<\infty$,
depending only on $d,s,\lambda,\Lambda$, such that every such solution
satisfies
\[
&#x20;   \|f\|_{C^\alpha((1/2,1)\times B_{1/2}\times B_{1/2})}
&#x20;   \leq C\left(
&#x20;       \|f\|_{L^\infty(D)}
&#x20;       +\|h\|_{L^\infty(Q)}
&#x20;   \right)?
\]
Establish or refute this estimate uniformly over all kernels satisfying
the stated hypotheses.
```

<TARGET_PROBLEM_END>
