# Root audit of LAR36 — logarithmic bad time and risk concentration

21 November 2026 UTC. Reviewer: `/root`.

**NO_GAP_FOUND in the stated actual-law and conditional scope.** Complete
source reviewed: `../notes/particle_pathwise_log_age_activity_and_risk_escape.md`,
Git blob `f4d077563fd7b46a5d47356ca8e95e0cfd034c41`. This is a written
check, not formal verification or a proof of the unrestricted target.

The source distinguishes two different measures correctly: the fixed
original probability on entire paths, and the changing risk density on
that probability. Its argument does not identify them.

## Pathwise estimate

A finite cadlag height on a compact strip has a bounded range on each
path. A fixed strictly positive continuous g therefore has a positive
minimum on that random range. Finite expected integrated square activity
implies finite integrated activity almost surely, so the relative integral
`J=integral a/g` is finite almost surely. This does not imply finite E J.

At every point of the bad event, `1/(T-t)<a/(gamma g)`. Its integral proves
L3 directly. Null sets in the predictable activity representative cause no
problem: the conclusion is an integral statement. A fixed deterministic
terminal time is sufficient for all later comparisons; no anticipative
control or stopping-time trace is inferred.

## Correct risk normalization and truncation

Under the mixture of the two original path laws, multiplication by the
total original mass m gives exactly the Euler integral of the two source
measures. Hence `E R_h=1` and the bad expectation is `D_bad/D`, with the
SAME total-population Brier first variations. Re-fitting the classifier
after selection would invalidate this equality, and is not done.

For fixed K, the normalized logarithmic-time integral of
`R_h 1_bad 1_(R_h<=K)` is at most K times the original pathwise bad-time
fraction. That fraction tends to zero almost surely by L3 and is at most
one. Bounded convergence applies without any expectation bound on J.
Uniform integrability pays the remaining part, with N sent to infinity
before K. Thus L5 follows from its explicit additional premise.

## Conditional comparison and necessary escape

With `D_bad=pi D` and `M_bad<=m`, division of the exact bad entropy by D
gives `pi L+pi log(1/pi)`, bounded by `pi L+1/e`. The true decreasing-age
characteristic satisfies `dt=h d tau`. Dividing the FSP inequality for
L by L yields exactly L7; its source is a physical-time term and retains
the factor h. Favorable singular changes increase D and decrease L, so
they preserve this integrated upper comparison.

The genuine fine lower bound `L>=c exp(nu tau)` makes
`L^(eta-1)`, `1/L`, and h integrable. Integration gives L9. A zero
Cesaro average of pi then contradicts `log L>=nu tau+O(1)`. Conversely,
without that average estimate the latter inequality forces L10. For each
fixed K the bounded-density part of that average still vanishes, proving
the asserted escape into arbitrarily large risk densities.

The exact unresolved input is the exclusion or payment of this moving
concentration, together with the separately stated complete native balance
and all actual faces. Finite total activity, unit mean of R_h, or ordinary
source tightness alone supplies no such exclusion. LAR36 correctly leaves
that obligation open.
