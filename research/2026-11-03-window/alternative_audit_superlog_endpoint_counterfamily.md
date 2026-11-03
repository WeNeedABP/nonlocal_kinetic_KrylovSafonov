# Independent audit of the superlogarithmic endpoint counterfamily

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.

**Verdict: NO_GAP_FOUND.** The complete frozen target is
`communication_superlog_kato_endpoint_counterfamily.md`,
`6e345b837e1a343e6c58819641a36d34bfab201c` (SKE).
The full radial predecessor and its actual PDE/Kato scope were
independently checked in
`alternative_audit_radial_endpoint_counterfamily.md`,
`2b7490434d7d1919da48599c2d249961e59d4deb`.

## 1. The growing envelope preserves the residual estimates

For `A(L)=exp(c(log L)^2)`, direct differentiation gives
`A'/A=2c log(L)/L`; its first two logarithmic derivative ratios
are bounded and tend to zero. The fixed smooth extension affects
only a compact range. Thus the regularized radial profile has the
first two derivative bounds in SKE3, remains smooth for each
positive regularization, and has uniformly bounded amplitude.

The near-amplitude issue is correctly retained. On a sufficiently
small fixed core, `A'/A<=sigma/2`, hence
`rho^sigma A(log(e/rho))` increases with `rho`. This controls
receivers closer to zero in the intermediate mark region.
The same logarithmic derivative bound gives the exact comparison
`q^(-m)A(L+log q)<=A(L)` for `m>=sigma/2`, which pays the
compact bump's far generator tail. The fixed core can be chosen
so this bound holds on all the finitely enlarged near ranges
used by the mark split.

For the signed far radial integral, integration by parts gives
a boundary term of size `A(1+Y)` and an integral bounded by
`int A'=A(1+Y)-constant`, since the envelope is eventually
increasing. This proves the single-envelope bound
`C A(L_rho)` without falsely bounding the absolute oscillatory
integral by that quantity. Translation and regularization cost
`C rho^2 int_(4rho)^c s^(-3)A(L_s)ds`, also at most
`C A(L_rho)`. The actual diagonal departure term is of this
same order. The exterior residual remains uniformly bounded
because all derivatives away from zero and all data amplitudes
are uniformly bounded.

## 2. The response genuinely dominates the residual

Set `U=a log(1/rho)` and take the final logarithmic interval
of length comparable to `U/log U`. On that interval the change
of `log A` is bounded: its derivative is `O(log U/U)`.
The envelope is therefore comparable below to its endpoint
value `A(1+U)` there. The interval contains a growing number of
full sine periods, so its integral of `|sin|` is at least a
fixed multiple of its length. This proves the lower response

    c_a [L_rho/log L_rho] A(aL_rho+1-a).

The complete nonzero departure and bump terms are still present
and have absolute size `C rho^[sigma(1-a)]A(L_rho)`.
The translated/regularized background error is
`C rho^[2(1-a)]A(L_rho)`.

Expanding the two squared logarithms gives

    A(L)/A(aL+1-a) <= C_a L^gamma,
    gamma=2c|log a|<1.

Therefore each error is smaller than the response, uniformly
after reducing the one fixed core, and the residual/response
ratio is at most `C_a log(L) L^(gamma-1)`, which tends to zero.
This justifies every fixed strict ellipticity reserve. The
denominator is the FULL profile response, so its position
dependence and nonzero annular mean cause no omitted equation
term.

## 3. Exact admissibility, normalization and the failed moduli

The exact correction `k=a0+(G/J)H` retains the original full
stable floor, mark evenness and bounded contrast. Its source
is zero inside the fixed core and is the uniformly bounded
uncorrected residual outside. The profiles are smooth and
defined for every exterior velocity. The argument is an explicit
classical PDE construction, not a surrogate stochastic process.

The bounded correction and annular lower radius give quadratic
action at most `C rho^(-a sigma)`. With `a sigma<d` and `a<1`,
the same fixed additive reference has the uniform restart Kato
bound `B u^(1-a)<=B u^theta`. Constants and the core are fixed
throughout the varying-regularization family.

The two test positions have the exact endpoint quotient
`2 pi^(-sigma/(1+sigma)) A(log(e/r))`. Dividing by any fixed
power of `log(e/r)` still leaves a divergent quantity. The
subpower-in-`r` growth remains compatible with every strict
subendpoint theorem.

The final fixed kinetic dilation is lawful because the family
is globally defined in position and velocity with globally
bounded forcing and is stationary in time. The transformed
action is `ell^sigma b(ell^(1+sigma)x,ell v)`, so reference
scaling gives budget `B ell^(sigma theta)`. Choosing one fixed
dilation makes it at most one. Dividing both the profile and
forcing by one fixed bound makes their data norm at most one
without changing the row. The test distance and endpoint
quotient acquire only fixed factors; logarithmic shifts do
not affect the asserted divergence.

Thus every fixed logarithmic-power correction to the kinetic
endpoint fails uniformly even with normalized data and a
unit power-Kato budget, in every dimension and every order.
No optimal constant in the squared-log-log growth type, no
failure at a strict subendpoint, and no counterexample to the
authoritative some-positive-exponent target is inferred.
