# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 13:11:21 UTC, elapsed 06:46:01. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `07d508596fb3a5e4e6a43ff54d7158b61e241606`.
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

- **New unrestricted coefficient regime.** In \(d=1\), for \(0<\sigma=2s<c\lambda/\Lambda\), the answer to the original problem is affirmative. Original first-mark receipts with the same free-line intercept and remote velocity \(v'\) have physical-time separation \(O(1/|v'|)\). Their integrated sharp-profile deficit gains a factor \(1/\sigma\) over the marginal cost. Both the stopping-time construction and the small-order constants have independent checks. The refined fixed exponent is \(c_1(\lambda/\Lambda)\sigma/(1+\sigma)\) after decreasing universal constants. [Core proof](research/2026-11-18-morning-continuation/notes/native_one_dimensional_small_order_holder.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_entropy_one_dimensional_small_order_holder.md) · [Ratio normalization and fixed-exponent proof](research/2026-11-18-morning-continuation/notes/root_quantitative_low_order_and_partial_spatial_regularity.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_entropy_quantitative_low_order_and_partial_spatial_regularity.md)
- **Several velocity dimensions.** A collapse of all but one spatial direction in a failure profile is impossible for \(\sigma<c_d\lambda/\Lambda\). In particular any positive given Hölder seminorm in the transverse spatial variables gives a full estimate, with that norm paid and all velocity variables retained. Without the transverse bound, a scalar intercept does not locate the full receiver. The previous near-local and small-contrast results, the exchange-tube theorem, and the positive-frequency patch theorem retain their exact hypotheses. [Higher-dimensional theorem](research/2026-11-18-morning-continuation/notes/root_quantitative_low_order_and_partial_spatial_regularity.md) · [Tubes](research/2026-11-18-morning-continuation/notes/root_kinetic_tube_volume_exchange_defect_holder.md) · [Patches](research/2026-11-18-morning-continuation/notes/receiver_mean_frequency_kinetic_patches_classical_holder.md)
- **True phase occupations.** The two-resolution terminal estimate, zero mean porosity, and rotating short-leg incidences concern the actual row. KHD29 establishes a Hausdorff lower dimension via intersecting tubes. KFR29 improves it to at least \(\max\{\beta,\sigma(1+3\beta)/(2(1+\sigma))\}\) with \(\beta>(\sigma-1)_+\). At the indicated high orders the dimension exceeds one at every contrast, yielding forecast densities at almost every external horizon. Positive measure at the physical diagonal does not follow. [Terminal holes](research/2026-11-18-morning-continuation/notes/root_true_terminal_phase_sets_have_zero_mean_porosity.md) · [Real conditional pair](research/2026-11-18-morning-continuation/notes/root_rotating_kinetic_incidence_and_ordinary_phase_dimension.md) · [Hausdorff theorem](research/2026-11-18-morning-continuation/notes/root_hausdorff_kinetic_phase_dimension_and_forecast_densities.md) · [Furstenberg upgrade](research/2026-11-18-morning-continuation/notes/root_discretized_furstenberg_true_kinetic_phase_dimension.md) · [Exceptional horizons](research/2026-11-18-morning-continuation/notes/reviewer_frostman_external_horizon_projection_densities.md)
- **Next action.** Try two successive genuine marked velocities to remove a second spatial intercept, retaining the full residual histories. Test whether the original scalar proof can be iterated or its far-mark generator cost lowered at intermediate orders. At true transverse crossings, test a bound on jump work under the crossing law in terms of the original ordinary-time budget. No example meeting the target's counterexample quantifiers has been obtained. [Marginal slacks](research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md) · [Crossing trace](research/2026-11-18-morning-continuation/notes/geometry_transverse_secants_and_native_crossing_trace.md) · [Scalar time apertures](research/2026-11-18-morning-continuation/notes/receiver_remote_characteristic_mark_time_apertures.md)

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
