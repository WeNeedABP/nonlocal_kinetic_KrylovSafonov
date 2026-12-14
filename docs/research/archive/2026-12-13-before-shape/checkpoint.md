# Research checkpoint · Failure in every dimension · 13 December 2026

**DISPROVED** for the unrestricted question. **PROVED** for the
sufficient regions below. **OPEN** for a sharp explicit boundary,
the largest all-ratios interval and connectedness.
[41-page paper with guide](research/2026-12-13-order2/proof/paper.pdf) ·
[Audit record](research/2026-12-13-order2/audits/author_review.md) ·
[Source index](research/2026-12-13-order2/SOURCE_INDEX.md)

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

* **A, F.** In **every dimension** $R_c(d,s)<\infty$ on
  $0<s<8/(5+\sqrt{89})$. The [main proof](research/2026-12-13-order2/proof/recovery.tex)
  reaches $10/19$ and the [two-time argument](research/2026-12-13-order2/proof/forecast.md)
  gives the extension. One finite contrast works on each compact
  subinterval for every $d\ge1$, for example on $[1/4,11/20]$.
  At every larger contrast there are bounded whole-space classical
  solutions with $h=0$, values in $[0,1]$ and interior pairs at
  vanishing separation with a gap at least $1/2$.
* **R.** At $d\ge2$ the [restart theorem](research/2026-12-13-order2/proof/restarts.md)
  gives failure for $s<(5d-1)/(6d+2)$ at all sufficiently large
  ratios, uniformly on compact subintervals inside this range at
  fixed $d$. The upper endpoints $9/14,7/10,19/26,\ldots$ increase
  to $5/6$. Thus every compact order interval inside $(0,5/6)$
  works with sufficiently large fixed $d,R$.
* **U, G.** The sufficient contrasts obey
  $\log R_c(d,s)\le Cs^{-4}\log(2/s)$ for every dimension through
  $11/20$ by [U](research/2026-12-13-order2/proof/uniform.md)
  and F. For $d\ge2$ we have $\log R_c(d,s)\le Cs^{-2}$ through
  $3/5$ by [G](research/2026-12-13-order2/proof/growth.md).
  The constants are absolute and have not been evaluated.
* **H.** Every finite ratio works if
  $d(1-s)\log(\max(32,2d+1))\le1/4000$ by
  [four-level comparison](research/2026-12-13-order2/proof/entropy2.md).
  This strengthens the [previous entropy bound](research/2026-12-13-entropy/proof/entropy.tex).
  The exponent and constant may depend on the tuple.
* **L.** The [previous tests](research/2026-12-13-entropy/proof/paper.pdf)
  include the following closed sufficient range.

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

## Mechanisms

The counterexamples use independent lattice offsets for two starting
points. Recovery forecasts restore the position target. Its time
lies on a grid so that the following affine trajectory satisfies
a common congruence regardless of the hidden restart time.
Correction lists and true tests are charged at their separate
information costs. In one dimension a short string of erased
levels can nearly saturate the risk exponent. An overlap inequality
in A §5 gives a strict saving. The exponent must dominate the
total proposal rate. The conversion to smooth whole-space examples
in A §8 projects predictable excess densities onto the stopped
occupation measures before using a single kernel.

H compares matrix measures and occupation across four nested
partitions. The normalized entropy loss is below $0.358$ before
exceptional levels. The resulting phase bound and velocity
averaging imply overlap by the positive-limit argument of the
[directional proof](research/2026-12-13-explicit/proof/directional.tex)
§§6–7 and [O](research/2026-12-13-characterization/proof/overlap.tex).
O uses the common mass of observations $(U,X_U)$ with $U$
independent uniform on $[1,2]$, starts $(0,0),(e_1,0)$ and one
common Borel rule. Its criterion is exact but still requires
optimization over rules.

## What the shape results decide

Failure requires $x=R-2>1/600$, $d>(4+2/x)/(15+12x)$ and

$$
 \max\left\{\frac4{6R-5},\frac1{2R-3}\right\}<s<
 1-\max\left\{\frac4{3d(4R-3)},\frac{20}{d(57R-20)},
                    \frac1{4000d\log(\max(32,2d+1))}\right\}.
$$

For each $d$ the minimum of $R_c(d,\cdot)$ is now known to be
finite and attained. Indeed, by A a sublevel set is nonempty, by
the restrictions it stays away from both endpoints, and by T it is
closed. For every sufficiently large $R$ the bad set contains
$[1/4,11/20]$. The component containing $1/2$ grows by inclusion as
$R$ increases. Its left endpoint tends to zero and is at most
$C(\log\log R/\log R)^{1/4}$ by U, or $C/\sqrt{\log R}$ in
dimension at least two by G. Its limiting right endpoint is at
least the sufficient open endpoint in F or R respectively.
See the deductions on page 2 of the paper.

## Open obligations and next action

The sufficient cuts are not known sharp. An explicit value of
$R_c$, the largest all-ratios region and connectedness are open.
At each $d$ connectedness for every contrast is equivalent to

$$
 R_c(d,s_2)\le\max\{R_c(d,s_1),R_c(d,s_3)\}
                \quad(0<s_1<s_2<s_3<1).
$$

For a direct test let $p_N(s)$ be O's infimum of observed common
mass with excess restricted to $1/N\le |w|\le N$, all other
parameters fixed. It decreases to the exact infimum. Starting
from independent near minimizers for $s_1,s_3$, seek
$p_{N'}(s_2)\le C(p_N(s_1)+p_N(s_3))^\delta+o_N(1)$ with
$N'\to\infty$, $\delta>0$ and constants independent of the
rules. A first concrete test is to write the one-step backward
operators on a dyadic annulus and check whether the interpolated
radial weights preserve an upper bound for the minimum over
the two coupled value functions. The transport time change
must be included, and a factor multiplying at each annulus
would not suffice. Neither
[shrinking a single profile](research/2026-12-13-characterization/notes/connected.md)
nor [fixed residual interpolation](research/2026-12-13-thresholds/notes/interpolation.md)
supplies this comparison.

Alternatively try to remove the logarithm in H by updating the
comparison matrix on each dyadic subinterval of the duration
integral. Charge each interval to its own determinant drop,
including the costs of changing cutoff and matrix. The restricted
[tracking obstruction](research/2026-12-13-order2/notes/lattices2.md)
does not exclude different codes beyond $5/6$.

## Audit and execution

The [review map](research/2026-12-13-order2/audits/author_review.md)
records separate written AI reviews, their scopes, and the unused
clock correction to R. All reviewers have returned. The
[packet](research/2026-12-13-order2/audit_packet.md) pins the sources.
No formal verification or external peer review is claimed.

The original AUTO window ran from the observed start on 11 December
2026 at 22:19:42 UTC with fixed deadline 12 December 08:19:42 UTC.
It closed early with the general disproof. The current interactive
continuation began 13 December 2026 at 19:47:56 UTC (20:47:56 CET)
without renewing that window. At 20:41:36 UTC, 53 min 40 s into
the continuation, the new sufficient theorems and their reviews
were complete. This is the mathematical handoff for the open
sharp characterization. Publication and repository checks follow.

GitHub [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov),
branch `research/2026-12-11-kinetic-continuation`, parent
`0529f0f840e8b85d7fcc3bcd988fc65506f6a13c`. COMMIT_AND_PUSH through
GitHub on a verified overlay of that parent, without a local checkout
of this target. The commit containing this record identifies the
publication. The [preservation map](research/2026-12-13-order2/provenance/preservation.json)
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
