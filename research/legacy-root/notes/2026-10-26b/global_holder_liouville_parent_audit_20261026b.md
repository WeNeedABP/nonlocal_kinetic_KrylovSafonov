# Independent audit: global Holder viscosity Liouville and order openness

Audited source: `global_holder_viscosity_liouville_near_two_20261026b.md`,
Git blob `ca7835d60e0cd05002a15c3d3d10de8bf4a5c1e0` (GVL).
Verdict: **NO GAP FOUND**, relative to the stated local viscosity
Liouville input VP, itself separately audited and explicitly dependent on
the identified Hao--Zhang diffusion/geometric results.

The formulation was suggested by this reviewer; the source's complete
proof was reconstructed independently. It does not claim an estimate for
arbitrary continuous viscosity functions.

## GVA1. Global normalization

A nonconstant function with finite global Holder seminorm has a finite
positive seminorm H. A pair attaining at least half its supremum exists,
even if no maximizing pair exists. Ordering the later point as center
ensures the entire rescaled ancient halfspace remains in the original
domain. Positive amplitude division and kinetic dilation preserve both
extremal inequalities exactly.

The resulting global seminorm is at most two, the center value is zero,
and the second normalized value has absolute size one at distance one.
Varying-order distances have a common local Euclidean modulus when the
orders stay in a compact positive interval. Thus the point gap and the
global growth survive subsequential local uniform convergence, without
any derivative assumption or smooth approximation theorem.

## GVA2. Both limits

At a common-time, common-position velocity increment the global seminorm
even gives the sharper bound `|delta_w^2 u_n|<=4|w|^alpha`. In particular
the growth-tail bound used in the source is valid uniformly.

For orders tending to two, every fixed exterior velocity tail is killed
by the factor `(2-sigma_n)`, while the smooth patched test gives the
angular local matrix family with constants `|S^{d-1}|lambda/(2d)` and
`|S^{d-1}|Lambda/(2d)`. The local Pucci Liouville theorem contradicts the
preserved pair. Therefore a structural near-two band has the stated
global viscosity Liouville property.

For orders tending to a fixed `sigma_infinity` strictly above alpha and
strictly below two, the tails are uniformly integrable instead of
vanishing. On a patched test ball the bound is `C|w|^2`; on the large
tail it is `C|w|^alpha`. These provide dominated convergence on both
ends. Local uniform convergence handles intermediate annuli, including
the moving contact points and their velocity increments. Both extremals
therefore pass to the limiting positive order.

The normalized limit is a nonconstant global `C^alpha` witness at that
order. This proves closedness of the bad-order set and **openness** of
the good-order set. It provides no closedness of the good set and hence
no continuation to every order. At a lower endpoint of its component
containing two, membership outside the good set means that an admissible
global witness exists; it does not contradict the already proved
near-two theorem.

## GVA3. Local consequence and exact scope

The weighted local argument applies whenever the individual seminorm is
finite on the compact neighborhood used for selection (including the
chosen top trace). For orders in a compact subset of the good set, the
same normalized-pair compactness and fixed-order stability yield the
stated local estimate. When using classical functions at an order below
one, finiteness follows from `alpha<min(1,sigma)`, which holds on the
specified order interval `(alpha,2)`; no false Lipschitz-in-kinetic-
distance assertion is needed.

The logarithmic example correctly shows why coarse truncated-seminorm
control and continuity alone do not furnish this compactness. It is only
an argument diagnostic and is not an admissible PDE counterexample.

The exact remaining obligation for arbitrary continuous viscosity
functions is a genuine approximation or compactness theorem. The exact
remaining obligation for all-order continuation is exclusion of critical
orders, with a suitable positive exponent. Neither is supplied by this
audit or by GVL.
