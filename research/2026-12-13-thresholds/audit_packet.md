# Threshold review packet

The follow-up asks whether a universal exponent or one depending on
the ellipticity constants separates an interval of failure from
an interval of validity. The original target appears verbatim below
from launch_message.txt, Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`.

Review [thresholds.tex](proof/thresholds.tex), Git blob
`50b7746bb5cd83f07008a261c2822928fb35a93c`, SHA-256
`c77a47721861f4f1bcbdd7812cb7a62958b76284b9f3637e50c1dee098c2262a`.
The core proof, including its treatment of the varying order,
the large gaps for homogeneous equations and the critical contrast
test, is self-contained. The last section also uses three results
for the concrete ranges and exclusion of endpoint accumulation.

* [L](notes/uniform_zero.md), Git blob `e4df0045c02b4c87aa8b1fbf388376201ff881ff`,
  with the indicated KOC39 projection and BFO39 transfer.
* [U](notes/nearone_new.md), Git blob `90f7b7ecb58103aae9a898bfe5c0b9bb305315bc`,
  with the stated October manuscript and blowup results.
* [C](../2026-12-13-order-transition/proof/order_transition.tex), Git blob
  `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b`, Theorem 1.

Record the exact scope reviewed. Distinguish use of these identified
inputs as theorems from an independent reconstruction of their proofs.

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
