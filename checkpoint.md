# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** New fixed eight-hour window, 06:25:20 to
14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The
explicit eight-hour project budget governs the conflicting four-hour wording.
Last clock observation 2026-11-18 08:59:12 UTC, elapsed 2:33:52. Research is active at
this checkpoint. The deadline stays fixed over any resumption of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Base for this checkpoint is `8056e3cb3acea76c415eb142f7e730e56be95516`.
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

The [dated index](research/2026-11-18-morning-continuation/SOURCE_INDEX.md) links the frozen proofs and their scoped matching independent reviews. The unrestricted target remains open.

- **Classical theorem.** LDK29 proves the stated Euclidean estimate on the original domains under a fixed upper Lévy envelope and a small logarithmic mean angular deficit. Its constants also depend on the allowed finite radial excess M. The CB7 classical testing convention and the scale-invariant structural hypotheses appear in the proof and audit.
- **Occupation and obstruction.** SPK29 gives an actual projected occupation bound for all predictable even rows at small contrast, with strong spatial spacetime L² in d=1. HFP29 and HFL29 construct genuine higher-contrast rows defeating that specific power and L². They do not exhibit a violating classical solution.
- **Spatial transfer.** SFB29 supplies compact-path ball mass of order r^(d+σ−ε). FEF29 matches complete physical mark receivers at the same forecast. JOC29 pays the whole dyadic sum for low-cost senders. PFC29 forces a pathwise cost on compact pairs with probability 1−C exp(−z), and bounds the affinity of the conditioned spatial forecasts. The conditioning changes the row and can reduce the local mass.
- **Native entropy.** PBS29 keeps a positive mark production and gives quadratic contrast loss on a prior heat equation. TKH29 realizes it on a genuinely kinetic light-tailed observation with exact time-to-go differentiation. Original order-statistic receipts, correlated background choices, and the signed source comparison are explicitly priced. CHB29 records the cost of whole-path conditioning; its exact review status is in the index.

**Next executable action.** Use the true cumulative failure distribution and independent uncolored background paths to pay the intermediate receiving cost while retaining a positive coarse-to-fine entropy surplus. Test the complete comparison at small prior power with independently clocked copies. On the spatial route, obtain a positive local mass for the cost-conditioned forecasts in the same gate and on the same time interval as the fine bound. The fixed high-contrast focus precludes using the small-contrast spatial exponent as a universal shortcut.

Research remains active at this checkpoint. The local executor became unavailable during this run. New written proofs have been preserved directly as immutable Git objects against the verified branch tree. The fixed deadline is unchanged.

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
