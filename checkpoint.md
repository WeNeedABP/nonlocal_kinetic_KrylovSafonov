# Research checkpoint, 18 November 2026

**Target v1 remains unresolved.** New fixed eight-hour window, 06:25:20 to
14:25:20 UTC on 18 November (07:25:20 to 15:25:20 Europe/Zurich). The
explicit eight-hour project budget governs the conflicting four-hour wording.
Last clock observation 2026-11-18 07:48:46 UTC, elapsed 1:23:26. Research is active at
this checkpoint. The deadline stays fixed over any resumption of this run.

## Repository and exact contract

- `lukasniebel/nonlocal_kinetic_KrylovSafonov` is the sole connected match
  and is named by its original launch. Branch `main`, upstream `origin/main`.
  Ordinary commits and non-force pushes of task-owned changes are authorized.
- Starting head `80892999d77bab892ae27066df7dc2370a22041e`, complete tree `d963ca63197595b31bc0788126fd150c4d2cf84d`,
  8,012 initial leaves. The fresh sparse checkout verified the exact commit,
  every tree object and its initially clean index. Prior versions of the
  [checkpoint and overview](research/2026-11-18-morning-continuation/inherited/) retain their original bytes.
- Last synchronized parent at this writing is `f46eaae68568de5550e7a166b7393afb856f5dd5`.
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

The [dated index](research/2026-11-18-morning-continuation/SOURCE_INDEX.md) links exact proofs and independent
reviews where completed. Separate research workers developed the spatial,
original-bit entropy and true-receiver estimates. All verdicts are written
mathematical reviews. The previous investigations remain preserved.

- SFB29 gives a lower spatial ball exponent strictly below `d+σ`, even
  on a fixed compact velocity path. Its integrated blurred common mass is
  at least `c r^(σ−ε)`. It does not give exact terminal phase equality.
- NPR29 gives an all-prior signed Rényi comparison; OPS29 proves the
  dimension-independent weak `1+σ` score and a sublinear positive-entropy
  copy clock. These estimates retain the full actual row. No small signed
  integrated covariance has been established.
- BAC29 and RER29 isolate true level and marked receiver contributions.
  A conditional marked hazard alone cannot pay the finite entropy decrement.
  NST29 considers the changing alive population in the same stopped row.
- UPC29 controls all Gaussian source heights with uniform power-dependent
  coefficients. Its absolute low-source term is exponentially small before
  propagation. FLC28 still needs smallness after its integrating factor.
- FEF29 matches true ordinary-time receivers exactly in forecast coordinates.
  JOC29 uses the original PCL future-cost potential to bound the full dyadic
  sum of the restricted matched overlaps by its actual jump bracket. Ordinary
  time, the two label conditionals and the restriction to cheap senders are
  explicit. FPH29 rules out a uniform flat-volume lower bound at every
  specified Cauchy focus, even on a single fixed actual row.

**Next executable action.** Control the high-future-cost fraction of the
FEF29 matched mass, or supply SFB29-like lower mass on JOC29's precise cheap
subpopulations, so that its summable upper bound tests the same pair.
On the Gaussian route test the signed low-source
term in UPC29 against the remaining high-source reserve using the same
time-dependent covariance. Discarding the time faces, changing the
population, or recording only an unweighted small error cannot close either route.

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
