# Audit packet for continuity in the parameters

Read [proof/continuity.tex](proof/continuity.tex) blob
`2175f5221913269de70158743e090994b8f50626`, SHA-256
`d3f1aa3921f3093ef08943c4b67291d3113dc1175e389110cf9c4eb8ef1bbd59`,
also rendered as [PDF](proof/continuity.pdf).
Theorem 1 including the quantitative comparisons and locally uniform
estimate is in scope. The dependencies [L], [S], [O] and [T] and the
original target follow. Here [L] denotes the scale inequality.

## Scale inequality [L]

Read [proof/scales.tex](proof/scales.tex) blob
`cd13e60cd4953a58d0057ed8f2c594f94790869d`, SHA-256
`994538af12cffa6d405b12c5b4c79cec14c9507fc47fca82a283fce30aea09c9`,
also rendered as [PDF](proof/scales.pdf).
Theorem 1 and all supporting estimates including the displayed constants
are in scope. The dependencies [S] and [O] and the original target follow.

## Spatial-start theorem [S]

Read [proof/spatial.tex](proof/spatial.tex) blob
`4f6464c03da8a5a95592284cbe7a1e3478bbe28e`, SHA-256
`f3f73a61f46a5046e284088f33672bd926c14f4ea945423a7c4d22bb1556e18b`,
also rendered as [PDF](proof/spatial.pdf).
The entire statement of Theorem 1 and its proof are in scope.
Its only project dependency is [O], identified below. No numerical inputs.

## Companion manuscript [O]

The candidate is [proof/overlap.tex](proof/overlap.tex), Git blob
`bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`, SHA-256
`eb48bfbf1ebc78a008befe467ed94eaffb3d4ab9dd1fb7626cf21820014ee6b9`.
The [nine-page PDF](proof/overlap.pdf) is a rendering of this source.

Review all of Theorem 1 under the classical convention stated in §1,
including quantitative constants, approximation by binary rules,
the localization, the exponent and endpoint assertions and the
consequences of badness. The argument uses ordinary measure theory,
the compensated Poisson jump formula and elementary martingale
bounds. No numerical certificates are inputs. No earlier result is
needed for Theorem 1. The remark on membership of the finite
critical ratio uses openness from
[the order-threshold paper](../2026-12-13-thresholds/proof/thresholds.tex),
Git blob `50b7746bb5cd83f07008a261c2822928fb35a93c`.

## Problem

The current question asks to characterize the parameter tuples of
the exact problem below, including the role of order and ellipticity.
The text is preserved from [launch_message.txt](../../launch_message.txt),
Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. The encoded
spaces in the display lines are ordinary spaces.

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
