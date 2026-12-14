# Research checkpoint · Order dependence · 13 December 2026

**DISPROVED** for the unrestricted question. **OPEN** for the
single-interval conjecture and the sharp explicit boundary.
[22-page guide and proofs](research/2026-12-13-shape/proof/paper.pdf) ·
[Source index](research/2026-12-13-shape/SOURCE_INDEX.md) ·
[Review record](research/2026-12-13-shape/audits/author_review.md)

## Exact setting

The marked text below is from [launch_message.txt](launch_message.txt),
Git blob `524f80602f92cc3a7529e4dff5a6d3a849de0c50`, also preserved
in [the saved target](docs/research/TARGET.md). Keep the entire receiving
velocity space, increment symmetry at each sender and the Euclidean
interior norm. The local classical convention in
[O §1](research/2026-12-13-characterization/proof/overlap.tex) uses
individual local first derivative bounds, continuous transport
derivative and locally uniform paired absolute small-tail convergence.
Continuous first derivatives in time and space and two in velocity
suffice. No quantitative derivative bound or kernel regularity is added.

At fixed $d,s$, [T](research/2026-12-13-thresholds/proof/thresholds.tex)
gives validity exactly when $1\le R=\Lambda/\lambda<R_c(d,s)$.
A finite critical ratio fails. The bad set is compact in order at
fixed $d,R$, and $R_c$ is lower semicontinuous in $s$. The conjecture
in the continuation is that this compact set is always empty or an
interval, equivalently
$$
 R_c(d,s_2)\le\max(R_c(d,s_1),R_c(d,s_3))
 \qquad(0<s_1<s_2<s_3<1).
$$

## New results

Let $b=2s$ and $P_N$ be the infimum of the common mass of the
two phase laws at time two. The starts are $(0,0),(e_1,0)$.
Use a single Borel multiplier within bounds and equal to the lower
bound off $1/N\le |w|\le N$. Let $P=\inf_N P_N$. Use $P_d(s,R)$
for $P$ with normalized bounds $1,R$. Normalization preserves
positivity, and the numerical value can change.

* [C](research/2026-12-13-shape/proof/certificate.tex) gives a
  **finite positive certificate** at every good tuple. The full
  $P$ is uniformly computable to absolute precision without unknown
  rate constants, using [finite sign tests](research/2026-12-13-shape/proof/optimal.md)
  and their [terminal adaptation](research/2026-12-13-shape/proof/limit.md).
  Its positivity is equivalent to the original estimate by O.
  Approximating zero is different from certifying it. The structural
  bound on compact blocks is $0\le P_N-P\le C N^{-\zeta P_N}$,
  uniformly $O(\log\log N/\log N)$. C §4 gives
  $R_c(d,s)=1+\lim_j\int_1^{j+1}\min(1,jP_d(s,r))\,dr$,
  a monotone limit of continuous computable lower bounds.
* [B](research/2026-12-13-shape/proof/rate.tex) improves this to
  $P_N\le C/\log N$ at bad parameters. It couples through a common
  velocity while keeping the positions a controlled distance apart.
  Both a lower and an upper separation bound are needed to reuse
  one annulus across scales. The [modulus consequence](research/2026-12-13-shape/proof/modulus.md)
  gives the original estimate at exponent $\kappa P/(1+b)$ with
  common $C,\kappa>0$ on compact blocks of good and bad parameters,
  using this exponent only where $P>0$.
* [F](research/2026-12-13-shape/proof/fixed.tex) gives one smooth
  pattern off the jump diagonal independent of all orders and bounds,
  detecting the full class for both the estimate and singularity of
  time-position observations. Its forward probability solutions
  are unique. [The effective version](research/2026-12-13-shape/proof/effective.md)
  computes a pattern and its weak laws, and on a promised bad input
  computes classical witnesses with gaps above $1-2^{-i}$ at spatial
  distance $1/i$ and sources of norm at most $2^{-i}$.
* [I](research/2026-12-13-shape/proof/inverse.tex) realizes any
  relative $G_\delta$ subset of the full bad locus as the exceptional
  set for one pattern, simultaneously for the estimate and the two
  singularity tests. This is an exact classification of the possible
  singularity loci under the stated smoothness and forward uniqueness.
  For example, one individual coefficient can fail only at $1/4,11/20$
  at fixed sufficiently large contrast. The full class fails throughout
  that interval. This does **not** disprove the conjecture.
* [The periodic bit](research/2026-12-13-shape/proof/bit.md) attains
  optimized terminal variation with one universal Borel observation
  of the first position coordinate at strict contrast. Arbitrary
  [prescribed smooth tests](research/2026-12-13-shape/notes/interpolation.md)
  can be asymptotically optimal at both outer orders and useless
  at the middle. Independent clocks also fail for general rule replay
  by the [signed-measure analysis](research/2026-12-13-shape/proof/dual.md).
  Its defect formula permits independently chosen policies but charges
  inconsistent conditional actions.

## Explicit regions

[Joint moments](research/2026-12-13-shape/proof/extra.md) and the
[sharpened arithmetic](research/2026-12-13-shape/proof/addon.md)
prove goodness for $s(2R-3)\le26/25$, including equality.
Together with [the high-order test](research/2026-12-13-endpoint/proof/clean.tex)
this gives all orders at
$$
 R\le \frac{101}{50}+\frac{104}{c_d+\sqrt{c_d^2+62400d}},
 \qquad c_d=381d-100 .
$$
This covers $2.17830,2.09363,2.06787$ for dimensions one to three.
Keep also the [pairing bound](research/2026-12-13-explicit/proof/pairing.tex)
$R\le5/6+2/(3s)$ and [moving covariance](research/2026-12-13-endpoint/proof/gramian.md)
$d(1-s)(57R-20)\le20$.

The [previous paper](research/2026-12-13-order2/proof/paper.pdf)
gives failure in every dimension for $s<8/(5+\sqrt{89})$ at
sufficiently large contrast and for $d\ge2$ also at
$s<(5d-1)/(6d+2)$, uniformly on compact subintervals.
One fixed finite contrast gives failure throughout $[1/4,11/20]$
in every dimension. All finite ratios work near one by
[the four-level test](research/2026-12-13-order2/proof/entropy2.md)
$d(1-s)\log(\max(32,2d+1))\le1/4000$. The
[prior checkpoint](docs/research/archive/2026-12-13-before-shape/checkpoint.md)
records quantitative sufficient contrasts for failure near zero.

## What is missing

For $P_d(s_1,R)=P_d(s_3,R)=0$ and $s_1<s_2<s_3$, B proves
$$
 P_d(s_2,R')\log(R'/R)\le C\min\{s_2-s_1,s_3-s_2\}
 \qquad (R<R'\le R_{\max})
$$
on compact order and contrast ranges. Its one-sided form gives
a lower bound for $\log R_c$ by explicit cones, with exact
supremum after clipping. The right side stays positive at fixed
separation. Prove the left side vanishes for every $R'>R$ or
exhibit a positive example. Take ceilings strictly above $R$.
By openness at a good middle parameter this is equivalent to the
interval conjecture. Equivalently determine whether C §5's
weighted limit is zero. No computable complexity bound for the
finite sign search, stopping test for exact zero, or sharp
formula for the largest all-contrasts interval is claimed.

**Next executable experiment.** Use the raw Poisson variables of
dual.md §1 to drive two shadow trajectories with optimal outer
feedback from optimal.md §1, using separate histories per label.
On the middle trajectory test a choice of which shadow controls each
mark as a function of its rank and remaining flight time.
Compute the projected discrepancy in dual.md (3) before taking
the annulus limit. To certify failure it suffices that both the
observed overlap and the integrated conditional-action defect tend
to zero. In particular a pathwise near-match of trajectories alone
does not justify the change of order. An alternative is to strengthen
B's one-step bound to a transfer across a whole interval at fixed
contrast slack, with a cost summable over scales.

## Execution and audit

The [packet](research/2026-12-13-shape/audit_packet.md) and
[review map](research/2026-12-13-shape/audits/author_review.md)
identify written AI checks and computational reproduction. These
do not constitute machine proof or external peer review.

The original AUTO window began 11 December 2026 at 22:19:42 UTC
with fixed deadline 12 December at 08:19:42 UTC. It closed early
with the unrestricted disproof. The present interactive continuation
began 13 December at 20:44:49 UTC (21:44:49 CET). It does not
renew the prior window. At 21:35:18 UTC (50 min 29 s into this
continuation), the four manuscript bodies matched the combined
guide, all seventeen written reviews were available and all three
arithmetic programs had reproduced. This is the reviewed mathematical
handoff for the remaining interval problem. Repository checks and
publication follow.

Parent [f49bc1a](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/commit/f49bc1adb8adac824e5021961ed22b3716dbc060),
branch `research/2026-12-11-kinetic-continuation`. Use the verified
GitHub tree overlay, with the [preservation map](research/2026-12-13-shape/provenance/preservation.json)
for all replaced paths. The commit containing this record identifies
the publication. The local working folder is not a target Git checkout.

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
