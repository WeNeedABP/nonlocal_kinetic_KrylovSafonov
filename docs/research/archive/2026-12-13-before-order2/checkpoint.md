# Research checkpoint · a ratio above two at every order · 13 December 2026

**PROVED** for the sufficient conditions below. **DISPROVED** for the
original unrestricted assertion. **OPEN** for an explicit sharp boundary,
the largest all-ratios interval and connectedness of the failure set.
Read the [23-page paper and chart](research/2026-12-13-entropy/proof/paper.pdf),
[reviews](research/2026-12-13-entropy/audits/author_review.md) and
[source index](research/2026-12-13-entropy/SOURCE_INDEX.md).

## Precise setting

The complete marked text below comes from [launch_message.txt](launch_message.txt),
Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`, also in
[the saved target](docs/research/TARGET.md). Keep the full exterior,
increment evenness at each sender and Euclidean interior norm.
The local classical convention in O §1 uses individual local first
derivative bounds, continuous transport and locally uniform paired
small-tail convergence, e.g. the usual continuous first derivatives
in time and position and two in velocity. No uniform derivative or
kernel regularity assumption is added. Goodness means a uniform
estimate for some positive exponent at the given tuple. Badness
means failure at every positive exponent there.

## Results

Fix $d\ge1$, $0<s<1$ and $R=\Lambda/\lambda$. By
[T §6](research/2026-12-13-thresholds/proof/thresholds.tex) the estimate
holds exactly when $1\le R<R_c(d,s)$. A finite critical ratio itself
fails. $R_c$ is lower semicontinuous in $s$ and nonincreasing in $d$.

* **L.** The [new linear test](research/2026-12-13-entropy/proof/linear.tex)
  proves the estimate in every dimension when $s(2R-3)\le1$ or
  $R\le2+1/600$. Both include equality.
* **E.** Put $D=2d+1$. The [new entropy theorem](research/2026-12-13-entropy/proof/entropy.tex)
  proves $R_c(d,s)=\infty$ when $(1-s)D\log D\le10^{-8}$. This
  improves the [previous width](research/2026-12-13-endpoint/proof/endpoint.tex)
  by a factor $2\cdot10^{14}D(\log D)^2$. It still gives a very
  narrow interval. At fixed dimension, even arbitrary growth of
  finite $R(s)$ is allowed sufficiently near one. This also works
  eventually if dimension varies with $(1-s)D\log D\to0$.
  The exponent and constant always depend on the fixed tuple.
* **Combination.** Together with [pairing](research/2026-12-13-explicit/proof/pairing.tex)
  and [the previous high-order test](research/2026-12-13-endpoint/proof/clean.tex),
  L gives the following explicit closed sufficient range.

$$
 R\le\max\left\{\frac56+\frac{2}{3s},\ \frac32+\frac1{2s},\
            2+\frac1{600},\ \frac34+\frac1{3d(1-s)}\right\}.
$$

Setting $x=R-2\ge0$, the linear and high-order intervals meet iff
$12dx^2+(15d-4)x\le2$. Denote the positive root by $x_d$. Every
order is covered for

$$
 R\le 2+\max\left\{\frac1{600},x_d\right\},\quad
 x_d=\frac4{15d-4+\sqrt{(15d-4)^2+96d}}>\frac{2}{15d}.
$$

This includes $2.15545,2.07212,2.04685$ in dimensions $1,2,3$.
The constant floor is stronger for $d\ge81$. By attainment in T
the minimum critical ratio at fixed $d$, when finite, lies strictly
above the displayed sufficient bound. No common exponent down to
order zero is asserted. For large ratios keep also the earlier
[moving covariance](research/2026-12-13-endpoint/proof/gramian.md)
condition $d(1-s)(57R-20)\le20$ and its unrounded variant (14).

## Mechanisms and dependencies

L uses a maximizing Gaussian covariance from the
[covariance proof](research/2026-12-13-explicit/proof/covariance.tex).
[Part I](research/2026-12-13-entropy/proof/newlower.md) assigns the
larger covariance to the second difference and the smaller one to
the sender. [Part II](research/2026-12-13-entropy/proof/angular.tex)
proves $\mathrm{Var}|Q|\ge0.3\,\mathrm{Var}Q$ for a constant plus
a homogeneous quadratic of a standard Gaussian by comparing angular
and Hermite coefficients. This saves energy on the centered quadratic
projection of the response. In L a tangent cancels the remaining
moment at low orders. At high orders two contact inequalities bound
tilted moments of orders $3/4$ and $1$. They keep the small-mark
saving affine in the last moment before its upper bound is inserted.
The 7500-cell [certificate](research/2026-12-13-entropy/code/linear.py)
and [independent verifier](research/2026-12-13-entropy/code/linear_independent.py)
both give strict slack at the scalar limit. The actual covariance
exponent is then chosen strictly below $1/(4+4s)$ at the fixed order.

E works independently. A positive matrix measure on the small jump
segments is compared with occupation in adaptive cells. A regularized
determinant controls the total squared discrepancy of matrix square
roots, including the missing trace from null cells. A quadratic
infimum applied to the logarithm of a Gaussian evolution gives a
simultaneous test for the full positive log density ratio. Conditional
entropy loss per level is at most $8+40L G_j$, with $L=1024\log D$
in E and $G_j$ as in §3. Summing yields the phase estimate with
loss $3/4$ at some integrability strictly above one.

Both arguments use velocity averaging and positivity of limiting
position observations. See [directional proof](research/2026-12-13-explicit/proof/directional.tex)
§§6–7 and [O](research/2026-12-13-characterization/proof/overlap.tex)
Theorem 1. The uniform lower bound required by O is on common mass
of the laws of $(U,X_U)$, starts $(0,0),(e_1,0)$, one common
Borel rule, $U$ independent uniform on $[1,2]$. Annular restrictions
on excess noise apply to this test only. The exact optimization
and the optimal modulus are in [the characterization](research/2026-12-13-characterization/proof/characterization.pdf).

## Open obligations and next action

Failure requires $x=R-2>1/600$, $d>(4+2/x)/(15+12x)$ and

$$
 \max\left\{\frac4{6R-5},\frac1{2R-3}\right\}<s<
 1-\max\left\{\frac4{3d(4R-3)},\frac{20}{d(57R-20)},
                    \frac{10^{-8}}{D\log D}\right\}.
$$

These are necessary restrictions only. The [known counterexamples](research/2026-12-13-order-transition/proof/order_transition.pdf)
give failure throughout any compact interval in $(0,3/4)$ at
sufficiently large fixed $d,R$. An order threshold with only one
transition cannot hold in general. The bad set is compactly contained
in $(0,1)$ for each fixed $d,R$, and may be empty. Its connectedness
is open. To prove it in general, it would suffice to show
$R_c(d,s_2)\le\max(R_c(d,s_1),R_c(d,s_3))$ whenever
$s_1<s_2<s_3$. This requires comparing separately optimized tests.
Neither [shrinking one profile](research/2026-12-13-characterization/notes/connected.md)
nor [interpolation of a fixed residual](research/2026-12-13-thresholds/notes/interpolation.md)
transfers the needed gap.

Next split the duration integral of E §5 into dyadic pieces and
allow the comparison matrix to be updated on each corresponding
intermediate partition. The desired bound is a constant times the
sum of the intermediate determinant losses, plus a summable cost
for changes of matrix and cutoffs. The current bound pays order
$L$ times the entire discrepancy. Closing the new estimate and
tracking the exceptional levels would target a width of order
$1/d$ without the logarithm. A distinct route is to sharpen L by
optimizing the source moment $H(-a)$ jointly with the two tilted
moments under all contact constraints. A valid joint majorant has
to hold for all $U\ge0$, including the large positive tail. Neither
route alone establishes sharpness.

## Audit and execution

Three reviews of E, two of Part I, three of Part II and two of L
found no gap within their scopes. These are separate written AI
reviews with reproducible exact calculations, without external peer
review or formal verification. All reviewers have returned.
[Review map](research/2026-12-13-entropy/audits/author_review.md) ·
[Final packet](research/2026-12-13-entropy/audit_packet.md)

The original AUTO window ran from the observed start on 11 December
2026 at 22:19:42 UTC with fixed deadline 12 December 08:19:42 UTC.
It closed early with the general disproof. The current interactive
continuation began 13 December 2026 at 18:25:19 UTC (19:25:19 CET)
without renewing that window. At 19:05:40 UTC, 40 min 21 s into this
continuation, the new sufficient theorems and their reviews were
complete. This is the mathematical handoff for the broader open
characterization. Publication and repository checks follow.

GitHub [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov),
branch `research/2026-12-11-kinetic-continuation`, parent
`9ef3b2e821203e216ba2b0467b9c9c057f9d8aa6`. COMMIT_AND_PUSH through
GitHub on a verified overlay of that parent, without a local checkout
of this target. The commit containing this record identifies the
publication. The [preservation map](research/2026-12-13-entropy/provenance/preservation.json)
retains all four previous versions of changed existing files.

## Exact target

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
