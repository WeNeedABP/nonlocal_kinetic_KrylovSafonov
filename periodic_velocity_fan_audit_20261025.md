# Whole review of the periodic velocity and lattice-fan budget

Reviewer: `/root/backward_coupling`. Date: 2026-10-25.

Complete frozen source reviewed:
`periodic_velocity_fan_budget_20261025.md`, Git blob
`7f5d1e6fe1dd7764428e656f680ba3cb0093de96`.

**Verdict: NO_GAP_FOUND for PVB1–PVB4 in their stated actual-process scope.**
This is an auxiliary result using the full all-scale lower bound. It is not a
general projected occupation estimate or a proof of the target. This written
review is not formal verification or external expert certification.

## Provenance and dependencies

I read the whole PVB candidate, reconstructed its estimates, and reread the
complete `velocity_slab.md` including the load-bearing VS1 proof at frozen
blob `3f65b913c359299715b94c7002dc9d2f8d9a5619`. I also independently
reconstructed the bounded reciprocal-velocity test used in PVB2, so its use
does not depend on an unexamined appeal to AP1. I previously whole-reviewed
FVA and received PVB's purpose from its author. I did not write PVB.

## A1 — Power barrier and periodization

VS1's negative second-difference part is bounded by
`C Lambda (rho+|y|)^(p-sigma)` uniformly as p approaches sigma from below.
The positive large-jump tail has coefficient comparable to
`lambda/(sigma-p)`. Taking p sufficiently close to sigma makes it dominate
at arbitrary fixed ellipticity ratio. Thus the exponent kappa is strictly
positive and structural; no coefficient regularity or near-equality of
lambda and Lambda is introduced.

For the periodic modification, at a base within `1/16` of an integer the
modified and original profiles agree on a full `1/16` neighborhood. The
generator difference is therefore a tail integral, uniformly bounded by
the integrability of `1+|w|^p` against the stable tail. At bases farther from
integers, the second derivatives in a fixed local neighborhood are uniformly
bounded in rho, and the profile is globally bounded. The small- and large-
jump estimates give a uniform absolute generator bound there. These two
regions prove PVB1.3 with a fixed additive constant.

Scaling by lattice spacing l multiplies the generator by `l^(p-sigma)`.
Since p-sigma=-kappa, this gives exactly
`c(r+dist(v,lZ))^(-kappa)-C l^(-kappa)`; no lattice count appears. The
periodic function is smooth and bounded for each positive r,l, its generator
is bounded, and its oscillation is `O(l^p)`. Stopped Dynkin therefore gives
PVB1.1 after multiplying by r^kappa. The trivial bound covers the larger
allowed ratios r/l. No velocity moment or endpoint overshoot bound is needed
because the test is bounded globally.

## A2 — Spatial primitive and nonresonant slopes

A periodic cutoff b of support width `O(rho)` per spatial cell has mean
`O(rho/h)`. Its mean-zero primitive H can be normalized with
`||H||_infinity<=C rho`: its total positive derivative on a period is bounded
by the integral of b. This estimate is independent of the spatial period.

For `g_r(z)=chi(z/r)/z`, smoothness near zero is supplied by the cutoff.
Scaling gives `||g_r||<=C/r` and `||g_r''||<=C/r^3`. Splitting centered
second differences at |w|=r yields

`|L_K g_r| <= C Lambda[r^(-3)r^(2-sigma)+r^(-1)r^(-sigma)]`

`=C Lambda r^(-1-sigma)`.

For slope a, the test `H(x-at)g_r(v-a)` is bounded. Its transport derivative
is exactly `(b(x-at)-m)chi((v-a)/r)`, which is bounded even when v is
unbounded. Its collision derivative is `H L_K g_r`. The endpoint and
generator bounds therefore give PVB2.3 without any spatial-flow Jacobian or
coefficient differentiation.

When `dist(V,kZ)>=2r`, every listed velocity cutoff equals one. Any point
belonging to a fan strip is then counted by at least one nonnegative term of
the slope sum. Otherwise the periodic velocity band captures it. There are
`O_R(1/k)` slopes because k<=1. PVB1 applies to band width2r since
`r<=k/16`. The stated three terms of PVB2.1 follow exactly.

## A3 — Optimization and the FVA geometry

Set `z=rho/k^(2+sigma)`. For small z choose
`r/k=z^(1/(1+sigma+kappa))`. This is in the permitted range after fixing a
structural threshold on z. The collision contribution becomes
`z(r/k)^(-1-sigma)`, while the periodic velocity contribution is at most
`2(r/k)^kappa`. The endpoint reciprocal term is no larger than the collision
term since r<=1. Thus both main terms have exponent
`kappa/(1+sigma+kappa)`. If z is not small, the trivial bound by one supplies
the same claimed inequality after increasing its constant.

For the FVA parameters, the area term has power
`h^(1+sigma)/(h h^(sigma/2))=h^(sigma/2)`. The optimized term has input

`rho/k^(2+sigma)=C_* h^(1-sigma^2/2)`.

Both exponents are positive for `0<sigma<1`. Time translation to `[3,4]`
is harmless because the bound is uniform in the initial state and in
predictable coefficient dependence. One conditions on the incoming sigma-
field and applies the actual stopped-process estimate on that unit window;
paths already stopped contribute zero. Restricting the fan to a fixed box
only decreases occupation.

## Exact remaining limitation

The proof does use every small scale through the periodic VS1 barrier. It
therefore validly distinguishes the full-class problem from FVA's one-annulus
counterexample. The conclusion concerns a prescribed finite lattice of
slopes and a prescribed periodic family of strips. Its right side is not a
function only of the receiving set's Lebesgue measure. No efficient cover of
an arbitrary Borel set by such fans is provided or inferred, and the target
Holder estimate remains unresolved.
