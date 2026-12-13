# Research checkpoint — two-particle characterization, 13 December 2026

**PROVED for the characterization. DISPROVED for the original general
estimate.** The new result is an exact variational criterion at each
tuple, a formula for the full sharp modulus and the optimal exponent,
and stability of all strictly suboptimal exponents. A closed-form
phase boundary or connectedness of bad orders is not claimed.

## Problem and current objective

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

The interactive follow-up asks to push the earlier order and ratio
results toward a characterization. Use the [combined paper](research/2026-12-13-characterization/proof/characterization.pdf),
[review record](research/2026-12-13-characterization/audits/author_review.md)
and [index with Git blobs](research/2026-12-13-characterization/SOURCE_INDEX.md).
The earlier [order-threshold theorem T](research/2026-12-13-thresholds/proof/thresholds.pdf)
shows goodness depends only on $d,s,R=\Lambda/\lambda$. It holds
exactly for $R<R_c(d,s)$ with $R_c$ possibly infinite. A single
transition in order is impossible in general. Good ranges occur near
both endpoints, while a fixed sufficiently large $d,R$ can fail
on all of $[1/4,2/3]$ by the [construction](research/2026-12-13-order-transition/proof/order_transition.pdf).
The endpoints zero and one lie outside the problem.

## New results

Let $D_k(b,t)$ be the full variation distance at time $t$ for
position and velocity of two particles started at rest at $0,be_1$
at time zero. For a given test use one common rule. The infima or
suprema can use just two intensities on finite dyadic grids with
unrestricted refinement. Write

$$
 F(b)=\sup_k D_k(b,1),\qquad
 N(b)=\sup_k\int_0^1 D_k(b,t)\,dt,\qquad
 \theta=2s/(1+2s).
$$

1. [Part O](research/2026-12-13-characterization/proof/overlap.tex)
   gives the fixed-pair criterion and a quantitative position-only
   version when observation time is uniform on $[1,2]$ and recorded.
   Goodness is equivalent to $F(1)<2$ (the time-one reduction is on
   page two of the combined paper). Failure gives $F(b)=N(b)=2$
   for every $b>0$. The estimates use actual stopped values, signed
   cancellation at the boundary and bounded annular excess rates
   per design only.
2. [Part S](research/2026-12-13-characterization/proof/spatial.tex)
   proves $\omega(b)\asymp N(b)$ for the worst Euclidean modulus at
   data norm one. The exact test at any positive endpoint is the
   corresponding power bound on $N$. Below $\theta$ the same bound
   on $F$ suffices and is necessary. At $\theta$ it is open whether
   the possible logarithmic loss from $F$ alone can be removed.
3. [Part L](research/2026-12-13-characterization/proof/scales.tex)
   proves $N(ab)\le C(1+|\log a|)N(a)N(b)$ with explicit $C$.
   The supremal exponent, zero on the bad set, is the actual limit
   $\lim_{b\downarrow0}\log\max(b^\theta,F(b))/\log b$.
   An upper bound $C(1+|\log a|)N(a)<1$ at one scale certifies
   a positive exponent. Sampling some grids gives a lower bound.
4. [Part C](research/2026-12-13-characterization/proof/continuity.tex)
   proves joint continuity at positive spacing and local Hölder
   dependence at good tuples. The optimal exponent is lower
   semicontinuous and every strictly smaller positive exponent
   persists locally with uniform constants.

## Other progress and next executable test

* The [universal sufficient ratio](research/2026-12-13-characterization/notes/contrast_new.md)
  is $257/256$ inclusive, hence $R_c(d,s)>257/256$. Constants and
  exponents need not be common across tuples. The [lower positive
  sector](research/2026-12-13-thresholds/notes/uniform_zero.md)
  $0<s\le1/(8192R)$ and [upper one](research/2026-12-13-thresholds/notes/nearone_new.md)
  remain valid. The [earlier finite search](research/2026-12-13-thresholds/proof/finite_tests.pdf)
  gives nested outer sets without numerical convergence rates.
* [Order width](research/2026-12-13-characterization/notes/connected.md)
  proves $O(1/\log(1/r))$ width at gap scale $r$ for a single
  bounded profile with uniformly bounded sources and fixed positive
  gap. At bad orders one can attain that scale with contrast slack.
  Thus interpolating one singular family at fixed distinct orders
  cannot prove connectedness. [Two-pulse constraints](research/2026-12-13-characterization/notes/allorders.md)
  restrict the specific symmetric decoder above $3/4$ under its raw
  occupation and integrated classification requirements. They do
  not decide general validity at or above $3/4$.

At fixed $d,R$ the outstanding conjecture is that the level set
$F_{d,s,1,R}(1)=2$ is an interval if nonempty. Equivalently ask
for quasiconvexity of $R_c(d,\cdot)$. Next test a quantitative
three-order implication for separately optimized tests. For
$s_1<s_2<s_3$ on compact sets with both gaps bounded below,
seek a positive lower bound on $2-F_{s_1}(1)$ or $2-F_{s_3}(1)$
from $2-F_{s_2}(1)\ge\delta>0$, uniformly over grid refinement.
By continuity and compactness, obtaining this for all compact
ranges and $\delta$ is equivalent to connectedness. Start with
the signed-law identity in L §3 for each order, preserving separate
optimizers. A certified good order bracketed by two verified bad
orders would instead disprove connectedness.

## Verification, clock and preservation

All eight fresh-context readings of the four frozen proofs and the
three additional note reviews report NO_GAP_FOUND in their stated
scopes. These are written AI assessments, without formal proof
checking or human peer review. All assigned workers have returned.
The combined paper includes the clock and localization clarifications.

The original AUTO window from 2026-12-11 22:19:42 UTC to 2026-12-12
08:19:42 UTC closed early with the general disproof. This interactive
follow-up started 2026-12-13 16:03:43 UTC (17:03:43 CET). It did
not renew that budget. The mathematical handoff was prepared at
16:41:58 UTC, 38 min 15 s into the follow-up.
The requested further characterization has been obtained and audited.
Preservation checks and publication follow this handoff.

GitHub repository [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov),
branch `research/2026-12-11-kinetic-continuation`, parent
`2cb76a3d78624fe4f4b9d41282243fbd6dadeb8a`. COMMIT_AND_PUSH via
GitHub from a verified overlay because the target repository has
no local checkout here. Use the commit containing this checkpoint
for its identity. The [preservation map](research/2026-12-13-characterization/provenance/preservation.json)
retains the prior checkpoint, navigation and layout registry versions.
No changes to main or to the unrelated parent Git history.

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
