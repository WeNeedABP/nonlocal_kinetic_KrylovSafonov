# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 12:49:26 UTC, elapsed 06:24:06. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `45603ce976eb2b507ecd4c6f540eda4132ee1aa8`.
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

- **Classical problem.** The all-contrast near-order-two range remains the strongest unrestricted order range. KTV29 handles geometric exchange defects. PWH29 treats persistent signed-annular perturbations and DPC29 permits regular coefficient patches on a positive lower fraction of dyadic scales. DPC29 has a uniform centered frequency hypothesis, including an additive counting constant. ESR29 extends the proper-class source bound to an exponential norm on a fixed domain and consequently forces an interior response concentration in a genuine sharp family. [Tube theorem](research/2026-11-18-morning-continuation/notes/root_kinetic_tube_volume_exchange_defect_holder.md) · [Weak perturbations](research/2026-11-18-morning-continuation/notes/native_persistent_weak_hilbert_perturbations_holder.md) · [Patch theorem](research/2026-11-18-morning-continuation/notes/receiver_mean_frequency_kinetic_patches_classical_holder.md) · [Exponential-source theorem](research/2026-11-18-morning-continuation/notes/native_exponential_source_holder_and_response_concentration.md)
- **True ordinary and terminal phase.** MPD29 rules out positive upper dyadic pore frequency at almost every point of a true terminal carrier. TSF29 gives a two-resolution joint terminal estimate. SFD29 and LMC29 test a fixed deterministic scalar free-phase carrier through ordinary time, with a contrast-independent dimension threshold and a critical lower-content version. RIC29 uses independently continued histories and counts incidences at different physical slopes to obtain a quantitative power when the covering number permits it. [Terminal theorem](research/2026-11-18-morning-continuation/notes/root_true_terminal_phase_sets_have_zero_mean_porosity.md) · [Two resolutions](research/2026-11-18-morning-continuation/notes/root_two_resolution_true_phase_forecast_energy.md) · [Projection bound](research/2026-11-18-morning-continuation/notes/root_fixed_free_phase_packing_dimension_obstruction.md) · [Endpoint](research/2026-11-18-morning-continuation/notes/entropy_critical_lower_content_free_phase_carriers.md) · [Incidence estimate](research/2026-11-18-morning-continuation/notes/root_rotating_kinetic_incidence_and_ordinary_phase_dimension.md)
- **True first marks and sharp fields.** CRS29 and ICT29 give densities for the one-dimensional characteristic label and energy for the conditional timing. TMS29 couples two actual first marks on a common rounded clock. MST29 identifies the zero-lag secant limit at a transverse spatial crossing and a logarithmically divergent opposite-color mixed energy. A relative fractional bound on the material work, with index below one half, suffices in one dimension. [Characteristic labels](research/2026-11-18-morning-continuation/notes/reviewer_characteristic_record_sobolev_and_conditional_time_energy.md) · [Rounded times](research/2026-11-18-morning-continuation/notes/reviewer_transverse_true_marks_and_synchronized_phase.md) · [Secants](research/2026-11-18-morning-continuation/notes/geometry_transverse_secants_and_native_crossing_trace.md) · [Fractional criterion](research/2026-11-18-morning-continuation/notes/reviewer_fractional_material_trace_below_continuity_holder.md)
- **Next action.** Apply the uniform one-scale incidence bound to variable-radius Hausdorff covers. Test tube intersections for a stronger dimension and independently audit any improvement. On the direct PDE route test whether the squared jump at the true transverse crossing can be bounded from its ordinary sender budget, using the short-time marginal path barriers under arbitrary joint sampling. Coefficient patches and fractional material bounds have not been derived from the original row bounds. [Exact contact](research/2026-11-18-morning-continuation/notes/receiver_exact_contact_pair_short_window.md) · [Marginal barriers](research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md) · [Sampling calibration](research/2026-11-18-morning-continuation/notes/geometry_actual_curvature_work_sampling_calibration.md)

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
