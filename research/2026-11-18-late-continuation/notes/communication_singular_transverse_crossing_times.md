# Actual transverse crossing times can be singular

Date: 2026-11-18 UTC. Author: `/root/communication`.
Version 2. Status: auxiliary construction; version 1 independently audited.

**Claim scope.** For every `0<sigma<2`, one fixed sufficiently small
positive ellipticity ratio admits a deterministic Borel, increment-even,
full stable-comparable kinetic row whose compact transverse first-crossing
**time marginal** has positive mass on a set of packing dimension less
than one. The construction retains all small jumps and an own-history
weight. It does not produce a classical solution, a native sharp field,
or complementary low-work colors. It therefore does not refute the
repository target.

This strengthens the crossing interface obstruction in FCT31 and CFS31:
CFS31's singularity was joint in time and receiving velocity, while its
time marginal was bounded. No unweighted or generic source-time density
can be imported into a native two-color argument from stable lower
activity and transverse crossing alone.

## 1. Sources and theorem

The digit attraction and counting mechanism is adapted from LVC29,
`research/2026-11-18-morning-continuation/notes/geometry_low_dimension_ordinary_velocity_and_focal_carriers.md`,
blob `c95a619e834cacec42042ac15f4505fac8e18587`, with matching audit
`42f7a9a53d82c38252f3303a9c393a7f9269c615`, both read completely.
The new observable is a nonlinear first-crossing forecast. Its paired
increment, its position-clock relaxation and its terminal-time digit
argument are proved below rather than imported from the linear focal
version. The actual velocity-refresh clock is inherited from OST and
reconstructed in SOP31; only its fixed-scale block-count estimate is
used for existence here. The elementary stable maximal estimate is also
reconstructed below.

Fix `sigma in (0,2)`. There are `lambda>0`, `r0>0`, a deterministic
Borel row

\[
 \lambda\le q(t,x,v,w)\le1,\qquad q(t,x,v,w)=q(t,x,v,-w),       \tag{TCS1}
\]

and a conservative kinetic weak law with generator

\[
 T+L_q=\partial_t+v\partial_x+
 {1\over2}\int_{\mathbb R}\delta_w^2(\cdot)\,
                 q(t,x,v,w)|w|^{-1-\sigma}\,dw.             \tag{TCS2}
\]

Take `V_0=1` and `X_0=-R_0`, where `R_0` has a smooth probability
density supported in `[r0,3r0/2]`. Let `tau` be the first crossing of
`X=0`. Stop at the first exit of `V` from `[1/2,3/2]` if that is earlier.
Let `Q_t=sup_{s<=t}|V_s-1|`, and choose a nonincreasing Lipschitz function
`chi:[0,infinity)->[0,1]`, equal to one on `[0,1/8]` and zero on
`[1/4,infinity)`. At a crossing before that exit retain the weight

\[
 Y=\chi(Q_\tau),                                           \tag{TCS3}
\]

and otherwise set `Y=0`. Then

\[
 E Y\ge3/4,
 \qquad \nu(E):=E[Y1_{\{\tau\in E\}}]
 \text{ is carried by a Borel }B\text{ with }\dim_P B<1.     \tag{TCS4}
\]

Every retained path has `3/4<V<5/4`, `-3r0/2<=X<=0`, and its crossing
lies in a fixed compact subinterval of `(0,3r0)`. Thus its crossing is
uniformly transverse. The same conclusion holds for every weak law of
the constructed row with this entrance law.

There are finite-band rows `q_N` satisfying the same bounds, with
genuine full-law crossing measures `nu_N`, such that along a subsequence

\[
 \nu_N\ll dt,\qquad \nu_N\Rightarrow\nu.                    \tag{TCS5}
\]

Their densities are not uniformly integrable on this one fixed compact
time interval. The ellipticity ratio is fixed throughout this sequence;
it depends on `sigma` and on the construction parameters, not on `N`.

## 2. Full-noise elementary estimates and the forecast

For every even row bounded above by one, splitting at a radius `a/4`
gives, conditionally on any stopping time `S`,

\[
 P\left(\sup_{u\le h}|V_{S+u}-V_S|>a\mid\mathcal F_S\right)
       \le C_\sigma h a^{-\sigma}\wedge1.                  \tag{TCS6}
\]

Indeed larger marks have compensator at most `C h a^{-sigma}`.
The smaller compensated martingale has bracket at most
`C h a^{2-sigma}` and Doob's inequality applies. The compensator of
every finite symmetric annulus has zero first moment, so this is the
actual velocity, with no omitted annular drift. Consequently, for
`0<b<min(1,sigma)`,

\[
 E\left[\sup_{u\le h}|V_{S+u}-V_S|^b\mid\mathcal F_S\right]
       \le C_b h^{b/\sigma}.                              \tag{TCS7}
\]

Before crossing put `R=-X>0` and define

\[
 F(t,x,v)=t-x/v=t+R/v\quad(v>0).
 \qquad TF=0.                                             \tag{TCS8}
\]

At the crossing `F=tau`. Between velocity marks it is constant along
the physical kinetic characteristic. For a scale `r`, set

\[
 y=F/r,\quad u={Rw\over r v^2},\quad e={rv\over R}.
\]

The **actual** paired receiver changes are exactly

\[
 {F(v+w)-F(v)\over r}={-u\over1+eu},\qquad
 {F(v-w)-F(v)\over r}={u\over1-eu}.                         \tag{TCS9}
\]

The row will be even in `w`, not in either transformed increment.
The nonlinear error in (TCS9) is paid explicitly.

If `S` is a stopping time with `R_S=R` and `Y>0`, positivity of the
subsequent velocities gives `tau-S<=2R`, and

\[
 |\tau-F_S|
  =\left|{1\over V_S}\int_S^\tau(V_S-V_u)\,du\right|
  \le C R\sup_{u\le2R}|V_{S+u}-V_S|.                     \tag{TCS10}
\]

Multiplication by `Y<=chi(Q_S)` and (TCS7) therefore give

\[
 E[Y|\tau-F_S|^b\mid\mathcal F_S]
       \le C_b\chi(Q_S)R^{b(1+1/\sigma)}.                 \tag{TCS11}
\]

All assertions with `Y` vanish on paths stopped earlier. Also

\[
 E[|Y-\chi(Q_S)|\mid\mathcal F_S]
       \le C_b R^{b/\sigma}                               \tag{TCS12}
\]

when `S` is a remaining-distance stopping level before the wide
velocity exit. If that exit has already occurred, both weights are
zero. To prove (TCS12), use Lipschitz continuity of `chi`, the bound
`Q_{S+u}-Q_S<=sup_{a<=u}|V_{S+a}-V_S|`, and (TCS7); the remaining
time to crossing or exit is at most `2R`. No future quiet event is
used to change the compensator.

## 3. Parameters and actual even row

Choose

\[
 0<p<\min(1,\sigma),\qquad
 0<c<\min\{(2-\sigma)/2,\ \sigma/(p+\sigma),\ 1\}.          \tag{TCS13}
\]

Both inequalities are strict. Let `A` be a sufficiently large integer,
and put

\[
 r_n=A^{-n},\qquad f=A^{-c},\qquad g=f^{1/2}.
\]

Write `z(y)=dist(y,Z)`. Let `phi` be the periodic smoothing of `z^p`
at radius `eta f`, where the fixed positive `eta` is small. It obeys

\[
 \|\phi\|_\infty+[\phi]_{C^p}\le C_p,
 \|\phi^{(k)}\|_\infty\le C_{p,\eta} f^{p-k}\ (k=1,2),
 \quad z\le2f\Longrightarrow\phi\le C f^p.                 \tag{TCS14}
\]

For `z>=2f` and `|u|/z` in a fixed compact subinterval of `(1/4,1/2)`,
concavity of the `p`th power, comparison with one nearest lattice
point, and the smoothing error give

\[
 \phi(y-u)+\phi(y+u)-2\phi(y)\le-c_p z^p.                  \tag{TCS15}
\]

This also holds at a nearest-point tie, since the distance to the
nearest lattice is at most the distance to the chosen lattice point
at both receivers. If `0<=e<=e_*`, (TCS9) changes the left side by at
most `C(eu^2)^p<=C e^p z^{2p}`. Choose `e_*` small after `p,eta`.
The actual paired increment thus remains at most `-c_p z^p/2`.

Choose a fixed large `K` so `R>=K r_n`, `v in [1/2,3/2]` imply
`e<=e_*`, and all selected marks have `|w|<1/8`. Let `eta_v` be a
smooth nonnegative cutoff, equal to one on `[1/4,2]`, supported in
`(1/8,3)`. Define the globally smooth bounded test (locally in `t,x`)

\[
 \Phi_n(t,x,v)=\eta_v(v)\phi((t-x/v)/r_n).                  \tag{TCS16}
\]

It is zero near `v=0` and has `T Phi_n=0` everywhere.

For each `n`, construct a continuous multiplier `a_n(t,x,v,w)`
between zero and one with the following properties:

* it is even in `w`;
* it vanishes unless `0<R<3r0`, `1/2<v<3/2`, `R>K r_n`,
  `z(F/r_n)>f`, and `1/4<|u|/z(F/r_n)<1/2`;
* it is supported where the **actual** `delta_w^2 Phi_n` is negative;
* when `R<=2r0`, `3/4<=v<=5/4`, `R>=2K r_n`, and `z>=2f`,
  it is one on a fixed inner relative annulus of the above range.

Such a multiplier is a product of continuous cutoffs in the displayed
quantities and a cutoff in `-delta_w^2 Phi_n/z^p`. The denominator is
used only where `z>f`. The strict negative margin in (TCS15) gives the
last property. Its mark support lies in

\[
 c_1 f r_n v^2/R<|w|<c_2 r_n v^2/R.                       \tag{TCS17}
\]

Take `A` so large that these bands for different `n` are disjoint at
each sender. Define

\[
 q=\lambda+(1-\lambda)\sum_{n\ge1}a_n,
 \qquad q_N=\lambda+(1-\lambda)\sum_{n=1}^N a_n.            \tag{TCS18}
\]

This proves (TCS1) with the exact original even increments.

## 4. Full generator estimate

At a sender with `R<=2r0`, `3/4<=v<=5/4` and `R>=2K r_n`, the own
selected annulus contributes everywhere nonpositively, and for
`z(F/r_n)>=2f` contributes at most

\[
 -c(R/r_n)^\sigma z^{p-\sigma}
       \le-c'(R/r_n)^\sigma.                              \tag{TCS19}
\]

Here `dw |w|^{-1-sigma}=(R/(r_n v^2))^sigma du |u|^{-1-sigma}`,
and `v` remains in a fixed compact positive interval.

For the full baseline, split small marks at `|w|=c f r_n/R` and
then at a fixed small constant. On the first part the chain rule and
(TCS14) give

\[
 |\partial_{vv}\Phi_n|
 \le C[(R/r_n)^2 f^{p-2}+(R/r_n)f^{p-1}].
\]

On the intermediate part use the uniform `C^p` norm and
`|F(v+w)-F(v)|/r_n<=C(R/r_n)|w|`; on the remaining full tails use
boundedness. Since `p<sigma` and `R/r_n>=2K`, the total is at most
`C lambda (R/r_n)^sigma f^{p-sigma}`.

All finer bands together are contained in
`|w|<=C r_n/(A R)`. Their entire cost, using the same second derivative,
is at most
`C(R/r_n)^sigma f^{p-2} A^{-(2-sigma)}`.
All coarser bands together are outside
`|w|>=c f A r_n/R`; boundedness gives cost at most
`C(R/r_n)^sigma(fA)^{-sigma}`. These bounds integrate full mark
regions and do not introduce the number of bands.

Therefore

\[
 L_q\Phi_n\le(R/r_n)^\sigma
 \left[-c_0 1_{\{z\ge2f\}}+
 C\{\lambda f^{p-\sigma}
       +f^{p-2}A^{-(2-\sigma)}+(fA)^{-\sigma}\}\right].     \tag{TCS20}
\]

The parameter restrictions give

\[
 {f^{p-2}A^{-(2-\sigma)}\over f^p}
       =A^{2c-(2-\sigma)}\longrightarrow0,
 \quad
 {(fA)^{-\sigma}\over f^p}
       =A^{-\sigma+c(p+\sigma)}\longrightarrow0.            \tag{TCS21}
\]

Choose `A` sufficiently large and then a single `lambda>0` so
`lambda f^{-sigma}` is sufficiently small. Using (TCS14) in the good
region and boundedness elsewhere, (TCS20) becomes

\[
 L_q\Phi_n\le(R/r_n)^\sigma[-a_0\Phi_n+C_0 f^p],            \tag{TCS22}
\]

with positive constants independent of `n`. This is a pointwise full
row inequality; it does not suppress an unfavorable receiving tail.

## 5. A genuine full law and finite-band approximations

For fixed `N`, the residual `q_N-lambda` has globally bounded jump
rate: its support is separated from zero because `R<3r0`, `v>1/2`,
and `n<=N`. Interlacing the additive `lambda`-stable process with a
dominating finite-rate Poisson clock realizes the prescribed continuous
sender-dependent acceptance probabilities. It keeps the entire stable
baseline. The finite generators are continuous on compact tests.

Stable maximal bounds give tightness of these kinetic laws. To identify
the limit, the sole new issue is the accumulating band scale at `X=0`.
The following uniform estimate resolves it:

\[
 E\int_0^H1_{\{|X_t|<\epsilon,\;1/2<V_t<3/2\}}dt
             \le C_H\epsilon.                            \tag{TCS23}
\]

Here is a direct full-noise proof. Use a fixed velocity-refresh scale
`a=1/8`: end a block at the next mark larger than `a/8` or at the first
displacement `a/2` of its full smaller compensated martingale. The
large-mark count and the sum of squared orthogonal martingale increments
give `E N_blocks<=C_H`. On each unfinished block velocity stays within
`a` of its initial value. If that block meets `[1/2,3/2]`, its velocity
is positive and bounded below by `1/4` throughout; its `X` coordinate
is strictly increasing. Its time in `|X|<epsilon` is at most
`8 epsilon`. Sum over the actual disjoint blocks. True exit receivers
are retained and the larger marks start fresh blocks.

Away from `|X|<epsilon`, all omitted marks of `q-q_N` have size at most
`C r_N/epsilon`. The paired generator error on a compact smooth test
is thus at most `C_epsilon r_N^{2-sigma}`. Inside that strip it is
bounded by the full stable-comparable second-increment integral, while
(TCS23) makes its expected time integral tend to zero. A continuous
enlargement of the strip passes the same estimate to a weak limit.
First fixing `epsilon`, then sending `N` to infinity, then `epsilon`
to zero identifies the exact deterministic row (TCS18) in the
martingale problem. Multiplication by bounded continuous past-cylinder
tests gives the conditional martingale identities. The uniform bound
`C H a^{2-sigma}` for marks below `a` rules out an extra continuous
martingale component. This constructs a conservative full law, along
a subsequence on each finite time horizon and then diagonally.

The construction works for every small `r0`. Choose it after the row's
upper-bound constants so (TCS6), with horizon `3r0` and radius `1/8`,
has right side at most `1/4`. On the complementary event the path crosses
before `2r0` with `Y=1`. This proves `E Y>=3/4`.

## 6. Nonincreasing retention and the actual position clock

Let `zeta` be crossing or the first wide velocity exit, whichever is
earlier. Before `zeta`, `1/2<=V<=3/2`, so every remaining-distance level
is a genuine bounded stopping time. Set

\[
 J_t=\chi\left(\sup_{s\le t\wedge\zeta}|V_s-1|\right).
\]

At the wide velocity exit `J=0`; at a crossing `J=Y`. This is an
adapted, nonincreasing, finite-variation process. Since `Phi_n>=0`,
at a simultaneous jump

\[
 J'\Phi_n'-J\Phi_n
       =J(\Phi_n'-\Phi_n)+(J'-J)\Phi_n'
       \le J(\Phi_n'-\Phi_n).                             \tag{TCS24}
\]

The continuous part of `dJ` is favorable for the same reason. Thus its
loss can be deleted from an upper generator estimate. Where `J>0`, the
sender velocity lies in `[3/4,5/4]`, so (TCS22) applies.

Parameterize the stopped path by the distance traveled, `s=R_start-R`.
The inverse clock satisfies `dt/ds=1/V`; after a wide exit put the
weighted observable at the cemetery value zero. This is a genuine
adapted time change, not a replacement of physical chronology.
Dividing (TCS22) by the positive `V`, and using (TCS24), gives a
conditional differential inequality for
`M(R)=E[J Phi_n at level R | the initial level history]`:

\[
 {dM\over ds}
 \le-a_1(R/r_n)^\sigma M
        +C_1 f^p(R/r_n)^\sigma J_{\rm start}.              \tag{TCS25}
\]

The derivation uses `J_current<=J_start` and the compact velocity bounds,
not a conditional future-quiet law. Equivalently, avoiding differential
notation, the integrating-factor product for the stopped semimartingale
gives exactly the same inequality. In particular,

\[
 M(R_1)\le J_{\rm start}\left[
 C e^{-a_1\int_{R_1}^{R_2}(R/r_n)^\sigma dR}+C f^p\right]
 \quad(2Kr_n\le R_1<R_2\le2r0).                           \tag{TCS26}
\]

Set

\[
 s_n=K_0 r_n^{\sigma/(1+\sigma)},\qquad e_n=2K r_n,
 \quad T_n=\inf\{t:R_t\le s_n\}\wedge\zeta.                \tag{TCS27}
\]

For all sufficiently large `n`, `e_n<s_n<r0`, and the `T_n` increase.
Let \(\mathcal G_n=\mathcal F_{T_n}\) be the full original history
sigma field at this stopping time. This is an increasing filtration;
it is not the scalar forecast \(F_{T_n}\). The integral in (TCS26)
from `e_n` to `s_n` equals

\[
 {K_0^{1+\sigma}-(2K)^{1+\sigma}r_n\over1+\sigma}.          \tag{TCS28}
\]

Choose the fixed `K0` so the exponential is at most `f^p` for all
sufficiently large `n`. From the endpoint `R=e_n`, (TCS11) with `b=p`
and the uniform `C^p` bound on `phi` give terminal error at most
`C J r_n^{p/sigma}`. Increasing the initial digit index once more yields

\[
 E[Y\phi(\tau/r_n)\mid\mathcal G_n]\le C f^p J_{T_n}.      \tag{TCS29}
\]

All clocks and endpoint weights in this assertion belong to this same
original law. No accepted mass is restarted on a different law.

## 7. Terminal digits and one null time carrier

Let `g_n(t)` be a smooth periodic function of `t/r_n`, between zero
and one, equal to zero where `z(t/r_n)<=2g` and equal to one where
`z(t/r_n)>=3g`. It has Lipschitz constant `C/(g r_n)`. Where it is
positive, `phi(t/r_n)>=c g^p`, once `A` is large. Hence (TCS29) implies

\[
 E[Yg_n(\tau)\mid\mathcal G_n]\le\delta J_{T_n},
 \qquad\delta=C(f/g)^p=C A^{-cp/2}.                        \tag{TCS30}
\]

This conditional bound alone is supplemented by an actual cross-digit
correlation estimate. Fix `0<b<min(1,sigma)`, and put

\[
 H_i=Yg_i(\tau),\qquad D_i=H_i-E(H_i\mid\mathcal G_i).
\]

For `n>i`, the \(\mathcal G_n\)-measurable approximation to `H_i` is
`J_{T_n}g_i(F_{T_n})`, defined as zero on an earlier wide exit.
Equations (TCS11)--(TCS12), boundedness and Lipschitz continuity give

\[
 E|H_i-J_{T_n}g_i(F_{T_n})|
 \le C\left[(s_n^{1+1/\sigma}/r_i)^b+s_n^{b/\sigma}\right]
 \le C A^{-\gamma(n-i)},\quad \gamma={b\over1+\sigma}>0.    \tag{TCS31}
\]

The constants may depend on the fixed `g,K0`, but not on `i,n`.
The first term uses the **accepted** forecast error and the second
pays loss of the own-history weight. Since \(\mathcal G_i\subset\mathcal G_n\),
subtract this measurable approximation minus \(E(H_i\mid\mathcal G_i)\) when pairing
with `D_n`. Thus

\[
 |E D_iD_n|\le C A^{-\gamma(n-i)},\qquad
 E\left|{1\over N}\sum_{n=1}^N D_n\right|^2\le C/N.        \tag{TCS32}
\]

Chebyshev and Borel--Cantelli along `N=k^2`, followed by bounded
interpolation, show that these averages tend to zero almost surely.
At a retained crossing the continuous-position hitting time is
predictable, and an absolutely continuous jump compensator gives no
velocity jump at that time. Therefore `J_{T_n}->Y`. On an earlier
wide exit, `T_n=zeta` and `J_{T_n}=0` eventually. Taking Cesaro means
in (TCS30) yields, on `{Y>0}`,

\[
 \limsup_{N\to\infty}{1\over N}
  \sum_{n=1}^N1_{\{z(A^n\tau)\ge3g\}}\le\delta.           \tag{TCS33}
\]

Let `B` be the Borel subset of the fixed crossing-time interval defined
by (TCS33). A good digit restricts the next base-`A` symbol to at most
`L=6gA+4` possibilities. For any `delta'>delta`, each threshold piece
of `B` has prefix covering exponent at most

\[
 D_*={ (1-\delta')\log L+\delta'\log A+
       H_{\rm bin}(\delta')\over\log A}.                  \tag{TCS34}
\]

The finite ignored prefix and ambiguous expansion endpoints cost only
constant factors. Take `delta'=2delta` for large `A`. Since
`log L/log A=1-c/2+o(1)` and `delta->0`, enlarge `A` in the previous
parameter choices so `D_*<=1-c/4<1`. Countable stability of packing
dimension over threshold pieces gives `dim_P B<=D_*`. Equation
(TCS33) proves (TCS4).

## 8. Genuine finite approximations and failure of time-density UI

For fixed `N`, `q_N/lambda` differs from one only in a finite annulus
bounded away from zero, with a uniformly bounded predictable intensity
on that annulus. The finite-annulus Poisson likelihood therefore makes
the `q_N` path law absolutely continuous relative to the additive
`lambda`-stable kinetic law with the same entrance distribution. One
can verify the likelihood directly with the bounded finite-rate
exponential martingale. Its drift correction vanishes because
`(q_N-lambda)(w)` is even. This is the same interlaced law as in §5.

Under the additive reference, the initial distance `R0` is independent
of the velocity path. Before loss of the quiet weight the map
`t -> integral_0^t V_s ds` is strictly increasing, with speed at most
`5/4`. Exact one-dimensional coarea in `R0` gives an absolutely
continuous retained crossing-time law, with density bounded by
`(5/4)||density(R0)||_infinity`. Path-law absolute continuity then
implies `nu_N<<dt`; no uniform bound for its density is claimed.

Along the weak-law subsequence from §5, retained crossing functionals
converge. Indeed, on every path with positive limiting retained weight,
the position crossing is transverse, occurs strictly inside the common
time horizon, and the velocity has no jump there. Uniform convergence
of positions and Skorokhod convergence of velocities then give the
crossing times, the running maxima up to them and their weights. Where
the limiting weight is zero, continuity of `chi` makes any such
contribution vanish; a subsequence with weights bounded below would
instead force a transverse retained limit crossing. This proves
`nu_N=>nu` for bounded continuous time tests.

If the densities of `nu_N` were uniformly integrable on the fixed compact
interval, every weak limit would be absolutely continuous. Equivalently,
use open neighborhoods of the null carrier `B` with arbitrarily small
Lebesgue measure and apply Portmanteau. This contradicts (TCS4), proving
the last assertion of the theorem.

## 9. What this leaves open for the target

The row uses a rough dependence on the forecast at infinitely many
scales, with one fixed positive lower floor. This does not supply any
common classical sharp field whose full receiving curvature and
two-sided material work are small on two opposite native populations.
Those extra conditions can still rule out the constructed interface.
The precise conclusion is that a proof which charges a native bad-time
set using **generic transverse-crossing absolute continuity** needs a
new native source premise: even a positive stable lower compensator,
bounded transverse velocities, a smooth initial spatial density, and
genuine full finite approximations do not give that absolute continuity.

Version 1, blob `7f2a9dfd13b21a6fe7b9cc474b0b7ceca1974c8a`, is preserved
in `../versions/communication_singular_transverse_crossing_times_v1.md`.
Version 2 explicitly distinguishes the stopping-time history sigma fields
from the scalar forecast in Sections 6--7. This is the full-history
conditioning used in the proof and independently reconstructed in the
version 1 audit; no scalar-forecast sufficiency claim is made.
