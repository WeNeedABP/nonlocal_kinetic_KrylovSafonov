# Root audit of adaptive folded regularization

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: `notes/adaptive_folded_regularizer_weighted_coefficient_clock.md`,
Git blob `b4d19cf9b8bcf35e523ff9db8639d5b13b267750` (AFR v2).
The earlier source `d85bc1f465f6e9be7e433db7273b39e66904d8e4` is preserved
in `versions/`. Root requested the local-score and neighborhood corrections
incorporated in v2; this provenance is explicit.

Verdict: **CHECKED as a conditional same-law clock and a frozen method
obstruction.** No full likelihood comparison, native overlap or target
resolution is established.

## Calculation checked

The scale-normalized weight `r_R=R^sigma min(|w|^2/R^2,1)` has the stated
integral independent of R, by separate radial integration below and above
R. The adaptive row remains pointwise even with the displayed structural
bounds. The standard folded comparison with denominator `c G r_R` gives
the error `Lambda c G J/4` after the generator's factor one half. The
fold remainder retains the favorable `lambda/2` coefficient. Thus the
same increasing clock pays full original curvature, with the source and
Lyapunov terms exactly as in AFR4--5.

Because `G>=alpha` on the retained localization and true-exit passage,
the nonnegative integrating-factor supermartingale gives
`E exp(A_T)<=C0 exp(B_T)`. This requires the actual same-law premises in
AFR1; no old deterministic-epsilon process is silently reused. The
inequality `psi(a)^2<=|a|`, followed by the curvature clock, proves AFR7.
The Hellinger constant in AFR8 follows from `q,m>=lambda/2` and division
by the lower bound for `r_R` on the indicated annulus. Its time multiplier
cannot be discarded.

At copy radius `R=tau^(1/sigma)`, the local relative second-score bound
and the weight introduce `1/(c tau)`. This is only a scale calculation;
conditional priors and the outer marks remain additional obligations.
Choosing `c=c*/tau` leaves exactly the logarithmic integrating-factor
cost in AFR10. No uniform zero-floor exponential estimate results.

The scaled FRC diagnostic uses the genuine kinetic density and frozen
three-atom prior. Its adaptive row contrast remains nonzero on a fixed
small rescaled mark annulus, while `A_H/G` stays bounded. At the central
readout the paired posterior increment is quadratic and its negative
square is quartic. A nearby readout has a quadratic square contribution
proportional to its squared distance from the center; fixing the mark
annulus first and then shrinking that neighborhood preserves a positive
lower bound. The stable mark measure then contributes `rho^(-sigma)=1/tau`.
The original source/transport budget over a time interval is not small
in this diagnostic, and the source does not claim otherwise.

## Corrections retained

The v1 global assertion `|delta_w^2 u|<=C min(|w|^2/R^2,1)u(1-u)` was
too strong: a large translation can move a tiny posterior to order one.
V2 restricts it to each bounded rescaled mark range and leaves the outer
receiving comparison open. V2 also distinguishes the exact central
quartic negative square from the additional nearby quadratic term.
These corrections do not change the weighted-action formula or the
stated frozen obstruction.

The exact target remains unresolved.
