# Audit packet · entropy

The question concerns further progress on the critical ratio and
the full range of orders. The original target is reproduced verbatim
below from [launch_message.txt](../../launch_message.txt),
Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`. Encoded spaces
are ordinary spaces. The theorem is a sufficient condition.

* [Entropy bound](proof/entropy.tex), Git blob
  `fa03b0f9115f0c6a63604576085725bd1b5ca2c6`, SHA-256
  `9793046839ad92382a0bfb904d0259548c04e9932eb6e36f1e68ab3509eabc80`.
  [Earlier adaptive partition argument](../2026-12-13-endpoint/proof/endpoint.tex)
  Git blob `7653f4d78b71301fa61f129ef9e7995975aae11b`.

* [Unequal Gaussian factors](proof/newlower.md), Git blob
  `3d63269fce39d039c90091dcdf7895098827e1b3`, with
  [certificate](code/newlower.py), blob
  `13a8ed430e44bd122447b6c9d726d2bec70b776c`, and [output](code/newlower.txt).
  Its source references [C] and [P] mean
  [covariance](../2026-12-13-explicit/proof/covariance.tex) and
  [pairing](../2026-12-13-explicit/proof/pairing.tex).

* [The ratio two](proof/angular.tex), Git blob
  `6d688b91de4473423c3cf0d5f9c464cb9b2c4a36`, uses [U] = newlower.md
  above. [Harmonic certificate](code/rotation.py), Git blob
  `bc16eece4eaa09d71dd1338fc08ea952a580a1e5`, [output](code/rotation.txt).
  [Split integral certificate](code/split.py), Git blob
  `6a6a6936e9d438197335653d3f0470396ccbe750`, [output](code/split.txt).

* [Linear test](proof/linear.tex), Git blob
  `819313c3ddff8651f9e56a24ea11b173268f84e4`. Here [G] = angular.tex.
  [Certificate](code/linear.py), Git blob
  `47fcebc07a5314531a4aa187a04df14b919a9c03`,
  [output](code/linear.txt), Git blob
  `e96c5fdcbfd7aa78f785afd680e30f9c2d8d2e3b`.
  The [upper band](../2026-12-13-endpoint/proof/clean.tex)
  gives the second branch for the all-orders corollary.

Read [O](../2026-12-13-characterization/proof/overlap.tex),
Theorem 1, Git blob `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`,
and the [directional paper](../2026-12-13-explicit/proof/directional.tex)
Git blob `7cd2df06801c74e9c5bf5323f1379fde931e310d`, especially §§6–7.
The critical-ratio convention comes from
[T](../2026-12-13-thresholds/proof/thresholds.tex)
Git blob `50b7746bb5cd83f07008a261c2822928fb35a93c`.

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
