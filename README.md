# Nonlocal kinetic Krylov–Safonov research

**13 December 2026 · Failure around $s=1/2$ in every dimension.**
[Paper and two-page guide](research/2026-12-13-order2/proof/paper.pdf) ·
[Checkpoint](checkpoint.md) · [Source index](research/2026-12-13-order2/SOURCE_INDEX.md)

The [exact problem](docs/research/TARGET.md) concerns a uniform interior
Euclidean Hölder estimate for bounded classical solutions with measurable
kernels even in the velocity increment at each sender. The unrestricted
assertion is false. For fixed $d,s$, the [threshold theorem](research/2026-12-13-thresholds/proof/thresholds.tex)
gives the exact criterion $R=\Lambda/\lambda<R_c(d,s)$. A finite critical
ratio itself fails.

## Where the critical ratio is finite

The new [one-dimensional proof](research/2026-12-13-order2/proof/recovery.pdf)
and [aligned forecasts](research/2026-12-13-order2/proof/forecast.md)
give failure throughout $0<s<8/(5+\sqrt{89})$ at sufficiently large contrast.
A single finite ratio suffices on each compact subinterval, simultaneously
for all $d\ge1$. In particular take $[1/4,11/20]$. The examples have
zero source and violate every uniform modulus.

The [higher-dimensional construction](research/2026-12-13-order2/proof/restarts.md)
gives $0<s<(5d-1)/(6d+2)$ for $d\ge2$, again uniformly on compact
subintervals at fixed dimension. The upper endpoints start at $9/14$
and $7/10$ and increase to $5/6$. For absolute $C$ the new upper bounds
on $\log R_c$ are
[$Cs^{-4}\log(2/s)$](research/2026-12-13-order2/proof/uniform.md)
through $11/20$ with the forecast extension and [$Cs^{-2}$](research/2026-12-13-order2/proof/growth.md)
through $3/5$ in $d\ge2$.

## Where the estimate holds

All finite ratios work for $d(1-s)\log(\max(32,2d+1))\le1/4000$ by
the [four-level entropy comparison](research/2026-12-13-order2/proof/entropy2.md).
The [earlier tests](research/2026-12-13-entropy/proof/paper.pdf) include
$s(2R-3)\le1$ or $R\le2+1/600$ in every dimension. Constants in the
estimate may depend on the full tuple.

## What remains open

At fixed $d,R$ failure is a compact subset of $(0,1)$. At large $R$
it has a component containing $1/2$ whose left endpoint tends to zero
as $R$ increases. The exact numerical threshold, largest all-ratios
interval and connectedness remain open. [Interpolating a fixed residual](research/2026-12-13-thresholds/notes/interpolation.md)
does not control separately optimized rules. Next compare the optimal common mass of two position laws at three
orders, using the [overlap criterion](research/2026-12-13-characterization/proof/overlap.tex).
The desired implication is that positive overlap at the middle order
forces it at one of the outer orders. The [audit record](research/2026-12-13-order2/audits/author_review.md)
gives the scope and the correction for unused clock points.
