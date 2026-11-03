# Plateau clipping and the original signed defect on the critical age range

Date: 2026-11-03. Author: `/root/defect`.
Status: exact original-law reduction and terminal-admissibility proof;
independent audit requested. The alive smoothing-error contrast remains
unproved. No target resolution is asserted.

This note works with the ACTUAL continuous sharp profile, not a smooth
substitute. It proves that its clipped terminal payoff is admissible in
PGC, pays the plateau's full-tail generator difference on the original
law, and removes both true profile exits and the terminal age tail.
The remaining defect is confined to a logarithmic age range of order
`1/alpha` at any prescribed fixed error tolerance.

## PSC1. Data and one fixed plateau function

Fix `0<alpha<=alpha0<min(1,sigma)/4`, `0<sigma<2`, and a fixed
physical horizon `T`. Let `U(t,x,v)` be a continuous deterministic
profile with the exact global same-time bound

\[
 |U(t,x,v)-U(t,y,w)|
       \le (|v-w|+|x-y|^{1/(1+\sigma)})^\alpha.        \tag{PSC1}
\]

For each branch `i=0,1`, let `P_i` be a conservative actual kinetic
law with `X'=V`, even predictable full stable-comparable row `k_i`,
and retained immutable initial label `i`. Assume

\[
 M_t=U(t,X_t,V_t)=M_0+N_t+A_t,                         \tag{PSC2}
\]

where `N` is a square-integrable martingale with `N_0=0`, and `A`
is continuous finite variation with `A_0=0`. Define the actual budgets

\[
 \Delta_i=E_i|M_0-i|^2,\quad
 E_i^N=E_i[N]_T,\quad S_i=E_i\operatorname{TV}(A),
\]
\[
 J_i=E_i\int_0^T\!\int
 |U(t,X_t,V_{t-}+w)-U(t,X_t,V_{t-})|^2k_i(t,w)\nu(dw)dt.
                                                               \tag{PSC3}
\]

The full bracket in `E_i^N` is retained. In the homogeneous MRP
realization `A=0` and `J_i<=E_i^N`; its normalized sharp budgets
are `Delta_i+E_i^N+J_i=O(alpha)`. A classical bounded forcing gives
`S_i<=T||g||_infinity` in the elapsed-time convention. Sources with
their own jumps require their explicit POST-face terms and are not
silently absorbed into this continuous-source statement.

Choose ONCE a nondecreasing `psi in C_b^2(R)` with

\[
 0\le\psi\le1,\quad
 \psi(r)=0\ (r\le1/4),\qquad
 \psi(r)=1\ (r\ge3/4).
\]

Its derivative bounds are fixed constants. Put `b(t,z)=psi(U(t,z))`
and `f(z)=b(T,z)`. Take one fixed isotropic additive reference `a`
inside the stable interval and set `u(t)=P^a_(t,T)f`.
Thus `0<=u,b,f<=1` and the terminal payoff keeps the opposite
original labels up to the original error budgets.

## PSC2. Admissibility of the actual continuous terminal profile

The terminal payoff satisfies the global kinetic-alpha modulus with
constant `||psi'||_infinity`. For `h=T-t` and `m=1,2`, the additive
backward test obeys

\[
 \|D_v^m u(t)\|_\infty\le C h^{(\alpha-m)/\sigma},
        \qquad 0<h\le\min(1,T),                     \tag{PSC4}
\]

with constants uniform in the stipulated alpha range.

Here is the weighted-kernel justification. At unit time, represent
the stable kinetic density as a Gaussian mixture using an independent
positive `sigma/2`-stable subordinator, as in MAD3. The Gaussian
covariance has smallest eigenvalue at least
`c min(Delta_0,Delta_1)`, where `Delta_0,Delta_1` are its increments
on `[0,1/4]` and `[3/4,1]`; its largest eigenvalue is at most `C S_1`.
Gaussian first and second derivative kernels have weighted `L1` norms
bounded by

    C min(Delta_0,Delta_1)^(-m/2) (1+S_1^(alpha/2)).

These expectations are finite uniformly for `0<alpha<=alpha0`.
Indeed `S_1` is the sum of three independent increments. Its power
`alpha/2<1` is bounded by the sum of their powers. Cross terms use
finite positive moments of order `alpha/2<sigma/2` and finite
negative moments; terms from the same increment have exponent
`(alpha-m)/2<0`. The negative moments follow directly by integrating
the subordinator Laplace transform, and the positive moments follow
from `x^p=C_p int_0^infinity(1-exp(-qx))q^(-1-p)dq`, `0<p<sigma/2`.
The moment bounds are uniform on the stated compact exponent range,
including its limit at alpha zero.

Differentiate the convolution in the initial-velocity direction
`(h e,e)`, subtract the terminal value at its affine center, and use
the terminal Holder modulus. Kinetic scaling contributes
`h^(-m/sigma)` from the derivatives and `h^(alpha/sigma)` from the
weighted increment. This proves PSC4 without differentiating U.

For marks `|w|>=h^(1/sigma)`, the terminal phase receiving shift
`(h w,w)` has kinetic length at most `2|w|`, so
`|Delta_w u|<=C|w|^alpha`. Below that mark radius use PSC4.
Splitting the original full row at that radius gives

\[
 |(L_{k_i}-L_a)u(t,z)|\le C h^{\alpha/\sigma-1},
 \qquad \Gamma_{k_i}u(t,z)\le C h^{2\alpha/\sigma-1}. \tag{PSC5}
\]

The far-mark integrals converge because `2alpha<sigma`; large
marks can alternatively use boundedness. Both powers in PSC5 are
integrable at zero for every fixed alpha. Their integrated bounds
are of order `1/alpha`; no uniform small-defect conclusion is drawn.

The ordinary smooth positive-age Dynkin formula therefore extends
to `T` in `L2`. The bounded terminal payoff is continuous, the additive
convolution converges locally uniformly to it, and the actual kinetic
law has no jump at the deterministic time `T`. Thus
`u(t,Z_t)->f(Z_T)` in `L2`. The integrable bounds in PSC5 justify the
drift and martingale limits, also after genuine bounded stopping.
This proves the needed PGC terminal-limit interface for the ACTUAL
continuous sharp terminal profile and arbitrary original predictable
rows. No Markov uniqueness or original derivative norm is used.

## PSC3. A signed terminal tail without the `1/alpha` loss

There is a sharper bound for the SIGNED terminal interval. For
`0<delta<=min(1,T)`, condition on the original history at `T-delta`.
Both the actual future and an independent additive reference future
start from the same actual phase. Their increments about the affine
free-flight center satisfy, for a fixed
`alpha0<beta<min(1,sigma)`,

\[
 E[\sup_{r\le\delta}|V_{t+r}-V_t|^\beta\mid\mathcal F_t]
                                      \le C\delta^{\beta/\sigma},
\]
\[
 E[|X_{t+\delta}-X_t-\delta V_t|^{\beta}\mid\mathcal F_t]
                         \le C\delta^{\beta(1+1/\sigma)}.
                                                               \tag{PSC6}
\]

To prove the first estimate, split physical marks at
`delta^(1/sigma)`. The smaller compensated martingale has second
moment of order `delta^(2/sigma)`; the larger marks have expected
sum of beta powers of order `delta^(beta/sigma)`. Use `beta<=1`
for the latter sum and the maximal inequality for the former.
Evenness removes the intermediate truncation drift. The position
bound follows from its actual transport integral. This proof works
conditionally after every original incoming history.

The terminal kinetic-alpha modulus and Jensen's inequality now give

\[
 \left|E_i[f(Z_T)\mid\mathcal F_{T-\delta}]
             -u(T-\delta,Z_{T-\delta})\right|
                                 \le C\delta^{\alpha/\sigma}.
                                                               \tag{PSC7}
\]

This compares only the chosen continuous payoff by its modulus;
it does not replace a Borel label or claim endpoint-law overlap.
Bounded Dynkin and PSC7 imply

\[
 \left|E_i\int_{T-\delta}^T(L_{k_i}-L_a)u\,dt\right|
                                  \le C\delta^{\alpha/\sigma}.
                                                               \tag{PSC8}
\]

The absence of `1/alpha` in PSC8 is material. Taking absolute
values inside the time integral would instead lose that factor.

## PSC4. Genuine original plateau exits and their budgets

Fix `0<eta<=1/8` and define the genuine original stopping time

\[
 \tau_i=T\wedge\inf\{t\ge0:|M_t-i|\ge\eta\},        \tag{PSC9}
\]

including an initial exit if the incoming phase is already outside.
The martingale maximal inequality and Markov's inequality for the
continuous source variation give

\[
 P_i(\tau_i<T)
 \le C\eta^{-2}(\Delta_i+E_i^N)+C\eta^{-1}S_i.       \tag{PSC10}
\]

For example, on `TV(A)<=eta/2`, an exit forces
`sup|M_0+N_t-i|>=eta/2`, paid by the square maximal inequality.
The source exceptional event costs `2S_i/eta`.
The terminal plateau error is bounded by

\[
 E_i|f(Z_T)-i|\le C(\Delta_i+E_i^N+S_i),              \tag{PSC11}
\]

because `|psi(r)-i|<=C|r-i|^2` near the two fixed labels,
and the effect of `A_T` is at most `||psi'|| TV(A)`.

At EVERY alive origin, `b(t,Z_{t-})=i` and `psi'(M_{t-})=0`.
Taylor's theorem at this literal source gives

\[
 |b(t,x,v+w)-b(t,x,v)|
           \le\tfrac12\|\psi''\|_\infty|\Delta_wU|^2.
                                                               \tag{PSC12}
\]

Consequently the full receiving integral is absolutely convergent
and, on the ORIGINAL alive law,

\[
 E_i\int_0^{\tau_i}|(L_{k_i}-L_a)b(t,Z_{t-})|dt
                                             \le C J_i.         \tag{PSC13}
\]

This estimate has no mark cutoff, action budget or original
derivative norm. The actual stable lower bound converts the
reference density to the original receiving-energy density.
Although U may only be continuous, `b` is locally constant in
all physical variables at every alive source, because PSC9 lies
strictly inside its fixed plateau. Its local time and transport
derivatives therefore vanish there; no derivative of U is asserted.

The stop uses the actual continuous or jump crossing of U.
Its endpoint is the TRUE POSTstate. No source-caused overshoot or
continuous crossing is reassigned to a different phase.

## PSC5. The paid reduction to one explicit alive residual

Let `sigma_i= tau_i wedge (T-delta)` and define

\[
 R_i^\delta=
 E_i\int_0^{\sigma_i}
        (L_{k_i}-L_a)[u-b](t,Z_{t-})dt.               \tag{PSC14}
\]

Every term is now admissible: PSC5 pays the reference test and
PSC13 pays the original plateau test. The exact decomposition and
bounded stopped Dynkin formula give

\[
 \boxed{\quad
 |d_i(f)-R_i^\delta|
 \le C J_i+C\eta^{-2}(\Delta_i+E_i^N)
                  +C\eta^{-1}S_i+C\delta^{\alpha/\sigma}.
 \quad}                                             \tag{PSC15}
\]

To check the two remaining faces, split according to whether
`tau_i<=T-delta`. On that early-exit event, the SIGNED rest of
the original `u` drift is the conditional difference
`E[f(Z_T)|F_(tau_i)]-u(tau_i,Z_(tau_i))`, bounded in absolute
value by one. Its expected contribution is at most the true exit
probability. On the surviving event at `T-delta`, PSC7 pays the
entire remaining future by `C delta^(alpha/sigma)`. The plateau
part before `sigma_i` is PSC13. This proves PSC15 and retains
both actual time faces.

If the additive endpoints of the two incoming laws share a
positive component of mass `m`, PGC's correct signed orientation
and PSC11--15 yield

\[
 m\le R_1^\delta-R_0^\delta
   +C\sum_{i=0}^1\left[J_i+
        \eta^{-2}(\Delta_i+E_i^N)+\eta^{-1}S_i\right]
   +C\delta^{\alpha/\sigma}.                         \tag{PSC16}
\]

For the normalized opposite-anchor MRP family all bracket, jump,
initial and source budgets on the right are `O(alpha)` (the
homogeneous unclipped MRP source is zero). Fix eta once. Choose
`delta_alpha=min(1,T) exp(-L/alpha)`, with one structural L large
enough that the last term is at most `m/4`. Then for sufficiently
small alpha,

\[
                     R_1^{\delta_\alpha}
                        -R_0^{\delta_\alpha}\ge m/2. \tag{PSC17}
\]

Thus a proof that this exact alive residual is `o(1)` would close
the original communication contradiction. It has not been proved.

## PSC6. The critical logarithmic range and the still unpaid step

The retained physical ages satisfy `h>=delta_alpha`. Their number
of dyadic bands is

    J_alpha = L/(alpha log 2)+O(1).

At a fixed accuracy tolerance this is order `1/alpha`, rather than
the larger `(log(1/alpha))/alpha` range obtained by taking absolute
values in the terminal tail. To make the terminal tail itself tend
to zero one may take `L=L_alpha` tending slowly to infinity; that
requires correspondingly more bands. A fixed structural tolerance
already suffices for the contradiction target in PSC17.

MAD's coarse original-profile estimate on this many bands has the
critical size `sqrt(J_alpha times O(alpha))=O(1)`. It does not tend
to zero. PSC13 pays the plateau response itself LINEARLY in its
original jump energy, but it does not turn the additive continuation
`u` into the original plateau `b`. The remaining response in PSC14
is exactly their difference, at the actual receiving points and
the actual alive histories.

A reference exit interpretation also must retain its POSTface.
Inside branch i's plateau, the quantity
`(1-2i)(u-b)` is nonnegative and equals the reference wrong-label
risk `(1-2i)(u-i)`. At a genuine reference jump exit, however,
`(1-2i)(u-b)` can be NEGATIVE. Its positive source
`(1-2i)L_a b` must then be kept together with this signed true
boundary value. The globally nonnegative risk `(1-2i)(u-i)` is
reference harmonic; it is bounded by the reference plateau-exit
probability, which the ORIGINAL exit estimate PSC10 does not pay.
This is the remaining occupation/future-law issue in that gauge.

The theorem above uses the conservative whole-space sharp-profile
realization. For a local classical law with a genuine PDE-domain
exit, retain the additional `U-u` POSTexit face in MAD17. One must
not apply PSC7 beyond that exit without a supplied original future.

Dependencies read in full: MRP and DSC as listed in MAD7; PGC with
its scope companion; `defect_mark_age_signed_decomposition.md`
for the unweighted Gaussian-mixture argument and dyadic comparison.
The weighted derivative, terminal-tail and stopped-plateau proofs
above are supplied explicitly.
