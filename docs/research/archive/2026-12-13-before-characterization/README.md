# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · No single order threshold in general.**
At fixed dimension $d$ and ellipticity ratio $R=\Lambda/\lambda$,
the orders where the estimate fails form a compact subset of $(0,1)$.
When this set is nonempty, its minimum and maximum are sharp endpoints
for the two intervals of validity next to zero and one. Failure occurs
at both endpoints. The set need not be assumed connected.

Read the [threshold theorem](research/2026-12-13-thresholds/proof/thresholds.pdf)
and [finite tests](research/2026-12-13-thresholds/proof/finite_tests.pdf).
The [original problem](docs/research/TARGET.md) asks for a uniform
Euclidean interior Hölder estimate for bounded classical solutions
with measurable increment-even velocity kernels. The [checkpoint](checkpoint.md)
has the verbatim question. The [summary](SUMMARY.md) and
[threshold index](research/2026-12-13-thresholds/SOURCE_INDEX.md)
identify versions and [review evidence](research/2026-12-13-thresholds/audits/author_review.md).

## What is known

* For every $d$, the estimate holds at
  [$0<s\le1/(8192R)$](research/2026-12-13-thresholds/notes/uniform_zero.md).
  At each fixed $d,R$ it also holds
  [near one](research/2026-12-13-thresholds/notes/nearone_new.md).
  Neither endpoint is in the original problem.
* The [counterexample](research/2026-12-13-order-transition/proof/order_transition.pdf)
  covers every compact subinterval of $(0,3/4)$ if $d$ and $R$ are
  sufficiently large depending on that interval. In particular one
  fixed choice gives failure on $[1/4,2/3]$ between two good ranges.
* At a good pair $(s,R)$ the estimate holds locally uniformly in both
  variables. At any bad pair one can choose whole-space solutions in
  $[0,1]$ with zero source and gaps tending to one as interior points
  coalesce. Theorem 1 gives this dichotomy. Section 5 gives the sharp
  ratio $R_c(d,s)$. For each fixed $d$ a small enough contrast works at
  all orders, with exponents allowed to depend on $s$.

## The remaining order question

The two exponents have countable formulas in (6) of the main paper
and monotone rational approximations in the supplement. No useful
numerical rate is known. The conjecture that the **failure set alone**
is always a single interval is open. It is equivalent to
$R_c(d,s_2)\le\max(R_c(d,s_1),R_c(d,s_3))$ whenever $s_1<s_2<s_3$.
[Three annuli](research/2026-12-13-thresholds/notes/interpolation.md)
rule out interpolation of the least source at a single sender.
The next test is to use the residuals at neighboring senders together.

The older construction stops at $3/4$ because its fluctuation and
list bounds meet there. [Selective activation](research/2026-12-13-thresholds/notes/beyond.md)
still requires information after a large jump during initialization.
The earlier variational route still lacks control of its moving
covariance term. Neither route is needed for the threshold theorem.
