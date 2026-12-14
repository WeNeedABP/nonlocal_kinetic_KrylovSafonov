# Audit packet for the fixed test and finite annulus results

The exact original target from `launch_message.txt` follows below.
For $d$ and $R=\Lambda/\lambda$ fixed, the continuation asks whether
failure at two orders forces failure at all orders between them.
Audit each stated theorem on its own scope. The observation is of
time and position unless phase is specified. Use O §1 for the local
classical convention, with arbitrary bounded exterior values as in
the target. Use Git blob identities.

| Candidate or source | Version |
| --- | --- |
| [Single coefficient, Theorem 1](proof/fixed.tex) | 1a440b1d5b5b031bb5c47538196e085689e5f785 |
| [Finite tests and rates](proof/optimal.md) | 62410b9bdfd18498ebffd3bb4477208f20a30f89 |
| [Two moments including the exact arithmetic program](proof/extra.md) | 55eb55af4e0891786edcdf598065ec69e05a420a |
| [O](../2026-12-13-characterization/proof/overlap.tex) | bff14ffdcaf62b8cfa62d87f78c7cace50dd566c |
| [T](../2026-12-13-thresholds/proof/thresholds.tex) | 50b7746bb5cd83f07008a261c2822928fb35a93c |

Inspect all cited dependencies at the referenced versions. For the fixed test, check the detector, the probability changes and selection across the tuple continuum, convergence and uniqueness of all forward probability solutions, the two implications for the original equation and any proposed consequences for the order question.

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
