# Audit packet for explicit regions

The current follow-up asks for simpler, stronger parameter criteria for
the problem below. Check the full sufficient conditions. Each has its
own proof and either can be assessed independently.

* [Covariance paper](proof/covariance.tex) Git blob
  `ad71c79f6a7d9f51d3033fca6318699820d52a4b`, SHA256
  `9b6b095c90af9c6922182cac02582eb91f85ec3bd200b268c0ef41b660608f24`.
  Includes the contact, uniformity over all Gaussian shapes, numerical
  inequality, projection and positivity. Uses the short exact
  [coefficient computation](code/verify_scalar.py), Git blob
  `b3478e5676c26365263159f274f1f972017784e3`.
  Run with Python 3 from this directory and compare [output](code/scalar_result.txt).
* [Directional entropy theorem](proof/directional.tex), Git blob
  `7cd2df06801c74e9c5bf5323f1379fde931e310d`, SHA256
  `77bd746559f66e5c4a4f5893d9eca9ac758e3111936e4b83a803bd8b62dd4948`.
  The statement and constants in this version apply to the improved
  near-one interval. It is self-contained apart from [O].
* [Earlier upper band](proof/large_order.md) Git blob
  `777ff384fc4d4368b3be7ab49a45531af9143571`. This covers the upper
  band by an independent sufficient condition.

Both use the implication from positive recorded time-position overlap
to the original estimate in [O](../2026-12-13-characterization/proof/overlap.tex),
Theorem 1, Git blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`.
The openness remark uses [T](../2026-12-13-thresholds/proof/thresholds.tex),
Theorem 1, Git blob `50b7746bb5cd83f07008a261c2822928fb35a93c`.
The original problem is from [launch_message.txt](../../launch_message.txt),
Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. The encoded
spaces in this exact transcription are ordinary spaces.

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
