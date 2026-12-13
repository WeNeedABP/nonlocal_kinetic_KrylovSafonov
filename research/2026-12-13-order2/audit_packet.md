# Audit packet · 13 December 2026

The exact target is from launch_message.txt, blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`. A sparse verification copy
of the launch message is at work/gates/launch_message.txt.
Read encoded spaces as ordinary spaces. The new results are parameter
statements for the same hypotheses. Paths below refer to the
research/ directory except for the candidate files, which are relative
to this folder. All version identifiers are Git blob hashes.

* Longer spatial periods, proof/startup2.md
  `d02700501ad960e2e60c42d6264a67a5de4bf81b`.
  Uses [Q] 2026-12-13-order-transition/proof/order_transition.tex
  `7e6828d4ecdc0f6866e06e81a1bce8cfe9a8d77b` and
  2026-12-13-order-transition/notes/periodic_resets.md
  `f7d8490f95f6dac9855a2070d7436ba6f85fa1aa`.
* Four-level entropy comparison, proof/entropy2.md
  `e22520e341eeae4d2e98e94aa870fe95f457b4d8`.
  Uses [E] 2026-12-13-entropy/proof/entropy.tex
  `fa03b0f9115f0c6a63604576085725bd1b5ca2c6`,
  2026-12-13-explicit/proof/directional.tex
  `7cd2df06801c74e9c5bf5323f1379fde931e310d` §§6–7,
  and [O] 2026-12-13-characterization/proof/overlap.tex
  `bff14ffdcaf62b8cfa62d87f78c7cace50dd566c`, Theorem 1.
* Weighted decision rule, proof/explicit2.md
  `7f9c3cd2ea79e80418011b92aad463e37a73badc`, with startup2.md
  and [Q] above.

* Dimension one, proof/one.tex
  `84d233454ab7867a29c2374a1e93131495df89e8`.
  Standalone argument including the adapted PDE transfer from [Q].
  Front half also reviewed as work/one_start_v2.tex
  `f413ff1f7a1d8bd3ab85b7f9e70f04adc5cae904`.
* Aligned restarts, proof/restarts.md
  `2b765e1f45662e89b73cc4a68959327d923aedb9`.
  Revision counts endpoint erasures for unused triggers too.
  The superseded version remains in versions/restarts_v1.md.
  Uses [S] startup2.md and [W] explicit2.md, with [Q] as above.
* Extended dimension one range, proof/recovery.tex
  `de3a5081e571c9b439b5cd4f9b3faa730e2f5f7c`.
  Standalone proof, with conversion adapted from [Q].
* Quantitative bounds, proof/growth.md
  `6438a29175ff2f7b02674e24ee1ea77e1c9100e3` using aligned restarts
  and proof/uniform.md `17a2a6ceb6d63d056551e7693a658cdaa1aa929c`
  using proof/recovery.tex. Both use the ratio convention in
  [T] 2026-12-13-thresholds/proof/thresholds.tex.
* Aligned recovery forecast, proof/forecast.md
  `eefc2b438acb2238cf1b7faf155fd83cbdc564d7`, with proof/recovery.tex
  and the quantitative consequence of proof/uniform.md.
* Combined exposition, proof/paper.tex
  `d7fdaac3714770f6901ed828719b8ef4122d4102`. The opening
  consequences also use [T] and the previous linear test,
  2026-12-13-entropy/proof/linear.tex. The reviewed source files
  above are primary for the individual proofs.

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
