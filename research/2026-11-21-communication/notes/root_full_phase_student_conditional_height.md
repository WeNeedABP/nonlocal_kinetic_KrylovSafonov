# FCH36 — A full phase conditional height estimate when sigma exceeds d

21 November 2026. Author: `/root`.
**Auxiliary actual-law theorem; independent review requested.**
This extends the position-only CPH36 argument to a joint position/velocity
observation in the range `sigma>d`. Since `0<sigma<2` and d is an integer,
its new range is exactly d=1 and `1<sigma<2`. It does not give an exact
position trace, the SFC observer, or the target Hölder estimate.

The useful feature is that the physical generator only integrates over
d-dimensional mark planes, whereas the observation is normalized in 2d
dimensions. A Student exponent can satisfy both the required tail bound
and normalization precisely when `2d<d+sigma`.

## 1. Statement on the original augmented particle

Use an actual conservative HSP35 v2 particle on `[s,t]`, with
`X'=V`, original predictable even row `lambda<=k(w)<=Lambda`, full stable
measure `nu(dw)=|w|^(-d-sigma)dw`, and finite nonnegative cadlag height H.
Retain its actual joint physical/height jump law and optional height
source A. A stopped application must keep its real exit receivers and
boundary terms; the assertion below does not remove them.

Suppose `sigma>d`. Choose

    0<p<(sigma-d)/(d+sigma),
    2d<m<=(1-p)(d+sigma),       q=1/(1-p).          (FCH1)

Let `Delta=t-s=epsilon^sigma`, `e=Delta epsilon`, and let `(N_x,N_v)`
be independent of the physical law, with normalized density

    J_m(a,b)=c_(2d,m)(1+|a|^2+|b|^2)^(-m/2).

Observe the ACTUAL terminal phase through

    O=(X_t+e N_x, V_t+epsilon N_v).                 (FCH2)

Then, for every output o, with its usual conditional-density version,

    E[(1+H_t)^p | F_s,O=o]
                  <=C[(1+H_s)^p+A Delta].          (FCH3)

C depends only on the displayed structural parameters and exponents.
There is no entrance height moment, velocity moment, original phase
density, coefficient regularity, or independence of H and the physical
receivers in this assertion. The inequality is first conditional on
finite entrance data. Subsequent mixing must retain the corresponding
posterior weighting of those data.

## 2. A relative Student bound on every physical mark plane

For `J(z)=(1+|z|^2)^(-a/2)` on `R^(2d)`, let
`B: R^d -> R^(2d)` have orthogonal columns of common length l. For any
even mark coefficient in the original ellipticity interval,

    | integral [J(z+Bw)-J(z)-small linear term] k(w)nu(dw) |
                  <=C l^sigma J(z)                (FCH4)

whenever `d<a<=d+sigma`. The lower bound alone is also available for
other positive exponents, but is not needed here.

Here is a reduction which checks the ambient-dimension issue. Rotate
the output coordinates so `z=(z_parallel,z_perp)` and `Bw=(l w,0)`.
Put `b=(1+|z_perp|^2)^(1/2)>=1`. Then

    J(z)=b^(-a) j(z_parallel/b),
    j(u)=(1+|u|^2)^(-a/2).

Changing physical marks by `w=(b/l)w_tilde` gives the factor
`l^sigma b^(-a-sigma)` multiplying the d-dimensional even stable
generator of j. Its coefficient remains even and within the same
bounds. The ordinary relative bound for j, at `d<a<=d+sigma`, gives
`C l^sigma b^(-sigma) J<=C l^sigma J`.

For completeness the d-dimensional bound follows by splitting at the
local scale `(1+|u|^2)^(1/2)`. Paired small marks use
`|D^2 j|<=C j/(1+|u|^2)` while the segment stays comparable to that
scale. For large marks, the negative part is at most the finite tail
times j. In the receiving region `|u+w|<=|u|/2`, integrability of j
and `a<=d+sigma` bound the positive convolution by C j. On the
complement, j(u+w) is at most C j(u), and the remaining large-mark
tail is finite. The bounded-u region is handled by the same small/large
split at a fixed radius. This uses paired increments, not any spatial
regularity of k.

The proof applies to every power of J whose exponent obeys the same
interval. In particular FCH1 permits both exponents m and mq.

## 3. Transported terminal test

For a fixed output `o=(y,z)`, define along the physical time a

    K_a(x,v)=e^(-d)epsilon^(-d)
      J_m((y-x-(t-a)v)/e, (z-v)/epsilon).            (FCH5)

The notation `e^(-d)` in this display is the negative power of the
position width e, not an exponential weight. The normalization
constant is already in J_m. Its material derivative is exactly zero:
`(partial_a+v.grad_x)K_a=0`.

A physical velocity mark moves its standardized argument by

    B_a w=(-(t-a)w/e,-w/epsilon).

The columns are orthogonal with common length between
`epsilon^(-1)` and `sqrt(2)epsilon^(-1)`. FCH4 therefore gives

    |L_k K_a|<=C epsilon^(-sigma)K_a,
    L_k(K_a^q)<=C epsilon^(-sigma)K_a^q.             (FCH6)

The constants are independent of the actual sender, output, time a,
and source history. Conditional Dynkin/Gronwall on the actual full
row then yields

    c K_s(X_s,V_s)<=E[K_a(X_a,V_a)|F_s]
                         <=C K_s(X_s,V_s),         (FCH7)

for every a in `[s,t]`. The scale identity
`Delta epsilon^(-sigma)=1` is used here.

## 4. Paying the true joint height cross term

Put U=1+H. At a physical/height jump write
`r=U_post/U_pre` and `a=K_post/K_pre`. The scalar optimization is

    a r^p-1-p(r-1)<=(1-p)(a^q-1),       r>=0,a>0.   (FCH8)

The maximum occurs at `r=a^q`. Its linear physical compensator
matches exactly because `(1-p)q=1`. Thus the actual product formula,
including the original joint receiving height, gives

    P(U^p K)
       <=p A U^(p-1)K
             +(1-p)U^p K^(1-q)L_k(K^q).            (FCH9)

The material derivative of K is zero. A physical source drift in H
uses its genuine upper bound A. Additional pure height jumps and a
continuous height martingale have the favorable concave sign. A
decreasing height compensator is favorable as well. None is discarded
by pretending that H is a smooth deterministic function of phase.

For rigor one can first replace H by its bounded actual concave cap
`H_R=RH/(R+H)`, apply the actual semimartingale formula to `1+H_R`,
and use its source bound at most A. The constants in FCH9 are uniform
in R. Physical transported cutoffs are removed as in HSP/CPH; then
conditional Fatou passes to H. This is not a cap on the true physical
receiving velocities.

Since `U^(p-1)<=1`, FCH6--7 and conditional Gronwall give

    E[(1+H_t)^p K_t(X_t,V_t)|F_s]
       <=C K_s(X_s,V_s)[(1+H_s)^p+A Delta].         (FCH10)

At time t, K_t is exactly the conditional output density of FCH2.
Its actual denominator is bounded below by FCH7. Dividing proves
FCH3. Approximation in the output variable supplies a jointly measurable
conditional version, with the displayed inequality everywhere for the
positive continuous density representatives (or almost everywhere if
one keeps only density versions).

## 5. Scope and why this does not close communication

This is a genuine JOINT phase observation. It strengthens the position-
only CPH conclusion in the stated supercritical one-dimensional range.
Its Student law is a normalized 2d-dimensional density. It is not the
correlated kinetic stable future copy used in NRL/CHQ, and the argument
does not justify changing one posterior into the other.

The admissible interval FCH1 becomes empty when sigma<=d. Increasing
the Student exponent in that case breaks the full positive receiving
tail bound FCH4; merely retaining bounded relative derivatives would
not repair that tail. This is a limitation of this observation proof,
not a regularity counterexample.

Nor does FCH3 stay uniform when the physical elapsed time is fixed
and the independent observation width is sent to zero. Its relative
generator clock then grows; the natural-scale condition is essential.
The estimate therefore cannot be used as an exact-position conditional
rank assertion or as a paid arbitrary positive-age normalized current.

Exact inputs: CPH36 version 2,
`current_conditional_power_height_forecast_bound.md`, blob
`f000adfbd3344cefdd5206f777c8e76c522dc803`, with review
`46a69e1f7a748cc42e117424c1affee657cc3dbb`; HSP35 version 2, blob
`fe42198eb3ab21c7ab8715666a791b6ec58385e8`, with matching review
`4b7feb677d0406be381122d05ae460d3480e22d3`. The new ingredient is the
explicit d-plane Student reduction FCH4 and its 2d-dimensional
normalization range.
