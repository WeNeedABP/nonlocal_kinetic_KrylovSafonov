# Research checkpoint — explicit regularity ranges, 13 December 2026

**PROVED for the new sufficient conditions. DISPROVED for the original
unrestricted assertion.** The interactive goal was to simplify the
dependence on the parameters and enlarge the positive region.
Read the [chart and proofs](research/2026-12-13-explicit/proof/explicit.pdf),
[review record](research/2026-12-13-explicit/audits/author_review.md)
and [index](research/2026-12-13-explicit/SOURCE_INDEX.md).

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

## Explicit results

Write $R=\Lambda/\lambda$ and $0<s<1$. The estimate holds if

$$
 R\le\max\left\{\frac56+\frac{2}{3s},\
              \frac12+\frac1{10d(1-s)}\right\}.
$$

Both endpoints are included. By [T, Theorem 1](research/2026-12-13-thresholds/proof/thresholds.tex)
goodness holds exactly for $R<R_c(d,s)$, with infinity allowed,
so this gives a **strict lower bound** on the critical ratio.
It gives existence of an exponent and constant at each fixed tuple.
It does not compute a numerical exponent.

* [Part I](research/2026-12-13-explicit/proof/covariance.tex)
  controls the weighted phase concentration optimized over all
  Gaussian covariances of the indicated two-by-two form. The shear
  derivative vanishes at contact. Varying the velocity entry gives
  a Gamma moment comparison. Backward transport across disjoint
  spectral regions rules out loss through thin tilted Gaussians.
  This proves $2s(R-1)\le1$ is sufficient.
* The [pairing addendum](research/2026-12-13-explicit/proof/pairing.tex)
  pairs each translation with its reverse and bounds the large-mark
  gain by $(2H-H^2)/4$. The two scale errors cancel with the correct
  sign after integration. Changing the scalar lemma improves the
  sufficient condition to $s(6R-5)\le4$. At $s=1/2$ this permits
  $R\le13/6$. For $R=2$ it gives $s\le4/7$ in any dimension.
* [Part II](research/2026-12-13-explicit/proof/directional.tex)
  averages the entropy of the directional small-jump coefficients in
  a moving Gaussian frame. The explicit sufficient condition
  $5d(2R-1)(1-s)\le1$ follows by estimating the change of radius
  and using velocity averaging at integrability just above one.
  Its unrounded strict condition after (9) is slightly stronger.

The common input [O, Theorem 1](research/2026-12-13-characterization/proof/overlap.tex)
requires positive common mass for the laws of time and position of
two particles started at rest at $0,e_1$ under one common rule, with
the observed time uniform on $[1,2]$. Each proof obtains strong
compactness of the observation densities and positivity almost
everywhere of all limits. Annular restrictions are on the test
processes alone. See the [preceding paper](research/2026-12-13-characterization/proof/characterization.pdf)
for the equivalence and the optimal exponent.

## Consequences and unresolved questions

A failure must satisfy

$$
 \frac4{6R-5}<s<1-\frac1{5d(2R-1)}.
$$

The interval is empty for $R\le 3/2+4/(30d-3+\sqrt{(30d-3)^2+240d})$.
In particular $R\le3/2+1/(15d)$ works at every order. This improves
the earlier $257/256$ and gives explicit bounds at both ends even
when $R$ is large. The [counterexample](research/2026-12-13-order-transition/proof/order_transition.pdf)
covers any compact subinterval of $(0,3/4)$ for sufficiently large
fixed $d,R$. Thus a single good/bad transition is impossible in
general. No assertion here treats $s=0$ or $s=1$ as in the problem.

There is no proof that this outer interval is sharp or that the
actual bad orders are connected. For the sharp boundary, next
retain $2(\sqrt{1-H^2}+H-1)$ in the estimate of $4P$ in the
addendum, using the quartic saving $H^4/4$ on the large marks.
Integrate the extra power together with the existing scale errors
and optimize the threshold $T$ with a rational certificate. For
connectedness, compare the separately optimized two-point tests at
three orders as in the [prior checkpoint](docs/research/archive/2026-12-13-before-explicit/checkpoint.md).
The [single profile obstruction](research/2026-12-13-characterization/notes/connected.md)
prevents the most direct interpolation.

## Verification and status

The first draft of Part I had a gap in its small-time projection
bound. Splitting at $r^{2s}$ fixes it. Three reviews of the revision,
two of the pairing addendum and two of Part II found no remaining
gap in their stated scopes. Two additional reviews concern the
earlier upper band. The two polynomial computations each agree
with a separate exact implementation. All reviews are written AI
assessments, without formal verification or external peer review.
All reviewers have returned.

The original AUTO window from 2026-12-11 22:19:42 UTC to 2026-12-12
08:19:42 UTC closed early with the general disproof. This interactive
follow-up began 2026-12-13 17:01:11 UTC (18:01:11 CET). It did
not renew that window. The mathematical handoff was prepared at
17:40:24 UTC, 39 min 13 s into this follow-up. The improved
sufficient conditions are proved and audited. Preservation checks
and publication follow the handoff.

GitHub repository [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov),
branch `research/2026-12-11-kinetic-continuation`, parent
`fca6d237d0cada77409c908792672c3a09252773`. COMMIT_AND_PUSH through
GitHub using a verified overlay of the parent tree in the absence
of a local checkout of the target. The commit containing this file
identifies the publication. The [preservation map](research/2026-12-13-explicit/provenance/preservation.json)
retains all four previous versions of the edited files.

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
