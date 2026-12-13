# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · A ratio above two at every order.**
[Paper and parameter chart](research/2026-12-13-entropy/proof/paper.pdf) ·
[Checkpoint](checkpoint.md) · [Source index](research/2026-12-13-entropy/SOURCE_INDEX.md)

The [original question](docs/research/TARGET.md) concerns interior Euclidean
Hölder estimates for bounded classical solutions with measurable jump
kernels even in each velocity increment. The unrestricted assertion is
false. For each $d,s$ the good ratios are exactly $1\le R=\Lambda/\lambda<R_c(d,s)$
by [the threshold theorem](research/2026-12-13-thresholds/proof/thresholds.tex).
The exponent and constant may depend on the full tuple.

## Two explicit results

The [linear test](research/2026-12-13-entropy/proof/linear.tex) proves
the estimate in every dimension if either

$$
 s(2R-3)\le1 \qquad\text{or}\qquad R\le2+\frac1{600}.
$$

The proof uses [unequal Gaussian factors](research/2026-12-13-entropy/proof/newlower.md)
and a [variance bound for absolute Gaussian quadratics](research/2026-12-13-entropy/proof/angular.tex).
With the earlier [high-order bound](research/2026-12-13-endpoint/proof/clean.tex)
this covers every order through $2+2/(15d)$. The exact crossing
on page 2 covers $2.15545$ in dimension one and $2.04685$ in dimension three.

Independently the [entropy theorem](research/2026-12-13-entropy/proof/entropy.tex)
proves, with $D=2d+1$,

$$
 0<(1-s)D\log D\le10^{-8}\quad\Longrightarrow\quad R_c(d,s)=+\infty .
$$

A logarithmic Gaussian comparison controls excess mass across many scales,
improving the earlier sufficient width from order $1/(D^2\log^3 D)$
to order $1/(D\log D)$. The interval is independent of the ratio.
See the [audits and exact checks](research/2026-12-13-entropy/audits/author_review.md).

## What remains open

The [counterexamples](research/2026-12-13-order-transition/proof/order_transition.pdf)
cover any compact interval inside $(0,3/4)$ for sufficiently large fixed
$d,R$. The [exact two-particle test](research/2026-12-13-characterization/proof/overlap.tex)
optimizes common mass over rules. The explicit numerical boundary, the
largest all-ratios interval and connectedness of the failure set at
fixed $d,R$ remain open.

Next try to charge the cost of the logarithmic comparison to the
matrix changes at each intermediate scale. The current proof charges
the full discrepancy over an interval of logarithmic length of order
$\log D$. For connectedness, compare three separately optimized rules.
A [single shrinking profile](research/2026-12-13-characterization/notes/connected.md)
and [direct interpolation](research/2026-12-13-thresholds/notes/interpolation.md)
do not transfer the required gaps.
