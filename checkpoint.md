# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 12:09:47 UTC, elapsed 05:44:27. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `752b72ebad1b859c1ac65a57da75d06881abe478`.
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

- **Exchange-defect geometry.** KTV29 extends the all-contrast velocity-exchange theorem to tubes around individually varying closed phase sets, including fractal and curved sets of infinite total phase volume. The tube fraction in a kinetic radius-\(R\) ball at thickness \(b\) is bounded by \(C\Psi(b/R)\), with \(\int_0^1 u^{-1-\sigma}\Psi(u)\,du<\infty\). It uses genuine warm-up dispersion before the switch and a summable cube bound for the complete symmetric reference kernel. The reference-to-true path entropy and exit transfer are uniform. [Theorem](research/2026-11-18-morning-continuation/notes/root_kinetic_tube_volume_exchange_defect_holder.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_kinetic_tube_volume_exchange_defect_holder.md) · [Porous-set dispersion](research/2026-11-18-morning-continuation/notes/root_uniformly_porous_kinetic_phase_terminal_dispersion.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_uniformly_porous_kinetic_phase_terminal_dispersion.md) · [Classical interface](research/2026-11-18-morning-continuation/notes/root_warmed_symmetric_reference_exchange_defects.md)
- **Signed mark discrepancies.** WAD29 proves the classical conclusion under a signed bounded-Lipschitz annular discrepancy with a small time-averaged slope. HWD29 permits a phase-dependent Hilbert-factor reference and a summable signed perturbation with order-dependent prices. The corrected v2 spells out the representative used on actual senders. [Dyadic signed comparison](research/2026-11-18-morning-continuation/notes/native_signed_weak_annular_discrepancy_holder.md) · [Rough factor theorem](research/2026-11-18-morning-continuation/notes/native_hilbert_weak_annular_entropy_holder.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_entropy_hilbert_weak_annular_entropy_holder_v2.md)
- **Unrestricted necessary conditions.** VHC29 prices holes seen predictably on genuine terminal-success paths, with a total expected count at most a constant times the native failure probability. In dimension one, a true tagged record has a common Lebesgue component in its phase after forgetting the time inside a specified window. The bent record transfers this to free characteristics. The common-time version pays a power of the window width and forces a polynomial lower bound for both signs of localized curvature in a hypothetical sharp family. [Multiscale expectation](research/2026-11-18-morning-continuation/notes/root_actual_terminal_success_and_multiscale_visible_holes.md) · [Asynchronous records](research/2026-11-18-morning-continuation/notes/reviewer_scalar_resampling_exact_phase_asynchronous_marks.md) · [Characteristic work](research/2026-11-18-morning-continuation/notes/reviewer_characteristic_first_marks_and_localized_material_curvature.md) · [Synchronization](research/2026-11-18-morning-continuation/notes/reviewer_polynomial_window_phase_synchronization_and_curvature.md) · [Sampling obstruction](research/2026-11-18-morning-continuation/notes/geometry_actual_curvature_work_sampling_calibration.md)
- **Further results and scope.** MLO29 gives the dimension-one classical estimate under additional material-derivative bounds and obtains a critical Lorentz modulus. LVC29 constructs low-dimensional ordinary velocity carriers at one chosen finite high contrast, with no resulting classical irregular solution. The BQP29 Boolean cap pressure is equivalent at the fine boundary to independent thinning of genuine failures. MSE29 allows finite inverse-power native steering entropy; a sufficient physical cost window is available in MEW29. [Material derivative](research/2026-11-18-morning-continuation/notes/geometry_material_derivative_lorentz_critical_modulus.md) · [Carrier example](research/2026-11-18-morning-continuation/notes/geometry_low_dimension_ordinary_velocity_and_focal_carriers.md) · [Boolean law](research/2026-11-18-morning-continuation/notes/receiver_boolean_cap_pressure_and_reversed_yule.md) · [Marked steering](research/2026-11-18-morning-continuation/notes/receiver_native_inverse_power_marked_steering_entropy.md) · [Finite window](research/2026-11-18-morning-continuation/notes/receiver_coupled_fine_scales_finite_entropy_window.md)

**Next executable action.** Compare the complete native curvature budget with the common characteristic-record distribution at its actual physical time, and test if an affordable steered observation can force two-color contact on the rare successful paths. The unconditional fine phase loss, coefficient exchange defect, and ordinary sender sampling are distinct obligations. The general problem still requires a uniform oscillation reduction or one fixed-tuple counterexample.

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
