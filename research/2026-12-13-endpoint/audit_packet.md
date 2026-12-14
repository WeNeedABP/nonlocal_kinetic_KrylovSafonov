# Audit packet — positive results at large order

The question asks for a complete characterization and specifically
whether the available ellipticity ratios exhaust the full interval
as s approaches one. The original target is reproduced verbatim below.

Three results in this folder concern that original theorem.

* [All finite ratios](proof/endpoint.tex) Git blob
  `7653f4d78b71301fa61f129ef9e7995975aae11b`, SHA-256
  `d84338348f51b3b50508e6f995c76b42075b616a5df5261438c65641af5efdb5`.
  The sufficient interval depends on dimension alone.
* [Improved numerical criterion](proof/gramian.md) Git blob
  `e91fca66b978161241e1228f316e9fe748ff0010`.
  The theorem here is ratio dependent. See the [arithmetic checks](code/verify_gramian.py) and [output](code/verify_gramian.txt).

* [Simpler band and intersection](proof/clean.tex), Git blob
  `bbeb810afcb5e6a205396a8e1dd3957e99e4cb19`, uses the preceding
  moving covariance argument through (9) with a variable parameter.
  [Rational certificate](code/verify_clean.py), blob
  `ae5a11707b1343b066a413da3bead0870f6b01ce` and [output](code/verify_clean.txt).
  [P](../2026-12-13-explicit/proof/pairing.tex) is the first branch.

Read [O](../2026-12-13-characterization/proof/overlap.tex),
Theorem 1, Git blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`,
and the [directional paper](../2026-12-13-explicit/proof/directional.tex)
Git blob `7cd2df06801c74e9c5bf5323f1379fde931e310d`, especially §§6–7.
The critical-ratio convention comes from
[T](../2026-12-13-thresholds/proof/thresholds.tex)
Git blob `50b7746bb5cd83f07008a261c2822928fb35a93c`.
The problem is from [launch_message.txt](../../launch_message.txt),
Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`.
Encoded spaces in the transcription are ordinary spaces.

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
