# Weak characteristic confinement: source gain and escape loss

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: checked diagnostic of one proposed parameter improvement.
It complements `subcritical_large_velocity_confinement_test_20261027a.md`.
No impossibility theorem for other methods and no PDE counterexample is
claimed.

Replace the WCE weight `alpha Psi` by `epsilon alpha Psi`, where
`0<epsilon<1`, retaining the same characteristic confinement of order
`q<min(1,sigma)` and time term `t^2`. Let `alpha<=alpha_0`, and write
`a=1/q+1/2`, so WCE coercivity gives a phase radius
`R<=C(1+Psi)^a`. At any competitor whose weighted oscillation ratio
is at least one,

\[
 \epsilon\Psi\leq\frac{\rho^\alpha-1}{\alpha}
       \leq C(1+\Psi)^{a\alpha_0}\log(2+\Psi).
\]

Hence for each fixed epsilon all maximizing points remain compact,
but the bound can grow polynomially in `epsilon^{-1}`. More precisely,
for every `delta>0` with `a alpha_0+delta<1`,

\[
 1+\Psi_*\leq C_\delta
       \epsilon^{-1/(1-a\alpha_0-\delta)}.                 \tag{WES1}
\]

The ordinary pair-envelope source is bounded on a neighborhood of its
maximizing time by

\[
 C\epsilon\alpha(1+|t_*|+|t_*|^\sigma),\qquad
 |t_*|\leq\sqrt{\Psi_*}.
\]

For sufficiently small fixed `alpha_0` and `delta`, depending on
`2-sigma`, the quotient of this source by alpha tends to zero with
epsilon. Thus weakened confinement really can improve the unscaled
near-extremal collision budget. This is not merely a formal cancellation.

The missing uniformity is spatial/velocity escape. Even at a fixed
bounded time, a power-q confinement permits a phase displacement of
order `epsilon^{-1/q}` up to logarithms. If the physical separation
of the chosen high and low contacts is `r_epsilon`, rescaling it to
one multiplies a source or compensated collision deficit by
`r_epsilon^sigma` (and divides by the normalized oscillation, which
is bounded below here). Because `q<sigma`, a nominal source gain of
order epsilon cannot dominate the allowed factor
`epsilon^{-sigma/q}`. The estimates above therefore supply no small
normalized deficit at separation one.

If a separate argument bounded the chosen separation while epsilon
decreased, this route could become useful: translate the contacts,
use fixed-positive-exponent compactness, and examine a globally
extremal bounded limit. WCE alone does not provide that bound, and
global translation of the confinement center does not change the
relative separation. The escaping-separation branch must be handled
before claiming a strong-maximum-principle contradiction.
