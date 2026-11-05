# Exact target and scope

**Status: OPEN_TARGET.** The source of authority is the marked mathematical block in [launch_message.txt](../../launch_message.txt), Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. The block below is copied byte-for-byte, including its original formatting. Historical execution instructions outside that block are not part of the mathematical assumptions or this organization task.

## Contract in readable form

The goal is a **uniform Euclidean interior Hölder estimate** for bounded classical solutions of the kinetic Kolmogorov equation, with a bounded source and a measurable nonlocal diffusion kernel. Fix \(d\geq1\), \(0<s<1\), and \(0<\lambda\leq\Lambda\). The kernel is even in the increment at its own source and comparable above and below to \(|w|^{-d-2s}\).

The domain is \(D=[0,1]\times B_1\times\mathbb R^d\); the equation is imposed on \(Q=(0,1]\times B_1\times B_1\). The estimate is on \((1/2,1)\times B_{1/2}\times B_{1/2}\), with the global-in-velocity sup norm on \(D\) and the source sup norm on \(Q\) on the right.

The target permits arbitrary measurable dependence on \((t,x,v)\). **Increment evenness does not imply source–receiver symmetry.** No continuity, small contrast, factorization, near-local order, special density, moment, or solution-symmetry premise may be added to the unrestricted conclusion.

## Quantifiers and completion

- **A proof:** for each fixed \((d,s,\lambda,\Lambda)\), produce some \(\alpha\in(0,1)\) and finite \(C\), depending only on that tuple, that work for every admissible kernel and bounded classical solution.
- **A refutation:** find one fixed tuple such that, for every positive exponent in the target range and every finite constant, an admissible example violates the estimate. Failure of one exponent or a contrast-dependent exponent ceiling is insufficient.
- **A restricted theorem:** retain its additional hypothesis and every additional constant dependence. These theorems are cataloged in [RESULTS.md](RESULTS.md).
- **A method obstruction:** identify the precise lemma or mechanism contradicted. A singular stochastic law, terminal-density example, or failed coupling ansatz need not satisfy the classical target.

Many notes use \(\sigma=2s\). Symbols such as \(\alpha\) may also denote a sharp-family small parameter locally; read definitions before transferring an estimate.

## Verbatim marked target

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
