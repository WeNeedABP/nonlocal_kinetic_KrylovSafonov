# Research checkpoint — sharp order boundaries, 13 December 2026

**DISPROVED.** The original general estimate and the follow-up's proposed
single validity/failure transition are false. Two sharp extreme order
thresholds admit variational formulas and monotone rational
approximations. This result does not assume a connected failure set.

## Target and logic

Use the complete marked text below. Its source is
[launch_message.txt](launch_message.txt), Git blob
`524f80602f92cc3a7529e4dff5a6d3a849de0c50`, matching
[the saved target](docs/research/TARGET.md) including the encoded
spaces. Goodness means there is some exponent in $(0,1)$ and a finite
bound at the given tuple, uniform over all admissible data. Badness
means every such exponent and bound fail at that same tuple.
The interior classical convention in §3 of the main paper uses only
individual local regularity, for instance continuous first derivatives
in time and position and two in velocity. No uniform derivative
estimates, kernel regularity or receiving-tail restrictions are added.

The new question is whether a universal or ellipticity-dependent
exponent splits $(0,1)$ into one true and one false interval. To rule
that out even at fixed dimension and bounds, it suffices to find
a single tuple $d,\lambda,\Lambda$ and three increasing orders with
success, failure, success. The order remains a variable here.

## Results and proof links

* [Order thresholds](research/2026-12-13-thresholds/proof/thresholds.pdf)
  and [TeX](research/2026-12-13-thresholds/proof/thresholds.tex),
  blob `50b7746bb5cd83f07008a261c2822928fb35a93c`.
  For $R=\Lambda/\lambda$ goodness depends only on $(d,s,R)$.
  It is open in $(s,R)$ at each $d$, with uniform estimates locally
  in these variables after normalization. Every bad pair admits
  whole-space classical solutions in $[0,1]$, zero source and
  gaps tending to one at coalescing points of the original open core.
  Section 2 gives explicit countable tests in (3)–(6). Section 5
  gives a lower semicontinuous critical ratio $R_c(d,s)>1$, possibly
  infinite. Goodness holds exactly for $R<R_c(d,s)$. At fixed $d$
  sufficiently small contrast works at every order.
* [Finite certificates](research/2026-12-13-thresholds/proof/finite_tests.pdf)
  and [TeX](research/2026-12-13-thresholds/proof/finite_tests.tex),
  blob `b6e4425c43ebe364db69937837d009013ee55337`.
  The bad orders form a compact subset of $(0,1)$. If nonempty,
  its extreme orders $s_-,s_+$ are both bad. The maximal good intervals
  next to the endpoints are $(0,s_-)$ and $(s_+,1)$. For a rational
  or arbitrarily tightly enclosed ratio the supplement produces
  nested outer sets $K_n$ by finite rational tests, with $\min K_n$
  increasing to $s_-$ and $\max K_n$ decreasing to $s_+$. If all
  orders are good a finite stage is empty. There is no claimed
  stopping error or numerical computation of these limits.
* [L](research/2026-12-13-thresholds/notes/uniform_zero.md) gives
  $0<s\le1/(8192R)$ good in every dimension.
  [U](research/2026-12-13-thresholds/notes/nearone_new.md) gives a
  positive interval near one at every fixed $d,R$.
  [C](research/2026-12-13-order-transition/proof/order_transition.pdf)
  supplies sufficiently large $d,R$ with the same parameters
  failing at every $s\in[1/4,2/3]$. Consequently
  $1/(8192R)<s_-\le1/4<2/3\le s_+<1$ for those choices.
  The endpoints zero and one are outside the original problem.

## Outstanding question and next test

The separate question whether the failure set alone is always
connected is exactly quasiconvexity of $R_c(d,\cdot)$. A triple
$s_1<s_2<s_3$ violating
$R_c(d,s_2)\le\max(R_c(d,s_1),R_c(d,s_3))$ would refute it.
[Three annuli](research/2026-12-13-thresholds/notes/interpolation.md)
show why interpolation of the least residual pointwise at one
sender cannot suffice. Next test whether control of both endpoint
residuals on the entire cylinder forces a bound for an intermediate
order after averaging over neighboring senders, first for radial
velocity profiles. Alternatively try to separate a certified good
interval from bad intervals on both sides. Neither result is needed
to reject a single separating exponent. The [selective activation
route](research/2026-12-13-thresholds/notes/beyond.md) beyond $3/4$
still needs recovery of information after large jumps at startup.

## Verification, clock and preservation

The [source record](research/2026-12-13-thresholds/audits/author_review.md)
links the two whole-paper reviews of each manuscript, separate reviews
of the two positive sectors, and the earlier example. All reported
NO_GAP_FOUND within their identified scopes. These are written AI
reviews. There is no formal verification or human peer review.
[Source index](research/2026-12-13-thresholds/SOURCE_INDEX.md).

The original AUTO window from 2026-12-11 22:19:42 UTC to 2026-12-12
08:19:42 UTC closed early on the first disproof. This interactive
follow-up started 2026-12-13 15:28:24 UTC (16:28:24 CET), without
renewing that budget. The mathematical handoff was prepared at
15:57:22 UTC, 28 min 58 s after the observed start. All assigned
workers have returned. The single-threshold question is resolved.
Verification of repository preservation and publication follow.

GitHub repository [lukasniebel/nonlocal_kinetic_KrylovSafonov](https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov)
on `research/2026-12-11-kinetic-continuation`, parent
`9b557aaa38d399566df570f936dc87d4e5db4812`. COMMIT_AND_PUSH via GitHub because
the target repository has no local checkout in this workspace.
Use the commit containing this checkpoint for its Git identity.
The unrelated parent checkout and main branch are untouched.
The [preservation map](research/2026-12-13-thresholds/provenance/preservation.json)
retains the preceding checkpoint, navigation and registry versions.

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
