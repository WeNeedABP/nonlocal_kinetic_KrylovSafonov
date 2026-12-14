# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · Every finite ellipticity ratio works close enough to one, at fixed dimension.**
[Read the 20-page paper and parameter chart](research/2026-12-13-endpoint/proof/ranges.pdf),
[checkpoint](checkpoint.md) or [source index](research/2026-12-13-endpoint/SOURCE_INDEX.md).
The [original question](docs/research/TARGET.md) asks for interior Euclidean
Hölder regularity of bounded classical solutions with measurable kernels
even in each velocity increment. The unrestricted assertion is false.

## A full interval of ratios

Write $R=\Lambda/\lambda$, $D=2d+1$. The [new theorem](research/2026-12-13-endpoint/proof/endpoint.tex)
proves

$$
 0<1-s\le\frac{10^{-22}}{2D^2(\log D)^3}
 \quad\Longrightarrow\quad R_c(d,s)=+\infty .
$$

The order interval is independent of the ratio. The exponent and constant
may depend on the full tuple. The very small width is sufficient. A positive
matrix measure from the jumps controls how often an adaptive cell can carry
too much mass. The proof uses the [position projection](research/2026-12-13-explicit/proof/directional.tex)
and [two-particle criterion](research/2026-12-13-characterization/proof/overlap.tex).

## Practical bounds

The estimate also holds, including equality, if

$$
 R\le\max\left\{\frac56+\frac{2}{3s},\ \frac34+\frac1{3d(1-s)}\right\}.
$$

The [first branch](research/2026-12-13-explicit/proof/pairing.tex) and
the [new addendum](research/2026-12-13-endpoint/proof/clean.tex) give
every order for $R\le3/2+8/(27d)$. The precise crossing covers $1.80705$
in dimension one. The [moving covariance argument](research/2026-12-13-endpoint/proof/gramian.md)
also gives $d(1-s)(57R-20)\le20$ and a stronger unrounded criterion.
See the [reviews and correction](research/2026-12-13-endpoint/audits/author_review.md).

## What remains open

By [the threshold theorem](research/2026-12-13-thresholds/proof/thresholds.tex)
the good ratios are exactly $1\le R<R_c(d,s)$. The exact common-mass
test still optimizes over particle rules. The [counterexamples](research/2026-12-13-order-transition/proof/order_transition.pdf)
cover any compact subinterval of $(0,3/4)$ for sufficiently large fixed
$d,R$. The largest all-ratios interval and the numerical boundary in
general are unknown. The bad set at fixed $d,R$ need not touch either
endpoint. Whether it must be connected remains open.

Next try an entropy bound for the whole distribution of child masses,
in place of discarding every unusually dense cell. For connectedness,
compare three separately optimized common masses. The
[single profile](research/2026-12-13-characterization/notes/connected.md)
and [direct interpolation](research/2026-12-13-thresholds/notes/interpolation.md)
approaches fail to transfer the required gaps.
