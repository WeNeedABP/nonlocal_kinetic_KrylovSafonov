# Transport records give rate-limited contact coverage

Author: `/root/kinetic_abp`, 2026-10-25.

Status: author-checked finite-scale contact theorem for `0<sigma<1`,
all dimensions. The comparison barrier and the contact-source integral
are explicit and use no occupation-density estimate. Their dependence
on the obstacle's spatial and velocity Lipschitz constants remains
material; no uniform ABP or Holder theorem follows yet.

## TRC1. The value and the quantitative velocity collision cost

Let `0<=u<=M` on `[0,T] x R^d x R^d`, with M>0. Assume u is smooth
enough in t,x for the transport chain rule, continuous at time zero,
and uniformly Lipschitz in x and v with constants L_x,L_v. Bounded
derivatives may be assumed for this finite-scale theorem. Let Gamma
be the actual controlled stopping value of u as in RTC1: backward
time, `dX=-Vdq`, pure-jump velocity, zero symmetric drift, and every
predictable even stable-type coefficient between lambda and Lambda.
One may instead take any specified nonempty family of such actual
laws, including its finite-cutoff versions.

Put `L=L_v+T L_x`. If L=0, the construction below works with G=0.
Otherwise define

\[
 G=C_{d,\sigma}\Lambda M^{1-\sigma}L^\sigma,
 \qquad C_{d,\sigma}=|S^{d-1}|
       \left({1\over1-\sigma}+{1\over\sigma}\right).
 \tag{TRC1.1}
\]

Every function F taking values in [0,M] and with velocity Lipschitz
constant at most L obeys `|L_kF|<=G`. Indeed split the absolutely
convergent jump integral at `|w|=M/L`, using `L|w|` inside and M
outside. This is valid for all coefficient bases and symmetric
small-increment truncations. It requires sigma<1.

## TRC2. A clipped transport-record barrier

Define the deterministic free-transport record with a waiting bonus,

\[
 R(t,x,v)=\sup_{0\le q\le t}
       [u(t-q,x-qv,v)+Gq],\qquad B=\min\{M,R\}.
 \tag{TRC2.1}
\]

Then `u<=B<=M`. For a fixed q the velocity Lipschitz constant of the
expression in brackets is at most `L_v+qL_x`; taking the supremum
and clipping at M preserves the bound L. Consequently `|L_kB|<=G`.

The dynamic inequality for the record is exact:

\[
 R(t,x,v)\ge R(t-h,x-hv,v)+Gh
       \quad(0\le h\le t).
 \tag{TRC2.2}
\]

It follows by retaining the candidate waiting times q>=h in TRC2.1.
Thus `TB>=G` on the portion below the cap, in the one-sided transport
sense and hence at a.e. differentiable point. At the cap B=M one
has `L_kB<=0`, and the active cap has nonnegative transport derivative.
Therefore

\[
 TB-L_kB\ge0
 \tag{TRC2.3}
\]

in the transport/absolutely-integrable-jump comparison sense for
every admissible coefficient. As in RTC, the finite variation of
small velocity jumps for sigma<1 and the Lipschitz jump bound justify
the actual-path supermartingale inequality. Localize finite path
images if necessary; B itself is bounded. At time zero B=u. Optional
stopping gives the uniform upper comparison

\[
 u\le\Gamma\le B.
 \tag{TRC2.4}
\]

In particular every point satisfying

\[
 u(t,x,v)\ge u(t-q,x-qv,v)+Gq
       \quad\text{for every }0\le q\le t
 \tag{TRC2.5}
\]

is a genuine contact `Gamma=u`. Denote this explicit Borel record
set by R_G. These are deterministic free-
characteristic G-records; no unknown density or probability of
reaching a prescribed set is present in the criterion.

## TRC3. Exact one-dimensional record identity along each characteristic

For fixed `(xi,v)`, let

\[
 a(t)=u(t,\xi+tv,v),\qquad
 m(t)=\max_{0\le s\le t}[a(s)-Gs].
\]

The running maximum of an absolutely continuous function is
absolutely continuous. At almost every time,

\[
 m'(t)=\mathbf1_{\{a(t)-Gt=m(t)\}}(a'(t)-G)_+.
 \tag{TRC3.1}
\]

For smooth a this follows by differentiating on strict-new-record
intervals and using that an AC function has derivative zero a.e.
on a level set; the general AC version follows by the same running-
maximum argument. The record points on the right satisfy TRC2.5.
Since `a'=Tu` along this characteristic,

\[
 \int_0^T\mathbf1_{R_G}(Tu-G)_+
             (t,\xi+tv,v)dt
 \ge [u(T,\xi+Tv,v)-u(0,\xi,v)-GT]_+.
 \tag{TRC3.2}
\]

Indeed the integral over records equals `m(T)-m(0)` and is at least
the displayed positive endpoint increase. Formula TRC3.2 retains
only genuine contacts of the rate-limited value.

The original obstacle has velocity Lipschitz constant L_v<=L, so
`M^+u<=G` for the increment-even Pucci upper operator. Hence

\[
 (Tu-G)_+\le(Tu-\mathcal M^+u)_+.
\]

The same lower bound TRC3.2 therefore holds with the positive
original contact source in place of `(Tu-G)_+`. Using the explicit
Borel subset R_G avoids any need to establish measurability of the
entire all-controlled-laws contact set for this argument.

## TRC4. Projected contact-source coverage and the remaining scale loss

Let E be any bounded measurable set of characteristic labels
`(xi,v)`, and let V be a finite-measure velocity set containing its
velocity projection. Integrate TRC3.2 over E. The map
`(xi,v)->(x=xi+tv,v)` has Jacobian one at each time. If a nonnegative
measurable function g(t,x) bounds `(Tu-M^+u)_+` at every genuine
contact, then

\[
 |V|\int_0^T\int_{\mathbb R^d}g(t,x)dxdt
 \ge\int_E
 [u(T,\xi+Tv,v)-u(0,\xi,v)-GT]_+d\xi dv.
 \tag{TRC4.1}
\]

One may restrict the left integral to a measurable set containing
the spatial sweep of E if desired. For example, if u(0)=0,
`0<|V|<infinity`, and
`u(T,x,v)>=m>GT` on `E_x x V`, take the corresponding labels
`xi=x-Tv`. Then

\[
 \int_0^T\int g(t,x)dxdt\ge(m-GT)|E_x|.
 \tag{TRC4.2}
\]

This is a quantitative finite-scale contact-coverage statement for
the actual rate-limited envelope. It is not obtained by defining
the contact reaction and then assuming its occupation is controlled.

Its limitation is explicit: the waiting bonus is

\[
 GT=C_{d,\sigma}\Lambda M^{1-\sigma}
       (L_v+TL_x)^\sigma T.
\]

The useful horizon therefore shrinks when the obstacle has an
uncontrolled spatial Lipschitz constant. Also TRC4.2 contains the
spatial size of a high-value set; height at one point alone supplies
no uniform lower bound for that size. These losses prevent this
finite-scale theorem from being a uniform projected ABP estimate.
The specialized RTC barrier avoids the `T L_x` velocity-Lipschitz
loss for its monotone incoming tent strip, which is why it yields
fixed-time contacts in that example. A general replacement retaining
that advantage remains unproved.
