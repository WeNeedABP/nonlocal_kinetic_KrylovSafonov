# A full receiving-tail minorant with a strict conditional lag gain

**FTL31 v1, 18 November 2026.** Author: `/root/communication`.
Status: auxiliary theorem, written proof; independent review requested.
This note concerns the actual scalar path and own-record setting of
DRS30, not a frozen-coefficient comparison process. It does not resolve
the unrestricted Holder target.

The inherited input is DRS30, sections 2--3, in
`research/2026-11-18-afternoon-continuation/notes/communication_survivor_potentials_and_scalar_retry_rate.md`,
frozen Git blob `eeb1c8c3e478c25bdba8483f2faed0f543e1c34a`.
Its first-record compensation and own-record Radon--Nikodym retention
are used below. The complete calculation is repeated with a different
receiving channel. Unlike its single shell, this channel retains the
whole eligible positive velocity tail.

## 1. Actual path setting and compact input

Fix `0<sigma<2`. Each of two given scalar original kinetic laws has

\[
 X_t=X_s+\int_s^t V_u\,du
\]

and an even-in-increment predictable jump density between
`lambda |w|^(-1-sigma)` and
`Lambda |w|^(-1-sigma)`, with no continuous velocity martingale
and zero symmetric truncation drift. The laws and histories may differ.
The true conditional maximal estimate is

\[
 \mathbb P\{\sup_{0\le u\le h}|V_{s+u}-V_s|>a
                   \mid\mathcal F_s\}
          \le C_*h a^{-\sigma}.                           \tag{1}
\]

At a common deterministic stage start `s`, select equal original
subpopulations of mass `r` supported on

\[
                  |X_s|\le R,\qquad |V_s|\le M_0,          \tag{2}
\]

where `R>=0` and `M_0>=0`. A common Galilean chart may be used
before imposing (2). Fix a stage duration `h>0` and set

\[
 a=(4C_*h)^{1/\sigma},\quad M=M_0+a,\quad Q=R+hM,
\]
\[
 C_0=M+2R/h,\qquad D=C_0+M=2M+2R/h.                       \tag{3}
\]

The full-stage quiet event

\[
       G=\{\sup_{0\le u\le h}|V_{s+u}-V_s|\le a\}
\]

has mass at least `3r/4` under each selected population. In
particular, on `G` one has `|V_t|<=M` throughout the stage.

## 2. The complete eligible tail and its common record measure

On the predictable event that the path has remained quiet and no tag
has yet occurred in this stage, reserve actual postvelocity marks

\[
             c>C_0,\qquad
             j(c)\,dc\,dt=\lambda(c+M)^{-1-\sigma}\,dc\,dt.
                                                                  \tag{4}
\]

This is an admissible thinning of the actual jump kernel:
`c+M>=|c-V_(t-)|` whenever `|V_(t-)|<=M`. Its total intensity
is finite. Every mark in (4) has `c>M`; therefore a path in the
full-stage event `G` has no previous tag in this channel.

For a quiet original path and a fixed `c>C_0`, define the local
characteristic intercept

\[
                     F_c(t)=X_t-(t-s)c.
\]

It is absolutely continuous and strictly decreasing, with almost
everywhere derivative in `[-(c+M),-(c-M)]`. Moreover,

\[
 F_c(s)\ge -R,\qquad
 F_c(s+h)\le R+hM-hc=-R-h(c-C_0).
\]

Consequently its image contains the whole interval

\[
                       J_c=[-R-h(c-C_0),-R],              \tag{5}
\]

and the pushforward of `dt` under `F_c` dominates
`(c+M)^(-1) db` on `J_c`. This elementary assertion follows
by the substitution theorem for a strictly monotone absolutely
continuous map whose derivative has absolute value at most `c+M`.

Apply first-point compensation to the positive actual record measure,
then restrict the expectation on its compensator side to `G`.
This gives the common positive minorant of each genuine first-record
label law

\[
 \boxed{\quad
 \eta(db,dc)=\frac{3r\lambda}{4}(c+M)^{-2-\sigma}
       {\bf1}_{\{c>C_0,\ b\in J_c\}}\,db\,dc .
       \quad}                                             \tag{6}
\]

As in DRS30, `G` is used only after the positive compensation
identity. A selected receiving path is not asserted to satisfy the
future event `G`. Realizing (6) uses the density of `eta` with
respect to each actual first-record label law, evaluated at that
margin's own observed record, with an independent retention coin.
The retained record times are therefore honest own stopping times.

Pair the accepted records over their identical `(b,c)` labels.
Since the stage start is common, equality of local intercepts gives
equality of the full physical labels `(X_T-Tc,c)`. In a Galilean
chart, converting back adds the same deterministic shift to the
intercept and the same velocity center to both receiving velocities.

The common mass is explicit:

\[
 \boxed{\quad
 m=\eta(\mathbb R^2)
   =\frac{3r\lambda h}{4\sigma(\sigma+1)}D^{-\sigma}.
       \quad}                                             \tag{7}
\]

Indeed, writing `v=c-C_0`,

\[
 \int_{C_0}^{\infty}(c-C_0)(c+M)^{-2-\sigma}\,dc
 =\int_0^\infty v(v+D)^{-2-\sigma}\,dv
 =\frac{D^{-\sigma}}{\sigma(\sigma+1)}.
                                                               \tag{8}
\]

The domination by actual subprobability record laws already implies
`m<=r`; no independent probability normalization is imposed.

## 3. Actual lag and its normalized distribution

Each retained actual record was taken while the original prehistory
was quiet, hence `|X_T|<=Q`. Equal labels therefore imply the
pointwise estimate

\[
 \Delta:=|T_1-T_0|
 \le \min\{h,2Q/c\}
 =h\min\{1,D/c\}.                                         \tag{9}
\]

The inequality is valid for every output joining over (6). It makes
no independence assumption about the two receipt times.

Under the normalized common label law `eta/m`, the variable

\[
           U=(c+M)/D,\qquad z=M/D\in(0,1/2]
\]

has density

\[
   \sigma(\sigma+1)(u-1)u^{-2-\sigma}{\bf1}_{\{u>1\}}\,du.
                                                              \tag{10}
\]

Thus the sharp bound directly supplied by (9) is

\[
 \frac1m\int\Delta^q\,d\pi
       \le h^q\,\mathcal B_{\sigma,z}(q),                  \tag{11}
\]
\[
 \mathcal B_{\sigma,z}(q)
 =\sigma(\sigma+1)\int_1^\infty
     (u-1)u^{-2-\sigma}
       \min\{1,(u-z)^{-q}\}\,du<1
       \qquad(q>0).                                      \tag{12}
\]

Strictness follows from positive density on `u>1+z`. In
particular it does not require any temporal density or same-clock
overlap of the actual record laws.

A simpler closed-form upper estimate is useful for iteration.
Since `c=D(u-z)>=D(1-z)u>=Du/2`,

\[
 \frac1m\int\Delta^q\,d\pi
 \le h^q B_\sigma(q),\qquad
 B_\sigma(q)=
 \frac{2^q\sigma(\sigma+1)}{(\sigma+q)(\sigma+q+1)}.
                                                              \tag{13}
\]

For `0<q<=1` and `0<sigma<2`,

\[
                         B_\sigma(q)<1.                 \tag{14}
\]

To verify this, `log B_sigma` is strictly convex, equals zero
at zero, and at one equals
`log(2 sigma/(sigma+2))<0`. A convex function lies below its
chord on `[0,1]`, proving (14).

The logarithmic gain can also be obtained directly, without
differentiating a moment inequality at zero. By (9)--(10),

\[
 \frac1m\int\log(\Delta/h)\,d\pi
 \le -g_{\sigma,z},\qquad
 g_{\sigma,z}
 =\mathbb E\log^+(U-z)>0.                                \tag{15}
\]

The left side may equal minus infinity; its positive part is zero.
Using `U-z>=U/2`,

\[
 g_{\sigma,z}\ge
 \mathbb E\log U-\log2
 =\frac1\sigma+\frac1{\sigma+1}-\log2
 \ge\frac56-\log2>0.                                    \tag{16}
\]

Here (10) gives
`E log U=1/sigma+1/(sigma+1)` by elementary integration.
The last bound holds throughout the target range `0<sigma<2`.

One may reserve both tails, using the reflected channel for
`c<-C_0`. Their label supports are disjoint, the full quiet
event excludes previous tags of either sign, and their masses add.
This doubles (7), with the same normalized lag bounds (11)--(16).
No symmetry between the two original laws is needed for that
optional doubling.

## 4. Scope of the strict gain

The strict gain concerns the accepted common mass of one stage.
It does not say that its probability is close to one, that the
survivors have disappeared, or that `Delta` is below the input
natural time with high probability. In a geometric retry protocol,
later acceptance also incurs the logarithm of the larger physical
stage length. That waiting cost must be included before a sharp
profile contradiction can be inferred.

Unlike a single-shell lag bound, (13) retains the favorable tail
distribution of all true receiving velocities. It is compatible
with GLR31's compact extraction and nonnegative survivor-moment
deletion. If the common measure must be thinned to a prescribed
smaller mass, using a constant additional retention probability
preserves its normalized distribution (10) and all the lag gains.

The next obligation is a quantitative renewal or native-support
balance that offsets the waiting cost by this conditional gain.
No such full balance is asserted in this note.

