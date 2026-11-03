# Mixed colored work and a full-floor short-slab pressure countertest

Date: 3 November 2026. Author: `/root/intrinsic_pairing`.
Status: written auxiliary derivation; independent audit requested.
The target in `launch_message.txt` remains unresolved. The countertest below
uses genuine full stable laws and a genuine smooth original martingale
profile, but not the repository's macroscopic normalized sharp-failure
family. It refutes a stronger intermediate estimate, not the target.

## XBW1. Exact cross-work identity in the same KRC chart

Use the SAME fixed-K,R, genuinely killed scalar population of KRC/MC.
Write `nu=nu_0+nu_1` for its immutable-color decomposition. Superscripts
below denote colors, not powers. At one common positive observation scale,

\[
 \rho_i=\int\nu_i(dv),\quad j_i=\int v\nu_i(dv),\quad
 \rho_{i,<r}=\int_{v<r}\nu_i(dv),\quad
 j_{i,<r}=\int_{v<r}v\nu_i(dv).
\]

Let `C_i` be the true colored CDF, `G_i` its cumulative mass source,
`c_i=C_i composed with S^{-1}`, and `T_i` its complete original-threshold
normal current. The source, death, initial, terminal and threshold faces
are those of IBW1/MC11. Put `D=det DS`; use `D` rather than `J` here to
avoid confusing the determinant with a color label.

The inverse/forward cancellation gives the exact smooth identity

\[
 W_{ij}:=\nabla c_i\cdot\widehat H_{j,<r}
 =\frac{G_i\rho_{j,<r}+\rho_i j_{j,<r}-j_i\rho_{j,<r}}{D}.
 \tag{XBW1}
\]

This is the smooth representative of
`div(c_i That_j)-c_i div That_j`. KRC's same-chart Lipschitz colored CDF
and bounded base variation justify its intrinsic limit. A base-dependent
original profile has not been substituted for a fixed entropy test.

For `v` sampled from color 1 and `w` from color 0, define

\[
 P_r=\iint |v-w|\,
     1_{\{\min(v,w)<r<\max(v,w)\}}\nu_1(dv)\nu_0(dw)\geq0.
\]

Threshold endpoints do not matter after integration in `r`. Direct
expansion, with no row-symmetry assumption, yields

\[
 D(W_{01}+W_{10})
 =G_0\rho_{1,<r}+G_1\rho_{0,<r}-P_r.\tag{XBW2}
\]

Indeed its streaming numerator is
`int (v-w)(1_(v<r)-1_(w<r)) dnu_1 dnu_0=-P_r`.
Its antisymmetric companion is

\[
 D(W_{01}-W_{10})
 =G_0\rho_{1,<r}-G_1\rho_{0,<r}+B_r,\qquad
 B_r=\iint(v-w)(1_{v<r}+1_{w<r})\nu_1(dv)\nu_0(dw).
 \tag{XBW3}
\]

`B_r` has no universal sign. Neither positivity of `P_r` nor finiteness of
both terms eliminates it from an individual cross-work expression.

## XBW2. A genuine favorable symmetric sign, with its boundary convention

On an open physical time interval where these populations have only genuine
death and locally color-mass-conservative jump sources,

\[
 q_i\leq0,\qquad G_i(t,x)=q_i(t,(-\infty,x])\leq0.
 \tag{XBW4}
\]

The original-law individually killed population has this property. In the
GSL/GSC experiment the distinguished event changes velocity at the same
position with the same immutable color; its phase source has zero local
color-mass projection. Thus it does not change (XBW4). Its full phase source
is still present in `div T_i` and in the other chart coefficients.

Positive common observation preserves (XBW4), and therefore

\[
 W_{01}+W_{10}\leq0.\tag{XBW5}
\]

This sign survives the KRC/MC normal-current limit, for nonnegative compact
tests, by the intrinsic product convergence. It does not require assigning
an arbitrary ambient gradient representative on a singular current.

For clarity, with a scalar compact test `zeta`, the complete identity is

\[
 \begin{split}
 \langle W_{01}+W_{10},\zeta\rangle
 ={}&-\int \nabla\zeta\cdot(c_0\,d\widehat T_1+c_1\,d\widehat T_0)\\
    &-\int\zeta(c_0\,d\operatorname{div}\widehat T_1
                        +c_1\,d\operatorname{div}\widehat T_0).
 \end{split}\tag{XBW6}
\]

All actual boundary terms occur in the second line. If a time interval is
cut out, its positive initial and negative terminal faces must be added.
They are not part of the interior nonpositive source assertion (XBW4).
Multiplying currents by a cutoff introduces its exact signed derivative
face. The sign is a statement about the whole work, not permission to
discard a face. It does not alone give structural communication, and it
does not pay (XBW3) or an intermediate-original-profile trace.

## PCT1. The precise stronger estimate being tested

The unpaid chart-fidelity term has the form

\[
 DS\,[h_{1,<r}-U(t,x,r)h_{<r}],\qquad
 h_{<r}=h_{0,<r}+h_{1,<r}.\tag{PCT1}
\]

Its chart density is (PCT1) divided by `D`; its total variation after change
of variables is the physical integral of the absolute numerator.
A bound tending to zero with the ordinary original-profile receiving energy
on *every* short slab, with constants independent of the slab's duration and
initial geometry, is false even at fixed genuine fidelity/velocity stops.
The counterexample is to that universal auxiliary assertion.

Fix any `0<sigma<2`, and ONE constant scalar row

\[
 K(v,v+w)=c|w|^{-1-\sigma},\qquad c>0.
\]

It has the full lower and upper stable floors with fixed constants. Let
`L` be its generator and `Z` its symmetric stable Levy process. Choose a
smooth nondecreasing function `phi:R->[0,1]` such that

\[
 \phi=0\ \hbox{on }(-\infty,-3/4],\qquad
 \phi=1/2\ \hbox{on }[-1/3,1/3],\qquad
 \phi=1\ \hbox{on }[3/4,\infty).
\]

All its derivatives may be taken bounded. The centered-difference stable
integral gives `||L phi||_infinity<infinity`. For `T_h=2h`, define

\[
 U_h(t,v)=P_{2h-t}\phi(v),\qquad 0\leq t\leq2h,
 \tag{PCT2}
\]

where `P` is the same stable semigroup. This is a smooth bounded backward
martingale profile:

\[
 \partial_tU_h+L U_h=0,\qquad
 \|U_h-\phi\|_\infty\leq C_0h,
 \quad C_0=2\|L\phi\|_\infty.\tag{PCT3}
\]

Equivalently it is the forward classical stable solution `P_tau phi`
sampled with decreasing physical PDE time. It is independent of position.
This short-time construction does not assert a sharp solution on the target's
fixed interior time interval.

## PCT2. Actual paths, genuine stops, and ordinary fidelity

Take two independent copies of the SAME full stable process, with deterministic
initial phases

\[
 (X^0_0,V^0_0)=(h,-1),\qquad
 (X^1_0,V^1_0)=(-h,1),\qquad
 V^i_t=V^i_0+Z^i_t,\quad X^i_t=X^i_0+\int_0^tV^i_sds.
 \tag{PCT4}
\]

Their labels are `i=0,1`, with equal mixture weights `1/2`. Fix
`K>C_0+1`, independent of `h`, and kill each at its OWN actual stopping time

\[
 \theta_i=\inf\{t:|V^i_t|>2\ \hbox{or}\
                       |U_h(t,V^i_t)-i|>Kh\}\wedge2h.
 \tag{PCT5}
\]

The true post-death phase is retained in the death measure. The row before
death remains the full constant stable row. The death is not a pre-jump
velocity replacement. For sufficiently small `h`, every alive color-0
velocity is below `-1/3`, and every alive color-1 velocity is above `1/3`:
otherwise (PCT3) and the plateau value of `phi` contradict the fidelity
threshold. Thus the KRC same-time clearance holds uniformly, with `R=2`.

The event

\[
 E_h=\{\sup_{0\leq t\leq2h}|Z^0_t|\leq1/8,
             \ \sup_{0\leq t\leq2h}|Z^1_t|\leq1/8\}
\]

has probability at least `1-C h`, and neither particle dies before `2h`
on `E_h`. One direct proof of the probability bound splits marks at a
fixed small radius: large marks occur with probability `O(h)`; the
compensated small-mark martingale has bracket `O(h)`, so its maximal square
inequality gives the same bound. This works for every `0<sigma<2`.

Uniform bounds for the first two derivatives of `P_t phi` imply

\[
 \sup_{h,t,v}\Gamma U_h(t,v)<\infty,
 \qquad
 \mathbb E\int_0^{\theta_i}\Gamma U_h(t,V^i_t)dt\leq C h.
 \tag{PCT6}
\]

Here `Gamma U=int[U(v+w)-U(v)]^2 K(v,v+w)dw` and the bound follows by
splitting at `|w|=1`. The stopped original profile is a genuine bounded
martingale up to its retained post-stop value. Its expected total bracket
is `O(h)`, including any stopping jump. Its initial error from label `i`
is `O(h)`, and its genuine alive error is at most `Kh`.

The entire physical threshold current on a fixed strip has mass `O(h)`:
its horizontal part uses mass at most one and alive velocity bounded by
two, and RHF's positive original-row vertical flux is bounded by
`C_L rho`. Hence bounded original-U fidelity against the *physical current*
is also `O(h)`. This statement does not assign a small intermediate-r error
to the true initial/terminal threshold faces.

## PCT3. Common observation and an order-one chart-error lower bound

First use a positive compact spatial kernel `varphi_e`, and set
`g_e=varphi_e*check(varphi_e)`. Let all moments and sources below come from
that SAME observed alive mixture. On the threshold strip

\[
 \mathcal R=[-1/4,1/4]
\]

the alive support separation gives exactly

\[
 h_{1,<r}=0,\qquad h_{<r}=h_{0,<r}=(\rho_0,j_0),\qquad
 U_h(t,r)\geq1/3\quad(h\hbox{ small}).\tag{PCT7}
\]

Let `G=G_0+G_1` be the cumulative TOTAL mass source; it is nonpositive
on the interior slab because it consists only of genuine deaths. In the
same MC chart,

\[
 (DS\,h_{0,<r})_2
 =(G-j)\rho_0+(1+\rho)j_0
 =j_0+G\rho_0-(\rho_0j_1-j_0\rho_1).
 \tag{PCT8}
\]

All three terms on the right are nonpositive: `j_0<0`, `G<=0`, and all
alive color-1 velocities exceed all alive color-0 velocities. Therefore

\[
 \big(DS[h_{1,<r}-U_h(t,r)h_{<r}]\big)_2
 \geq\frac13(\rho_0j_1-j_0\rho_1)\geq0.
 \tag{PCT9}
\]

This lower bound is independent of the clock's first entry `a`. In
particular, adding the lawful normalized-time clock `dt/h` does not
remove it.

Put `D_t=X^1_t-X^0_t` and `W_t=V^1_t-V^0_t`. On `E_h`,

\[
 D_0=-2h,\qquad 7/4\leq W_t\leq9/4,
 \qquad D_{2h}\geq3h/2.
\]

Choose `e` small enough that `supp g_e` is contained in `(-h/2,h/2)`.
On `E_h`, every visit to that support lies in
`[2h/3,10h/7]`. Fix a smooth `0<=zeta_h<=1`, equal to one on this
closed interval and supported in `(h/2,3h/2)`. Its derivative is `O(1/h)`.
The pathwise absolutely continuous change of variables `dD_t=W_tdt`
then gives

\[
 \int_0^{2h}\zeta_h(t)g_e(D_t)W_tdt=1
 \qquad\hbox{on }E_h.\tag{PCT10}
\]

Off this event, the alive cross integrand is still nonnegative. The
same-time spatial overlap formula and the two mixture weights give

\[
 \int_0^{2h}\!\int_{\mathbb R}
       \zeta_h(t)(\rho_0j_1-j_0\rho_1)\,dx\,dt
 =\frac14\mathbb E\int_0^{\theta_0\wedge\theta_1}
       \zeta_h(t)g_e(D_t)W_tdt
 \geq\frac14(1-Ch).\tag{PCT11}
\]

The equality uses the independent actual path laws, not independently
drawn counterfactual post-jump futures.

For EACH fixed `h,e`, now convolve every phase/current/source/chart field
in time by one common kernel and let its width go to zero, always smaller
than `h/4`. Assert the source sign (PCT8)--(PCT9) on the support of
`zeta_h`; it is separated from both actual time faces, so a positive
initial restriction face cannot contaminate its cumulative source. The bounded
alive velocities make all relevant products locally integrable, so the
KRC/BCI time-after-space passage gives (PCT8)--(PCT11) in the limit.
Alternatively choose the time width by a diagonal with an error smaller
than `h`. `U_h` has a bounded time derivative, so replacing its latent
time by observed time contributes only `O(delta)` to its value. Alive
velocities remain on the separated plateau sides; the temporal modulus
criterion in KRC is satisfied by choosing `delta` sufficiently small
relative to `h`. Actual death-source atoms remain in the common source.

Combining (PCT9)--(PCT11) and integrating over `mathcal R` yields

\[
 \liminf_{h\downarrow0}\liminf_{e\downarrow0}
 \int_{\mathcal R}\!\int_0^{2h}\!\int
 \zeta_h(t)\left|DS\,[h_{1,<r}-U_h(t,r)h_{<r}]\right|\,dx\,dt\,dr
 \geq\frac{|\mathcal R|}{12}>0.\tag{PCT12}
\]

The common chart images lie in one bounded chart box: alive total mass,
the bounded `arctan` cumulative, and total source-clock variation are
uniformly bounded. Thus this is a local chart-mass obstruction, not mass
escaping to infinity. Dividing the integrand by `det DS` and integrating
in chart coordinates gives the same lower bound exactly.

## PCT4. Faces and the exact non-target scope

The actual current's divergence contains the following faces, all retained:

* the positive initial threshold distribution at time zero;
* the true negative post-death threshold measure from (PCT5);
* the negative terminal threshold distribution of survivors at `2h`;
* RHF's changed threshold faces on the retained strip; and
* any derivatives of a smooth physical localization used before pushing.

The crossing on `E_h` is retained by the explicit central cutoff `zeta_h`
in PCT3. Its derivative is `O(1/h)`; its complete signed face remains in the
localized boundary. Such normalized-time faces can have order-one
intermediate-U error. The sharp initial and terminal threshold faces
also need not have small intermediate-r error. No cancellation involving
these faces is denied by (PCT12), which is an absolute horizontal-current
fidelity statement.

What fails is a uniform implication from small ordinary receiving energy
and small fixed-physical-current fidelity to small DS-amplified horizontal
receiver error, without an additional macroscopic-time/initial-law input.
The profile, row, original martingale, same-chart stops, full receiving
tails and common observation are genuine. The missing sharp-family
properties include a fixed positive normalized age/duration and the actual
macroscopic anchor/profile package from the repository's Hölder-failure
reduction. The displayed construction also has NO distinguished forced
uniform-ball source with order-one selected probability and small genuine
POSTvalue error, as required by GSL/GSC. Its ordinary receiving energy
`O(h)` does not imply a small conditional selected-source error; a ball
that reaches both plateau sides gives order-one such error for this
velocity-only profile. The missing source premise is separate from the
duration issue and is not supplied by PCT6. Kinetic rescaling to unit
duration sends the incoming velocities
to magnitude `h^(-1/sigma)`; this is not that fixed bounded-anchor family.

FFC in `covariance_full_floor_short_time_calibration.md` previously refuted
a short-time information-loss payment of a different frozen finite-annulus
current, for `1<sigma<2`. PCT instead targets the forward-chart ORIGINAL-U
horizontal receiving error itself, uses genuine fidelity/velocity deaths,
and works for every `0<sigma<2`. Neither result is a target counterexample.

## Next mathematical question

Can the actual fixed-positive-age sharp family supply enough uniform
integrability of the spatial overlap pressure to exclude PCT's concentration?
An initial-density hypothesis or the additive constant-row semigroup can
pay this interface, but neither may be inserted into the target. The next
note derives that conditional bound explicitly and tests its transfer to
actual selected-source laws.

## Exact source versions inspected

* KRC `entropy_fixed_stop_colored_cdf_chart.md`, blob
  `adaf278289aef39f6246b198691d3dfbe3ca9c47`.
* MC `root_measure_clock_bounded_moment_chart.md`, read in full locally.
* IBW `copy_intrinsic_binary_entropy_work.md`, blob
  `e49f6b3538c4bbb0994b66e744743b810e81c5d6`.
* BCI `copy_bounded_moment_binary_current_interface.md`, blob
  `6df7a4e034721f2202fc7cced87ae58b2c8909b8`.
* `root_closing_interface_check.md`, blob
  `99c759038076609c868b34fadba5c19e9825ed5d`.
* FFC `covariance_full_floor_short_time_calibration.md`, read in full.

All displayed XBW and PCT calculations are derived above. No formal
verification or complete-target resolution is asserted.
