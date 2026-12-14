# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · Finite certificates and order dependence**  
[Guide and four proofs](research/2026-12-13-shape/proof/paper.pdf) ·
[Checkpoint](checkpoint.md) · [Source index](research/2026-12-13-shape/SOURCE_INDEX.md)

The [exact problem](docs/research/TARGET.md) asks for a uniform interior
Euclidean Hölder estimate for bounded classical solutions with measurable
kernels even in the velocity increment. The general assertion is false.
For fixed $d,s$ the [threshold theorem](research/2026-12-13-thresholds/proof/thresholds.tex)
gives validity exactly at $1\le R=\Lambda/\lambda<R_c(d,s)$.

## Computing the criterion

Let $P_d(s,R)$ be the infimum of terminal phase common mass in
[O](research/2026-12-13-characterization/proof/overlap.tex) at bounds $1,R$.
Start at rest at $0,e_1$, observe at time two and use one common rule.
Goodness is equivalent to $P_d>0$. [Part C](research/2026-12-13-shape/proof/certificate.tex)
gives a finite certificate at every good tuple and computes $P_d$ to
arbitrary absolute accuracy. Exact zero may remain undecided.
The increasing computable lower bounds
$1+\int_1^{j+1}\min(1,jP_d(s,r))\,dr$ tend to $R_c$.
[Part B](research/2026-12-13-shape/proof/rate.tex) bounds the annular
overlap on $[1/N,N]$ by $C/\log N$ at failure.

## Explicit bounds

The [improved linear test](research/2026-12-13-shape/proof/addon.md)
gives validity for $s(2R-3)\le26/25$, including equality.
All orders work through $R=2.02$ in every dimension, and through
$2.17830,2.09363,2.06787$ respectively in dimensions $1,2,3$.
[All finite ratios work](research/2026-12-13-order2/proof/entropy2.md)
when $d(1-s)\log(\max(32,2d+1))\le1/4000$.
[Failure at large contrast](research/2026-12-13-order2/proof/paper.pdf)
holds on compact subintervals of $(0,8/(5+\sqrt{89}))$ in every
dimension and of $(0,(5d-1)/(6d+2))$ for $d\ge2$.

## What remains

Is the compact set of bad orders connected when nonempty?
[One computable pattern](research/2026-12-13-shape/proof/effective.md)
detects the full bad set. But [individual patterns](research/2026-12-13-shape/proof/inverse.tex)
can fail at just two orders. Interpolating arbitrary fixed coefficients
or [terminal tests](research/2026-12-13-shape/notes/interpolation.md)
therefore misses the optimization. If $s_1<s_2<s_3$ and the outer orders
fail at $R$, B bounds $P_d(s_2,R')\log(R'/R)$ for $R'>R$ by
$C\min(s_2-s_1,s_3-s_2)$. To finish, prove it vanishes or exhibit a
positive instance. Next test a common intermediate annulus using both
outer optimized signed occupations in the [defect formula](research/2026-12-13-shape/proof/dual.md),
charging only disagreement of their conditional actions.

## Integrated branch records

The [14 December branch integration](docs/research/integration-2026-12-14/README.md) includes the
independent simplex-reserve notes and audits, with exact archived navigation
and a source-tree snapshot for all four research branches.
