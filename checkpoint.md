# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 11:33:00 UTC, elapsed 05:07:40. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `4b44141ccedc9688dfedbe063d229ef0528aa7bd`.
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

- **Velocity exchange.** XSW29 proves the target estimate for a new all-contrast class using only the departure-to-arrival coefficient difference, the exact critical-volume and scalar-strip estimates and a bounded reverse path entropy. The symmetric reference receives its own maximal and Hölder estimates, and the argument transfers endpoint overlap back to the true row. WRC29 gives the additive-reference predecessor. [Exchange result](research/2026-11-18-morning-continuation/notes/root_warmed_symmetric_reference_exchange_defects.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_warmed_symmetric_reference_exchange_defects.md) · [Predecessor](research/2026-11-18-morning-continuation/notes/root_warmed_reference_critical_exceptional_phase_volume.md)
- **Actual paths at zero lag.** ZLC29 gets integrated scalar forecast-blur overlap at zero lag after small rare-event removal, uniformly in every direction. Its common-postjump-velocity consequence in dimension one has a fixed finite mark rate. DGF29 proves a near-terminal concentration inequality for first high-future-cost entrances on the same compact senders. The resulting power law remains compatible with the finite native cost. [Crossings and receipts](research/2026-11-18-morning-continuation/notes/root_zero_lag_scalar_crossing_after_removal.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_zero_lag_scalar_crossing_after_removal.md) · [Weighted inequality](research/2026-11-18-morning-continuation/notes/root_first_high_cost_stops_on_compact_forecast_channel.md) · [Late cost](research/2026-11-18-morning-continuation/notes/first_entry_horizon_localization_and_persistence.md)
- **Entropy.** The soft native cardinality identity pays the true incoming physical flux. The log-cap gradient estimate is available for every order. A new all-channel Euler inequality bounds the remaining density loss by an explicit change across cap levels. Signed incoming production and its true conditioning are retained. Controlling that price on the cap boundary is open. [Physical identity](research/2026-11-18-morning-continuation/notes/receiver_soft_native_cardinality_physical_flux.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_receiver_soft_native_cardinality_physical_flux.md) · [Cap gradients](research/2026-11-18-morning-continuation/notes/native_critical_cap_gradient_all_orders.md) · [Euler and cap pressure](research/2026-11-18-morning-continuation/notes/native_uncounted_euler_generator_and_soft_cap_pressure.md)
- **Temporal and geometric calibrations.** The spatial occupation estimate under a Frostman time law has a strict supercritical regime at sufficiently small contrast. At the critical dimension an arbitrarily small contrast can make the projected sampled phase graph singular. These are laws for a prescribed singular horizon distribution. A separate delayed-frequency result distinguishes long causal lags from ballistic prediction at the critical lag. [Supercritical occupation](research/2026-11-18-morning-continuation/notes/geometry_frostman_time_actual_spatial_krylov.md) · [Critical example](research/2026-11-18-morning-continuation/notes/geometry_critical_frostman_time_terminal_phase_graph.md) · [Path-dependent frequencies](research/2026-11-18-morning-continuation/notes/geometry_delayed_path_adaptive_spatial_frequency_codes.md)

**Next executable action.** Test the actual Boolean cap-pressure identity against the coarse overlap and fine recognition exponents, including the four-count promotions and the true small-mark incoming production. On the direct path route seek a matching singular-rate contribution for scalar crossings or a stronger upper bound for the first future-cost entrance. The exact unrestricted implication still requires a uniform oscillation reduction, or a counterexample at one fixed tuple.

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
