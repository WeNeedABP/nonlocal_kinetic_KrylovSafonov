# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** Fixed eight-hour window from 06:25:20 to 14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The explicitly renewed eight-hour budget governs the conflicting four-hour wording. Observed clock 2026-11-18 09:51:15 UTC, elapsed 03:25:55. Research is active at this checkpoint. The deadline stays fixed across resumptions of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `2139812a46aeb47be162d0a59dbbd36f191dec8e`.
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

- **Classical conclusions.** TLO29 and RMO29 prove the desired estimate for a time-dependent deterministic reference with a small logarithmic mean of two-sided oscillations and finite budget M. RMO29 permits independently moving active mark scales at every phase base. Its mollification and classical-test argument preserve the joint budget, both time directions and receiving tails. TWK29 establishes a distinct quadratic time-window condition. The proofs state their dependence on extra budgets. [Exact hypothesis and theorem](research/2026-11-18-morning-continuation/notes/root_state_dependent_active_mark_scales.md) · [Review](research/2026-11-18-morning-continuation/audits/audit_receiver_state_dependent_active_mark_scales.md) · [Time-window theorem](research/2026-11-18-morning-continuation/notes/geometry_temporal_quadratic_windows_krylov_and_holder.md)
- **Occupation.** SPK29 gives a positive power for projected occupation at small contrast, including strong spatial spacetime L² in dimension one. HFP29 and HFL29 exhibit genuine high-contrast focusing that invalidates the same bound. HCT29 excludes every contrast-independent positive projected-occupation power when σ≤1, choosing the tuple for each proposed power. No violating classical solution follows. [Sharp scope of the branching construction](research/2026-11-18-morning-continuation/notes/geometry_branching_physical_time_focal_occupation.md)
- **Conditioned spatial laws.** The strict positive forecast test EFO29 pays the directed conditional mark correction by relative entropy, and charges true stopping-time removals at their actual states. Integrating in the target spatial variable before physical time yields the lag factor (∫ τ^(−γ/σ)(u+τ)^(−γ) dτ). At u=0 the obtained factor is finite if γ(1+1/σ)<1. For all tuples the exponent supplied by SFB29 only satisfies γ<σ. One fixed path event must serve for every measurement time. JOC29, PFC29 and CHB29 retain the distinct marked, pathwise and conditioning costs. [Full proof and limitations](research/2026-11-18-morning-continuation/notes/root_entropy_robust_forecast_overlap.md)
- **Native entropy.** A light-tailed kinetic observer has a genuine horizon derivative. Independent ages isolate the physical slot and its full true receipt. A one-sided signed comparison prices a variable same-law reference floor and leaves an intermediate rare-coordinate receipt. ECD29 supplies an exact endpoint debit and Gaussian calibration for the sharp prior-heat scale. [Observer](research/2026-11-18-morning-continuation/notes/native_tempered_kinetic_horizon.md) · [Faces](research/2026-11-18-morning-continuation/notes/native_independent_ages_and_true_faces.md) · [Calibration](research/2026-11-18-morning-continuation/notes/geometry_terminal_conditioning_debit_and_sharp_prior_heat_scale.md) · [Signed comparison](research/2026-11-18-morning-continuation/notes/receiver_one_sided_conservative_signed_clock.md)

**Next executable action.** Seek a lower overlap on the same stopped or conditioned histories in both phase coordinates, or obtain a zero-lag time-integrated spatial estimate with an admissible entropy debit. Check whether an averaged family of nondegenerate observations can retain hard separation in the original experiment. Independently, compare the rare-coordinate receiving term against the coarse signal using the independent time horizons. The unrestricted class still requires uniform oscillation decay, or a classical counterexample at one fixed tuple. The local command executor became unavailable mid-run. Written proofs and audits since then are checked as immutable Git objects against the complete branch tree.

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
