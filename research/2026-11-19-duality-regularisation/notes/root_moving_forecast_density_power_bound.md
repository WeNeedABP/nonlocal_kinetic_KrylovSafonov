# Density powers along a moving forecast: exact transport cancellation and relative growth

Date: 2026-11-19. Author: `/root`.

Status: proved auxiliary original-law estimate; independent audit
requested. This supplies the denominator estimate for the separate
density-weighted adaptive-deficit calculation. The final combined
comparison below is conditional on that calculation's stated lower
chain rule, not a substitute for its proof.

## 1. Original histories and the moving forecast

Let `(X_t,V_t)` be a conservative actual kinetic law on an interval
`[t0,t1]`, of fixed finite mass M>0. It may have arbitrary initial tails
and history-dependent predictable jump multipliers. Its characteristics
are

    dX_t=V_t dt,
    velocity jump compensator k_t(w)|w|^(-d-sigma)dw dt,
    k_t(w)=k_t(-w), 0<=k_t(w)<=Lambda,
    0<sigma<2,

with the usual symmetric small-jump convention, no additional velocity
drift and no Brownian component. A positive lower bound is not needed
for this density-power lemma. It is needed in the separate collision
coercivity theorem.

For a fixed real a set

    c_a(t)=a-t,
    Y_(t,a)=X_t+c_a(t)V_t,
    rho_(t,a)(y)=E G_(delta^2 I_d)(y-Y_(t,a)),
    R_(p,a)(t)=int rho_(t,a)(y)^p dy,      p>1.         (R1)

The expectation notation includes the mass M. The spatial blur delta
is FIXED in physical time. Every R is finite and positive, because
rho has mass M and `rho<=M(2pi delta^2)^(-d/2)`.

Since c_a'=-1, the original free-flight terms cancel pathwise:

    dY_(t,a)=c_a(t)dV_t.                               (R2)

This is a statement on the same actual histories, not a forecast-law
replacement. In particular the forecast output need not be Markov.

## 2. An absolute paired Gaussian estimate with the correct carrier

For every finite positive measure nu, put rho=G_(delta^2)*nu and
`R_p=int rho^p`. For each displacement b in R^d,

    int rho(y)^(p-1) int |delta_b^2 G_(delta^2)(y-z)|nu(dz)dy
                    <=C_d min(|b|^2/delta^2,1) R_p.   (R3)

For |b|<=delta, the exact second-difference formula and the Gaussian
Hessian bound give

    |delta_b^2 G_(delta^2)(z)|
      <=C_d |b|^2/delta^2 int_(-1)^1
                         (1-|r|)G_(2delta^2)(z+r b)dr.

After convolution with nu, each density on the right is a translate of
`G_(delta^2)*rho`. Its Lp norm is at most the Lp norm of rho. Holder's
inequality therefore bounds its integral against rho^(p-1) by R_p.
For |b|>delta, use the sum of the two translated Gaussians and twice the
untranslated Gaussian, and apply Holder to the corresponding translates
of rho. This proves (R3) without differentiating nu or any coefficient.

Consequently, integrating the full stable measure,

    int min(|c w|^2/delta^2,1)|w|^(-d-sigma)dw
       =|S^(d-1)|[1/(2-sigma)+1/sigma](|c|/delta)^sigma. (R4)

The value is zero at c=0. Both the small-mark and full outer-tail
contributions are included in this identity.

## 3. Exact power chain rule and multiplicative growth

For almost every physical time,

    R_(p,a)'(t)
      =(p/2) E int k_t(w)|w|^(-d-sigma)
          int rho_(t,a)(y)^(p-1)
               delta_(c_a(t)w)^2 G_(delta^2)(y-Y_(t,a))dy dw.
                                                               (R5)

Combining (R3)--(R5) gives

    |R_(p,a)'(t)|
       <=C_(d,sigma) p Lambda (|c_a(t)|/delta)^sigma R_(p,a)(t).
                                                               (R6)

The multiplier may depend on the entire actual past. The absolute
Gaussian bound is applied BEFORE replacing k_t by Lambda; it is not
an invalid replacement of a signed row by a constant row. No moment
of X_t or V_t has been used.

Thus, if |c_a(t)|<=C_c h and `delta=L h epsilon`, with
`epsilon=h^(1/sigma)`, then

    |R_(p,a)'|<=A_p R_(p,a)/h,
    A_p=C_(d,sigma) p Lambda C_c^sigma L^(-sigma).    (R7)

In particular R(t)/R(s) lies between
`exp(-A_p(t-s)/h)` and `exp(A_p(t-s)/h)` on such an interval.
The constant becomes small as the spatial blur factor L increases.

## 4. Same-history justification, including arbitrary initial tails

Here is a direct approximation argument for (R5), rather than an
assumption that a measure-valued law has a TV-norm derivative.
Use the original jump random measure and predictable k to define

    V_t^r=V_(t0)+int_(t0,t] int_(|w|>r) w N(ds,dw),
    X_t^r=X_(t0)+int_(t0)^t V_s^r ds.

These are finite-jump approximants on the SAME histories. Increment
evenness removes the truncated compensator drift. The omitted small
martingale satisfies

    E sup_(t0<=t<=t1)|V_t-V_t^r|^2
                              <=C Lambda(t1-t0) r^(2-sigma). (R8)

The corresponding X error is at most `(t1-t0)` times that velocity
error. These errors do not contain the possibly heavy initial velocity.
For each moving forecast, `X^r+c_a V^r` is a finite-jump process with
constant paths between jumps. Its weak measure source has finite TV
on a fixed r interval. Gaussian convolution gives the usual integral
chain rule for R_p by time partitions or in the separable space L1;
the bounded density also controls the power remainder. This proves
(R5) with |w|>r and the approximating forecast density.

Gaussian translation continuity and (R8) give uniform-in-time L1 and
uniform-norm convergence of the observed densities on the fixed interval.
For example the L1 translation modulus is bounded by
`C min(|Y-Y^r|/delta,1)`. Since all densities have the same uniform
bound, their powers and power derivatives converge in the norms needed
for the chain rule. The backward test

    p G_(delta^2)*rho^(p-1)

and its first two derivatives are bounded uniformly at fixed delta,M,
and continuous under this approximation. Its paired jump increment
is bounded by `C min(|c w|^2,1)`. Together with the original upper row,
this gives an integrable full-mark majorant. It permits the same-history
passage r down to zero in the integrated identity. The estimate (R6)
passes as well and proves absolute continuity of R_p. No limiting
coefficient field or new martingale problem has been introduced.

## 5. A moving focus average has the same relative estimate

Let omega be any fixed nonnegative probability density supported in
[-1,1]. On `[t0,t0+h]`, choose a focus T_* with
`|T_*-t|<=h` throughout that interval, and set

    c(t,u)=T_*-t+h u,
    Rbar_p(t)=int omega(u) R_(p,T_*+hu)(t)du.          (R9)

Now |c|<=2h and the source bounds are uniform in u. Therefore

    |Rbar_p'(t)|<=A_p Rbar_p(t)/h,
    A_p=C_(d,sigma) p Lambda 2^sigma L^(-sigma).      (R10)

There is NO derivative of omega and no ratio involving
`int (omega'^2/omega)R_p`. Free flight was canceled before averaging,
by using c'=−1. In the equivalent c-variable integral the weight is
`omega((c+t-T_*)/h)/h`; its physical derivative cancels the free-group
shift exactly. This estimate concerns a moving bounded forecast window,
not a fixed forecast window at every physical time.

## 6. Exact interface to a density-weighted adaptive deficit

Suppose a separately proved scalar directional observation gives

    e_(t,u)(y)=sup_(unit eta) W int f_eta(y,s)^q/g_eta(y,s)^(q-1)ds,
    0<=e_(t,u)(y)<=F_delta rho_(t,u)(y),
    Dbar_p=int omega(u)int rho^(p-1)(F_delta rho-e)dy du,

and the SAME moving-focus actual history satisfies

    Dbar_p'>=h^(-1)[nu C0 Rbar_p-B Dbar_p].           (R11)

The constants nu,B must be uniform for the chosen sufficiently large L.
The frozen instantaneous adaptive calculation has that width monotonicity
once L is at least twice its Gaussian-mark radius; the density-weighted
calculation itself still needs its own full proof and audit.

Set `z=Dbar_p/(F_delta Rbar_p)`, which lies in [0,1]. From (R10)--(R11),

    z'>=h^(-1)[nu C0/F_delta-(B+A_p)z].              (R12)

For every s<=t in the declared interval this yields

    z(t)>=exp(-(B+A_p)(t-s)/h)z(s)
       +[nu C0/(F_delta(B+A_p))]
                         [1-exp(-(B+A_p)(t-s)/h)].    (R13)

This is a genuine relative density-power gap once (R11) is established.
It does not require comparability of distinct forecast density powers.
An upper relative estimate for R is sufficient for the sign in (R12);
the stronger absolute estimate was proved for clarity and later reuse.

## 7. Common sources and the honest remaining limitation

If an actual finite signed common source S_t is present in the forecast
measure equation, its exact contribution to R_p' is

    p int [G_(delta^2)*rho^(p-1)](Y) S_t(dY).

Its absolute size is at most

    p [M(2pi delta^2)^(-d/2)]^(p-1) ||S_t||_TV.       (R14)

For a negative killing source the contribution to R_p' is nonpositive,
which is favorable for its upper bound. The accompanying weighted
deficit has its own first-variation source term; that term must still
be retained. An unconditional conservative relative gap cannot be
transferred to a future-selected or killed cohort without this accounting.

Even a verified (R13) remains a statement at a positive spatial blur.
No exact-position pressure estimate, spatial occupation density, or
unrestricted Hölder theorem follows from this denominator lemma alone.
