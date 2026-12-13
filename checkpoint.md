# Research checkpoint · all finite ratios near one · 13 December 2026

**PROVED** for the all-ratios interval and the new explicit sufficient
bounds. **DISPROVED** for the original unrestricted assertion. **OPEN**
for an explicit sharp boundary and connectedness of the failure set.
See the [20-page paper](research/2026-12-13-endpoint/proof/ranges.pdf),
[reviews and version map](research/2026-12-13-endpoint/audits/author_review.md)
and [source index](research/2026-12-13-endpoint/SOURCE_INDEX.md).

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

## Results at fixed dimension

By [T §6](research/2026-12-13-thresholds/proof/thresholds.tex) the
estimate holds exactly when $1\le R=\Lambda/\lambda<R_c(d,s)$,
with infinity allowed. Put $D=2d+1$, $\sigma=2s$.

* **E1.** The [endpoint proof](research/2026-12-13-endpoint/proof/endpoint.tex)
  gives $R_c(d,s)=\infty$ if $0<1-s\le 10^{-22}/(2D^2(\log D)^3)$.
  Thus the whole interval of finite ratios is attained at each of
  these fixed orders. Even $R=R(s)$ growing arbitrarily fast works
  there, with the exponent and constant chosen for each tuple.
  The same conclusion eventually holds for varying $d$ whenever
  $(1-s)D^2(\log D)^3\to0$.
* **E2.** The [moving covariance](research/2026-12-13-endpoint/proof/gramian.md)
  gives $d(1-s)(57R-20)\le20$ as a sufficient condition, and (14)
  gives an unrounded variant. The error in (7) of the first draft
  affected this argument alone. Its second denominator is now
  $2m+2-\sigma$ and the square of the radial average is retained.
* **E3.** Using the new [choice of parameter](research/2026-12-13-endpoint/proof/clean.tex)
  in E2 through (9) and [pairing](research/2026-12-13-explicit/proof/pairing.tex)
  gives the following closed sufficient range.

$$
 R\le\max\left\{\frac56+\frac{2}{3s},\ \frac34+\frac1{3d(1-s)}\right\}.
$$

Every order therefore works up through

$$
 R_{\rm all}(d)=\frac32+\frac{16}{3(9d-4+\sqrt{(9d-4)^2+128d})}
 >\frac32+\frac8{27d}.
$$

For $d=1,2,3$ this covers $1.80705,1.65125,1.60022$, respectively.
The minimum critical ratio, if finite, is attained by [T §6] and
is strictly above this bound. No common exponent down to zero follows.

## Main proof and precise dependencies

E1 represents time-integrated small jumps by a positive matrix measure
spread on velocity segments. Its ratios to occupation on nested cells
have little average relative variation, by a determinant inequality.
A slowly updated prediction chooses the kinetic scale of each cell.
On an admissible cell a single test of all overly dense grandchildren
compares the law to a short constant-coefficient Gaussian evolution.
Its weighted Hessian bound lets the square of the matrix discrepancy
control the probability. Over many scales this gives the smoothed
phase bound $\|m_r\|_q^q\le C r^{-3(q-1)/4}$ for some $1<q<4/3$.
E2 and E3 use a different bound at integrability close to one.

The [projection proof](research/2026-12-13-explicit/proof/directional.tex)
§§6–7 gives strong compactness of position densities and positivity
a.e. of their limits. The [observation test](research/2026-12-13-characterization/proof/overlap.tex)
requires uniformly positive common mass for the two laws of $(U,X_U)$,
starts $(0,0),(e_1,0)$ under one common rule, with $U$ independent
and uniform on $[1,2]$. Annular restrictions apply only to the test
processes. See also the [preceding characterization](research/2026-12-13-characterization/proof/characterization.pdf)
for the optimal exponent.

## Remaining obligations and next action

Failure now requires

$$
 \frac4{6R-5}<s<1-\max\left\{\frac4{3d(4R-3)},\
 \frac{20}{d(57R-20)},\ \frac{10^{-22}}{2D^2(\log D)^3}\right\}.
$$

These are necessary restrictions only. The [known counterexamples](research/2026-12-13-order-transition/proof/order_transition.pdf)
give failure throughout any compact interval in $(0,3/4)$ at
sufficiently large fixed $d,R$. A single good-to-bad transition
cannot hold in general. The maximal all-ratios interval is unknown.

Next use the local test in E1 §6 on nested superlevel sets of
$\log[(\mu(Q)/\mu(C))/(|Q|/|C|)]$ for grandchildren $Q$ of full
children $C$. Seek an integrated positive-tail bound of order
$1+L^2G_j$ per parent, independent of $D$ outside the matrix energy.
The present absolute error persists at every threshold, costing an
extra factor $D$ if integrated directly. Try a simultaneous bound
using a logarithm of the heat extension and its gradient square.
Also rework the discarded levels if this succeeds. Alternatively,
test whether $R_c(d,s_2)\le\max(R_c(d,s_1),R_c(d,s_3))$ for
$s_1<s_2<s_3$ via three separately optimized particle rules. This
would give connectedness at fixed $d,R$. A
[single shrinking profile](research/2026-12-13-characterization/notes/connected.md)
cannot transfer the fixed gap, and
[direct interpolation](research/2026-12-13-thresholds/notes/interpolation.md)
does not settle the question. The [spatial oscillation note](research/2026-12-13-endpoint/notes/higher_codes.md)
concerns a restricted class of tests only.

## Audit and execution

Three fresh-context reviews of E1, two reviews of corrected E2
and two reviews of E3 found no remaining gap in their respective
scopes. Two independent rational calculations verify the polynomial
signs of E3. Reviews were written AI assessments, without formal
verification or external peer review. All workers have returned.

The original AUTO research window from 11 December 22:19:42 UTC
through 12 December 08:19:42 UTC closed early with the general
disproof. The current interactive continuation began 13 December
2026 at 17:44:42 UTC (18:44:42 CET). It did not renew that window.
The mathematical handoff at 18:20:12 UTC was 35 min 30 s into this
continuation. The question about exhaustion near one has been
settled with a sufficient interval. The wider characterization is
a research checkpoint. Preservation and publication checks follow.

GitHub repository [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov),
branch `research/2026-12-11-kinetic-continuation`, parent
`02c7a204f6b31ed8cbdbaa991419bc0813ba32c7`. COMMIT_AND_PUSH through
GitHub on a verified overlay of the parent tree without a local
checkout of this target. The commit containing this record identifies
the publication. The [preservation map](research/2026-12-13-endpoint/provenance/preservation.json)
retains all four prior versions of the changed existing files.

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
