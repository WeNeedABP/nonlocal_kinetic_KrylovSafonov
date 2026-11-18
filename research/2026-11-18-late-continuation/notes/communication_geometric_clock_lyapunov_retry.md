# Geometric physical clocks and a polynomial survivor bound in one dimension

**GLR31 v1, 18 November 2026.** Author: `/root/communication`.
Status: written auxiliary actual-law theorem; independent audit requested.
The unrestricted classical target remains unresolved. This strengthens the
nearby-input version of the genuine scalar retry construction: the surviving
mass decreases geometrically in logarithmic physical time. The result is
about original stopped records with a common full characteristic label,
not equality of their actual record times or terminal phase laws.

## 1. Inputs and statement

Work in spatial dimension one, at a fixed tuple
`0 < sigma < 2`, `0 < lambda <= Lambda`. On each of two probability spaces
let a genuine conservative kinetic law be given, with `X'=V`, zero continuous
velocity martingale characteristic and zero symmetric-truncation drift, and
predictable mark compensator

\[
 q_i(t,\omega,w)|w|^{-1-\sigma}\,dw\,dt,
 \qquad q_i(t,w)=q_i(t,-w),\quad \lambda\le q_i\le\Lambda.
 \tag{1}
\]

The two rows and full histories can differ. Conditional continuations at
genuine stopping histories must retain (1). No common Markov family,
joint-filtration mark compensator, or independent additive residual is
assumed. All velocities, including overshoots, are actual receivers.

For a common phase center `(x_*,v_*)`, suppose both initial laws are supported
in

\[
 |X_0-x_*|\le\varepsilon^{1+\sigma},\qquad
 |V_0-v_*|\le\varepsilon.                                \tag{2}
\]

There are structural constants `C<infinity` and `beta>0` such that, whenever
`0 < epsilon^sigma <= ell/2`, one can give each margin an honest randomized
stopping time `T_i <= ell` and construct equal-mass accepted submeasures of
their true stopped record laws, joined by `pi`, with

\[
 \pi\{X_{T_0}^0-T_0V_{T_0}^0
          =X_{T_1}^1-T_1V_{T_1}^1,
          \ V_{T_0}^0=V_{T_1}^1\}=\|\pi\|,
 \qquad |T_0-T_1|\le\ell,                               \tag{3}
\]

\[
 1-\|\pi\|\le C(\varepsilon^\sigma/\ell)^\beta.           \tag{4}
\]

The true unmatched laws also have the weighted bound (19) below. The pairing
is an output joining of genuine marginal records. It is not asserted to
preserve both mark compensators in one common filtration; JMR29 rules out
that claim for distinct-time exact velocity matches.

The inherited scalar first-tag calculation used here is DRS30, sections 2--3,
`research/2026-11-18-afternoon-continuation/notes/communication_survivor_potentials_and_scalar_retry_rate.md`,
Git blob `eeb1c8c3e478c25bdba8483f2faed0f543e1c34a`. Its exact constants and
first-point compensation proof were read in full. The new part is the
geometric-clock Foster estimate and its balanced killed-population use.

## 2. A conditional moment estimate for the original noise

Fix

\[
 0<r<\min(1,\sigma).
\]

The usual actual conditional maximal estimate from (1), obtained by
splitting at a velocity threshold and using the inner compensated second
moment, gives

\[
 \mathbb P\{\sup_{0\le u\le h}|V_{s+u}-V_s|>a
                   \mid\mathcal F_s\}
       \le \min(1,C_*h a^{-\sigma}).                     \tag{5}
\]

It remains true with the previous independent marking coins in the
filtration, since those coins do not change the original future. Integrating
`r a^(r-1)` times (5) and splitting at `(C_*h)^(1/sigma)` yields

\[
 \mathbb E[\sup_{0\le u\le h}|V_{s+u}-V_s|^r
                  \mid\mathcal F_s]\le C_r h^{r/\sigma}.
 \tag{6}
\]

No first velocity moment is needed. The constants may depend on the fixed
order, including its distances from zero and two.

Use the common Galilean chart

\[
 \widetilde X_t=X_t-x_*-tv_*,\qquad
 \widetilde V_t=V_t-v_*.
\]

For `t>0` define the normalized phase and a nonnegative moment function

\[
 Y_t=t^{-1-1/\sigma}\widetilde X_t,\quad
 W_t=t^{-1/\sigma}\widetilde V_t,\quad
 \Psi(y,w)=|y|^r+c|w|^r.                                  \tag{7}
\]

There are structural `c>=1`, `a<1`, and `C_0<infinity` for which

\[
 \mathbb E[\Psi(Y_{2t},W_{2t})\mid\mathcal F_t]
             \le a\Psi(Y_t,W_t)+C_0.                     \tag{8}
\]

Here is the complete calculation. Let
`N_u=V_{t+u}-V_t`, `0<=u<=t`. Then

\[
 W_{2t}=2^{-1/\sigma}W_t+(2t)^{-1/\sigma}N_t,
\]

\[
 Y_{2t}=2^{-1-1/\sigma}(Y_t+W_t)
                 +(2t)^{-1-1/\sigma}\int_0^tN_u\,du.
\]

Since `r<1`, the `r`-power of the absolute value of a sum is at most the
sum of its `r`-powers. Formula (6) therefore bounds the conditional left
side of (8) by

\[
 2^{-r(1+1/\sigma)}|Y_t|^r
 +[2^{-r(1+1/\sigma)}+c2^{-r/\sigma}]|W_t|^r+C_r(1+c).
 \tag{9}
\]

Choose `a` strictly between `2^(-r/sigma)` and one. Then choose `c` large
enough that `2^(-r(1+1/sigma))/c + 2^(-r/sigma) <= a`.
The coefficient of `|Y_t|^r` is already below `a`. This proves (8).
This is a moment estimate on actual conditional future paths, not a
generator assertion for a future-conditioned law.

## 3. A fixed normalized compact admits a fixed genuine offer

Fix a number `R>0` and the compact

\[
 K_R=\{(y,w):\Psi(y,w)\le R\}.
\]

At a deterministic stage start `t`, consider equal selected subpopulations
of mass `u`, supported on `(Y_t,W_t) in K_R`. The next stage is `[t,2t]`.
There is a structural number `p_R>0`, independent of `t` and the selected
histories, such that their genuine first-tag stopped-record laws contain
equal common-characteristic submeasures of mass at least `p_R u`.
Their receipt lag is at most `t`.

For clarity this follows from DRS30 by an exact scaling, rather than by
restarting the original coefficients. In the Galilean chart (7) the input
position radius is at most `R^(1/r)t^(1+1/sigma)` and the input velocity
radius is at most `(R/c)^(1/r)t^(1/sigma)`. Apply (5) over duration `t`
with threshold `(4C_*t)^(1/sigma)`. At least `3u/4` of the selected
original paths have that quiet full-stage event. In DRS30's notation,
the resulting `M` is at most `M_R t^(1/sigma)`, and `Q` is at most
`Q_R t^(1+1/sigma)`. Choose the receiving relative velocity shell

\[
 C_R t^{1/\sigma}\le V_{\rm recv}-v_*\le2C_R t^{1/\sigma},
 \tag{10}
\]

with `C_R` large enough for all three DRS30 (9) requirements, taking its
stage length and prescribed lag both equal to `t`. The reserved actual
postvelocity intensity is the DRS30 lower density. The map
`s -> X_s-(s-t)c` is strictly monotone on the quiet paths and has the
common intercept interval stated there. First-point compensation gives
common mass

\[
 a_\sigma\lambda u\,t(C_Rt^{1/\sigma})^{-\sigma}
       =a_\sigma\lambda C_R^{-\sigma}u=:p_Ru.             \tag{11}
\]

One may decrease `p_R` to be at most one. All selected receipt velocities
are true physical marks. The full quiet event is used only after positive
compensation to lower-bound the first-record measure; it is not asserted
to be an event obeyed by a selected receiving path.

The Galilean and local-time changes do preserve equality of the physical
label `(X_s-sc,c)`: if the local full intercept and the relative receiving
velocity agree, adding back the same `x_*,v_*` and the same physical stage
start makes the original full labels agree. Independent retention coins
with the relevant Radon--Nikodym densities realize each accepted marginal
at its own observed first record. Unaccepted paths keep their original
future and are continued to `2t`.

## 4. Balance the actual surviving mass and moment

At the beginning of a stage let the actual two survivor masses both equal
`delta`, and put

\[
 S=\sum_{i=0}^1\mathbb E_i[
       1_{\{\text{survives at }t\}}\Psi(Y_t^i,W_t^i)].
\]

Each surviving compact part in `K_R` has mass at least `delta-S/R`.
Take an equal selectable compact mass from both colors, using fresh
independent coins when needed. Choose

\[
 0<p\le\min(p_R,1-a,1/2),\qquad
 m=p(\delta-S/R)_+ .                                    \tag{12}
\]

Thin any excess common record measure so that the next accepted common
mass is exactly `m`. The surviving masses stay balanced and satisfy

\[
 \delta'\le(1-p)\delta+(p/R)S.                           \tag{13}
\]

The actual continuation of all stage-start survivors obeys (8). Deleting
the accepted paths can only decrease their nonnegative endpoint moment.
Consequently

\[
 S'\le aS+2C_0\delta.                                   \tag{14}
\]

This is the point that avoids dividing the whole-path tail bound by the
small survivor mass separately at every stage. It tracks the actual
unnormalized survivor moment as part of the ledger.

Let `C_1=max(2C_0,1)`. Fix

\[
 R\ge4C_1/(1-a),\qquad \eta=p/(2C_1),\qquad \theta=1-p/2<1.
 \tag{15}
\]

Here `R` is chosen before computing its positive `p_R` and then `p`.
There is no circular choice: the lower bound on `R` uses only (8).
Combining (13)--(15) gives

\[
 \boxed{\quad \delta'+\eta S'\le\theta(\delta+\eta S).\quad}
 \tag{16}
\]

Indeed the coefficient of `delta` is at most `1-p+eta C_1=1-p/2`.
For the other coefficient,
`p/R <= p(1-a)/(4C_1)=eta(1-a)/2`, while `p<=1-a`; hence
`p/R+eta a <= eta(1+a)/2 <= eta(1-p/2)`.

## 5. Run the geometric physical schedule

Put `t_0=epsilon^sigma` and initially run each original law until `t_0`.
The assumptions (2) and (6), with the transport integral, show

\[
 S_0\le C_2,\qquad \delta_0=1,                           \tag{17}
\]

with structural `C_2`. Run the preceding real protocol successively on
`[t_j,2t_j]`, where `t_j=2^j t_0`, for

\[
 N=\lfloor\log_2(\ell/t_0)\rfloor\ge1,\qquad H=t_N\le\ell.
\]

The final own stopping time is the first accepted real receipt, or the
fallback `H` after all rejections. These are honest stopping times in
each own enlarged filtration. A path accepted earlier is not reused.
At each deterministic stage boundary, the event of still being unmatched
is measurable in that margin's original history and its own revealed
coins. Only those unmatched paths enter the next stage. They have already
been continued to that common deterministic boundary under their original
conditional future laws. An accepted pair with unequal receipt times is
not advanced or restarted anywhere in this construction.
At every stage the two accepted masses agree, so their individual
output joinings add to one subcoupling of the final true stopped laws.
Every accepted pair has identical full characteristic label. Its two
actual receipt times are in the same stage, so their lag is at most
`t_j <= H/2 <= ell`.

Iteration of (16) proves

\[
 \delta_N+\eta S_N\le(1+\eta C_2)\theta^N
          \le C_3(\varepsilon^\sigma/\ell)^\beta,
 \qquad \beta=-\log_2\theta>0.                          \tag{18}
\]

The last inequality uses `N > log_2(ell/t_0)-1`. The total accepted
mass is `1-delta_N`, proving (3)--(4). If the protocol is written with
all actual initial laws on full path spaces, the accepted records are
literal positive submeasures of those laws and the remainders retain
their genuine histories. No conditioning assertion for the quiet
lower-bound measure has entered (14).

In terms of the two unmatched fallback laws `nu_i` at `H`, the stronger
statement is

\[
 \sum_i\int\left[
 1+\left|\frac{x-x_*-Hv_*}{H^{1+1/\sigma}}\right|^r
    +c\left|\frac{v-v_*}{H^{1/\sigma}}\right|^r\right]d\nu_i
 \le C_4(\varepsilon^\sigma/\ell)^\beta.                 \tag{19}
\]

Here the two mass terms sum to `2delta_N`, while the other terms sum
to `S_N`; (18) pays both. Thus the theorem controls the full unmatched
moment and not just an abstract matching count.

## 6. Precise use and limitation

This improves DRS30's conservative nearby-input recurrence from a reciprocal
logarithm to a positive power. It does not contradict DRS30 section 5:
that calculation uses a fixed unit-scale starting separation and repeated
subdivision of a fixed horizon. Here the phase cloud is normalized by the
growing physical age, the earliest age is `epsilon^sigma`, and the allowed
number of geometric stages diverges only when the original two starts
become close relative to `ell^(1/sigma)`.

It does **not** give a positive exact common-clock phase component.
The accepted record times may differ. Nor does it make the original
unit-separated sharp anchors close: choosing `epsilon=1` leaves no long
geometric interval below a fixed small absolute lag. To use this as a
resolution, another argument would have to supply such nearby original
populations at adequate mass and paid native deficit, or convert the
asynchronous matches into a recursive clock contraction without losing
that mass. Neither is proved here.

Advancing the earlier member of a matched pair to the later physical
clock creates original velocity noise of scale `lag^(1/sigma)`. Applying
(18) for a much smaller new lag would need an initial phase radius much
smaller than that scale. The ordinary maximal estimate supplies no such
high-probability improvement. The new power survivor bound therefore
does not, by itself, justify summable-failure synchronization.

All statements concern given global actual laws. Applying them to the
original bounded classical domain still requires its existing true-exit,
source, and native profile interfaces; those are not silently discarded.

### A conditional modulus consequence

For a bounded martingale field `F`, assume independently a uniform
free-characteristic time modulus `m(ell)` over every stopped phase used:
`|F(t_1,b+t_1c,c)-F(t_0,b+t_0c,c)| <= m(ell)` when the lag is at most
`ell`. Optional sampling on the two true stopped laws and (4) then gives

\[
 |\mathbb E F(0,Z_1)-\mathbb E F(0,Z_0)|
 \le m(\ell)+C\|F\|_\infty(\varepsilon^\sigma/\ell)^\beta.
 \tag{20}
\]

If `m(ell)<=L ell^kappa`, optimizing `ell` yields the usual positive
power with exponent `sigma beta kappa/(beta+kappa)` in `epsilon`, in
the admissible horizon range. This is a conditional transfer theorem.
The unrestricted target does not provide that material-time modulus
independently, so (20) is not a new complete Holder estimate.

## Provenance and next test

DRS30's first-tag minorant and its genuine-law conventions are inherited.
Equations (8)--(19), especially the balanced killed-population Lyapunov
combination, were derived in this new 15:19:51--22:19:51 UTC window.
No numerical computation or external theorem is used. The next action is
to audit the own-stopping and moment contraction interfaces, then test a
genuine native initial-population input or a clock-refinement mechanism
against the explicit natural-noise obstruction above.
