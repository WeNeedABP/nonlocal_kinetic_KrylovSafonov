# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · A two-particle characterization and the optimal exponent.**
[Read the 21-page paper](research/2026-12-13-characterization/proof/characterization.pdf)
or start with the [checkpoint](checkpoint.md) and [index](research/2026-12-13-characterization/SOURCE_INDEX.md).
The [exact problem](docs/research/TARGET.md) asks for an interior
Euclidean Hölder estimate with arbitrary measurable increment-even
kernels. The estimate fails in general.

## One fixed pair decides the estimate

Start two particles at rest at positions $0,be_1$ under the same rule.
Let $F(b)$ be the supremum of the full variation distance between
their time-one phase laws. Equivalently test just finite dyadic
choices of the two endpoint jump intensities as in
[Part O](research/2026-12-13-characterization/proof/overlap.pdf).
The estimate holds **exactly when $F(1)<2$**. On failure $F(b)=2$
for every $b>0$. The fixed-spacing test is continuous in order and bounds.

[Parts S](research/2026-12-13-characterization/proof/spatial.pdf)
and [L](research/2026-12-13-characterization/proof/scales.pdf) identify
the sharp modulus and give the limiting exponent
$\beta_*=\lim_{b\downarrow0}\log\max\{b^{2s/(1+2s)},F(b)\}/\log b$.
[Part C](research/2026-12-13-characterization/proof/continuity.pdf)
shows every strictly smaller positive exponent works locally uniformly.
These are variational tests. A finite sample of rules cannot certify
a uniform upper bound. See the [written reviews](research/2026-12-13-characterization/audits/author_review.md)
and [summary](SUMMARY.md) for evidence and assumptions.

## Parameter ranges

* The [new sufficient condition](research/2026-12-13-characterization/notes/contrast_new.md)
  $R=\Lambda/\lambda\le257/256$ works at all orders and in all dimensions.
  The estimate constants and exponent can depend on the tuple.
* [Small orders](research/2026-12-13-thresholds/notes/uniform_zero.md)
  $0<s\le1/(8192R)$ and a [neighborhood of one](research/2026-12-13-thresholds/notes/nearone_new.md)
  for fixed $d,R$ are good. The [counterexample](research/2026-12-13-order-transition/proof/order_transition.pdf)
  covers any compact subinterval of $(0,3/4)$ for sufficiently large fixed $d,R$.
  There is no single transition in general.
* At each order, goodness is exactly $R<R_c(d,s)$, possibly with infinite threshold.
  The [threshold theorem](research/2026-12-13-thresholds/proof/thresholds.pdf)
  and [one-sided search](research/2026-12-13-thresholds/proof/finite_tests.pdf)
  locate the extreme bad orders if the compact failure set is nonempty.

## What remains open

Is $\{s:F_{d,s,1,R}(1)=2\}$ always an interval when nonempty?
This is quasiconvexity of $R_c(d,\cdot)$. [Pointwise interpolation](research/2026-12-13-thresholds/notes/interpolation.md)
fails. [A common profile](research/2026-12-13-characterization/notes/connected.md)
with a fixed positive gap at small scale can cover only a logarithmically
shrinking order range. Next compare **separately optimized** terminal
tests across three orders, or separate two bad ranges by a verified good one.
[Two-pulse constraints](research/2026-12-13-characterization/notes/allorders.md)
limit extensions of the existing decoder beyond $3/4$. They leave
general validity there open.
