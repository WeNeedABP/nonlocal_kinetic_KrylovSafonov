# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · Explicit sufficient conditions.**
[Read the 22-page paper and parameter chart](research/2026-12-13-explicit/proof/explicit.pdf)
or start with the [checkpoint](checkpoint.md) and [index](research/2026-12-13-explicit/SOURCE_INDEX.md).
The [original problem](docs/research/TARGET.md) asks for a uniform interior Euclidean
Hölder estimate with measurable increment-even kernels. It fails in general.

## A test using just the order, dimension and ratio

Write $R=\Lambda/\lambda$. The estimate holds, including equality, if

$$
 R\le\max\left\{\frac56+\frac{2}{3s},\
              \frac12+\frac1{10d(1-s)}\right\}.
$$

* The [covariance proof](research/2026-12-13-explicit/proof/covariance.tex)
  with the [opposite translation improvement](research/2026-12-13-explicit/proof/pairing.tex)
  requires $s(6R-5)\le4$. Thus $R=2$ works through $s=4/7$ in every dimension.
* The [directional entropy proof](research/2026-12-13-explicit/proof/directional.tex)
  requires $5d(2R-1)(1-s)\le1$. For $R=2$ this includes $s\ge1-1/(15d)$.
* **Every order works for $R\le3/2+1/(15d)$**. Page 2 gives the exact
  intersection, about $1.56881$ in dimension one. The exponent and constant
  may depend on the full fixed tuple. See the [reviews](research/2026-12-13-explicit/audits/author_review.md)
  for the classical convention and the exact arithmetic checks.

## How much remains undecided

Failure requires $4/(6R-5)<s<1-1/[5d(2R-1)]$. Membership in this
interval alone does not imply failure. By [openness](research/2026-12-13-thresholds/proof/thresholds.pdf)
the critical ratio $R_c(d,s)$ is strictly above the displayed sufficient bound.
The [counterexample](research/2026-12-13-order-transition/proof/order_transition.pdf)
covers any compact subinterval of $(0,3/4)$ for sufficiently large fixed $d,R$.
There is no single transition in order in general.

The [exact characterization](research/2026-12-13-characterization/proof/characterization.pdf)
uses two particles at rest at $0,e_1$ under one common rule. Goodness
is equivalent to their time-one laws having uniformly positive common
mass. Equivalently observe position at a recorded uniform time on $[1,2]$.
The proof also gives a variational formula for the optimal exponent.
The [finite tests](research/2026-12-13-thresholds/proof/finite_tests.pdf)
give nested outer sets for the bad orders.

Does the bad set have to be an interval when nonempty?
[Pointwise interpolation](research/2026-12-13-thresholds/notes/interpolation.md)
fails, and a [single shrinking profile](research/2026-12-13-characterization/notes/connected.md)
cannot support a fixed gap at separated orders.
Next try a three-order comparison of separately optimized common masses.
To sharpen the sufficient region, first track the slack in the large-jump
pairing bound before replacing the square root by its tangent.
