# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 10:36:48 UTC, elapsed 04:11:28. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `98711a146b3cae70674f3d9be381cc284f117254`.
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

- **Classical estimate under a phase-volume bound.** WRC29 uses the true row throughout the first half of a comparison. Each velocity or oblique scalar projection then has a positive concentration exponent. Switching only the second half to an additive reference gives a bounded reverse relative entropy even if the action from the original deterministic anchor is infinite. The uniform endpoint comparison proves the exact interior conclusion under critical kinetic-volume or scalar-width conditions at each mark. [Complete hypotheses and proof](research/2026-11-18-morning-continuation/notes/root_warmed_reference_critical_exceptional_phase_volume.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_warmed_reference_critical_exceptional_phase_volume.md)
- **Further classes.** RMO29 allows phase-dependent exceptional mark radii and a two-sided time-and-mark budget. TWK29 and RKT29 give different controls averaged over time. CSP29 and RSP29 allow solutions depending on time and space through a curved scalar phase, including a time-monotone phase with merely measurable spatial gradient under the given temporal conditions. Each theorem states its additional dependence. [Mark budgets](research/2026-11-18-morning-continuation/notes/root_state_dependent_active_mark_scales.md) · [Interval action](research/2026-11-18-morning-continuation/notes/native_prescribed_time_kl_and_interval_contrast.md) · [Curved phases](research/2026-11-18-morning-continuation/notes/geometry_critical_curved_scalar_phase_holder.md) · [Time-monotone phases](research/2026-11-18-morning-continuation/notes/geometry_spatially_rough_monotone_time_phases_holder.md)
- **Full-contrast quantitative consequences.** EFO29 controls positive-lag forecast overlap under one fixed whole-path conditioning or actual removal. DGF29 retains compact paths without paying an entire compact-exit probability, uses top-hat balls, and identifies the Doob threshold that makes the very same senders eligible for JOC29. If \(T-t\sim h\), the first crossing has probability at least \(c h^{\gamma(1+1/\sigma)}\). Its sharper weighted form localizes the remaining possible charge. FPL29 tests the residual diagonal concentration. [Proof and exact weighted inequality](research/2026-11-18-morning-continuation/notes/root_first_high_cost_stops_on_compact_forecast_channel.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_first_high_cost_stops_on_compact_forecast_channel.md) · [Concentration and persistence](research/2026-11-18-morning-continuation/notes/first_entry_horizon_localization_and_persistence.md)
- **Calibrations and other routes.** HCT29 precludes any contrast-independent positive projected occupation power for \(\sigma\le1\); its tuple can depend on the proposed power. SCM29 gives a sharp scalar occupation bound for \(\sigma>1\) on its specified fronts. Neither is a counterexample to the target. A signed logarithmic entropy current retains the true rare receipt. ULC29 applies the earlier layer-cake principle to the mismatched uncolored reference at finite total cost, and MHR29 bounds recent failures on a positive-measure set of horizons. The intermediate source still has to be paid on its actual histories. [Branching law](research/2026-11-18-morning-continuation/notes/geometry_branching_physical_time_focal_occupation.md) · [Scalar occupation](research/2026-11-18-morning-continuation/notes/geometry_sharp_high_order_scalar_front_occupation.md) · [Logarithmic current](research/2026-11-18-morning-continuation/notes/receiver_integrated_native_overlap_and_uncolored_log_current.md) · [Failure times](research/2026-11-18-morning-continuation/notes/receiver_maximal_horizon_and_delayed_source.md)

**Next executable action.** Test whether the actual stopped paths supply a better upper bound on the weighted first high-cost entrance close to the terminal horizon, or whether the retained physical posterior jump production forces a positive all-contrast comparison despite the true rare receiver. On the coefficient side, test which effective mark variations can be paid on the warmed path while keeping the correct classical generator. The unrestricted class still needs uniform oscillation decay or a counterexample at one fixed tuple. The local executor recovered during this run; the checkout has been reconciled with the preceding verified main commit and preserves the same immutable proof files.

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
