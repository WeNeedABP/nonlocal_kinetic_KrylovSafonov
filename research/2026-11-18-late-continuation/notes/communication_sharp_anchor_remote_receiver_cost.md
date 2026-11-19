# Remote receiver cost is not controlled by the static sharp anchor

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **RAC31**, version 1.
Status: proved sharp-anchor interface countertest, not a kinetic solution
or an obstruction to the requested Hölder theorem.

The early-tail communication question has a precise additional source
obligation. MAP29 gives nonnegative individual slacks, zero initially,
and their full original-law work is `O(alpha H)`. It is tempting to
replace the resulting `alpha/p` cost per rare accepted large-velocity
record by `O(alpha log R)`, using only the exact sharp anchor and its
entire receiving fiber. The static anchor does not give that improvement,
even after imposing both anchor equations with zero material jets.
Any successful improvement must use actual evolution or source
information away from the two anchors.

The relevant previously proved source is MAP29, blob
`e9f02d2a93d73c5b5c2eb4af031deccbac603d63`,
`research/2026-11-18-morning-continuation/notes/native_marginal_anchor_barriers_asynchronous_path_ranges.md`.
Its complete statement and proof were reread at this use point. The
static estimates below concern the same eighth-power sharp gauge; they
do not replace MAP's genuine martingales by the constructed data.

## 1. Statement at one fixed structural tuple

Fix any `d>=1`, `0<sigma<2`, and **strict** contrast `0<lambda<Lambda`.
Write `nu(dv)=|v|^(-d-sigma)dv` and

\[
 d_0((x,v),(y,w))=(|v-w|^8+|x-y|^{8/(1+\sigma)})^{1/8},
 \qquad L(z)={1\over8}\log(1+|z|^8).                 \tag{RAC1}
\]

There are two fixed even rows `q_i(v)` in `[lambda,Lambda]`, fixed
positive constants `gamma,C`, and a fixed nonnegative radial smooth
function `psi` supported in `1<|v|<2`, such that the following holds.
For every sufficiently large `R` and all sufficiently small positive
`alpha` (the permitted ceiling may depend on `R`), there are bounded
smooth velocity data `u_0,u_1` on the spatial fibers `x_0=0`, `x_1=e_1`
with:

\[
 u_0(0)=0,\quad u_1(0)=1,\qquad
 |u_i(v)-u_j(w)|\le d_0((x_i,v),(x_j,w))^\alpha;        \tag{RAC2}
\]

\[
 \int q_0(v)[u_0(v)-u_0(0)]\nu(dv)=0,
 \qquad
 \int q_1(v)[u_1(v)-u_1(0)]\nu(dv)=0.                 \tag{RAC3}
\]

All these are full, untruncated receiving integrals. The rows and the
constants do not change with `R` or `alpha`. In particular both
instantaneous anchor equations are compatible with zero material
jets. This avoids a defect of a positive spike on both fibers without
any compensating mode: that simpler spike has the wrong first time
derivative of the sharp contact.

The exact static MAP slacks on the respective receiving fibers are

\[
 r_0(v)=e^{\alpha L(v)}-1+u_0(v),\qquad
 r_1(v)=e^{\alpha L(v)}-u_1(v).                        \tag{RAC4}
\]

They satisfy

\[
 r_i\ge0,\quad r_i(0)=0,\qquad
 \int q_i(v)r_i(v)\nu(dv)\le C\alpha.                 \tag{RAC5}
\]

Nevertheless, on a fixed relative subannulus `A_R` of `R<|v|<2R`,

\[
 \inf_{A_R}r_i\ge\gamma\alpha R^\sigma,
 \qquad \int_{A_R}q_i\,d\nu=c\lambda R^{-\sigma}.      \tag{RAC6}
\]

Thus their conditional receiving averages on that annulus have order
at least `alpha R^sigma`, whereas their full receiving work is
`O(alpha)`. In particular no bound `C alpha(1+log R)`, with `C`
independent of `R`, follows from (RAC2)--(RAC5), even together with
the two zero anchor generators (RAC3).

## 2. A smooth common mode compatible with the full sharp constraint

Choose disjoint radial annuli `A_1={2<|v|<3}` and
`A_2={5<|v|<6}`. Let `phi_j` be nonnegative radial smooth functions
compactly supported there, normalized by

\[
 \int\phi_j\,d\nu=1,
 \qquad b=\phi_1-\phi_2.                              \tag{RAC7}
\]

Choose radial `chi` with `0<=chi<=1`, equal to one on
`1<=|v|<=7`, and zero outside `1/2<|v|<8`.
Set `delta=K epsilon^(8/7)`, where `K` is a fixed sufficiently large
constant depending only on this chosen smooth `b`. For all small
`epsilon>0`,

\[
 \delta[\chi(v)+\chi(w)]
       +\epsilon[b(v)-b(w)]\ge-L(v-w).                \tag{RAC8}
\]

Here is the complete cross-cost check. If `|v-w|>=1`, then
`L(v-w)>=log(2)/8`, while
`epsilon |b(v)-b(w)|<=2 epsilon ||b||_infty`.
Choose `epsilon` so the latter is no larger than `log(2)/8`.
If `|v-w|<1` and `b(v)!=b(w)`, at least one point belongs to the
support of `b`; both points then lie in `1<|v|<7`, so both `chi`
values equal one. With `D=||grad b||_infty`,

\[
 L(v-w)\ge |v-w|^8/16,
 \qquad \sup_{h\ge0}(\epsilon D h-h^8/16)
             \le C_D\epsilon^{8/7}.                 \tag{RAC9}
\]

Taking `2K>=C_D` proves (RAC8). If the two `b` values are equal,
the claim is immediate. The cushion `delta=o(epsilon)` is essential:
a varying common mode with exactly zero same-velocity cross deficit
would violate the sharp cost at nearby unequal velocities.

Fix a radial `psi>=0`, smooth and supported in `1<|v|<2`, with
`psi>=1` on a smaller annulus. Put

\[
 T=\int\psi\,d\nu>0,\quad
 s_R(v)=\gamma R^\sigma\psi(v/R),\quad
 \int s_R\,d\nu=\gamma T.                             \tag{RAC10}
\]

For `R>=16` define

\[
 a_R=\delta\chi+\epsilon b+s_R,
 \qquad c_R=\delta\chi-\epsilon b+s_R,\qquad
 u_0=\alpha a_R,\quad u_1=1-\alpha c_R.                \tag{RAC11}
\]

By (RAC8) and `s_R>=0`,

\[
 a_R(v)+c_R(w)\ge-L(v-w).
\]

Consequently

\[
 u_1(w)-u_0(v)
   \le1+\alpha L(v-w)
   \le e^{\alpha L(v-w)}
   =d_0((0,v),(e_1,w))^\alpha.                        \tag{RAC12}
\]

For each fixed `R`, the other cross orientation is automatic when
`alpha` is small enough that all values of `u_0` are below all values
of `u_1`. The same-fiber bounds follow just as explicitly: on
`|v-w|<=1`, require
`alpha max(Lip(a_R),Lip(c_R))<=1` and use
`|v-w|<=|v-w|^alpha`; on `|v-w|>=1`, require the oscillations of
`alpha a_R` and `alpha c_R` to be at most one. These are finitely
many conditions for fixed `R`, compatible with arbitrarily small
positive `alpha<min(1,sigma/2)`. Both functions vanish in the
required normalized sense near `v=0`. This proves (RAC2).

The metric `d_0` is a metric: `|x-y|^(1/(1+sigma))` is a metric
and the eighth-power product of two metrics satisfies the triangle
inequality. For `alpha<=1`, `d_0^alpha` is again a metric. Hence
the fiber data have a global bounded extension with this same
modulus: apply the infimum extension and then clip to the range of
the fiber data. Its sharp seminorm is exactly one by the two
anchors. This is only a bounded Hölder extension; no global
classical solution is asserted or needed for this interface test.

## 3. Both exact anchor generators can be balanced with fixed rows

Write

\[
 E=\int\chi\,d\nu,\qquad N_j=\nu(A_j).
\]

First choose `epsilon` sufficiently small that, in addition to the
preceding requirements,

\[
 \delta\max(N_1,N_2)\le\epsilon/4,
 \qquad \lambda\delta E\le(\Lambda-\lambda)\epsilon/16.
                                                               \tag{RAC13}
\]

This is possible because `delta/epsilon=K epsilon^(1/7)` tends
to zero. Fix once and for all

\[
 \gamma={ (\Lambda-\lambda)\epsilon\over16\lambda T},
 \quad C_0=\delta E+\gamma T,
 \quad \theta_0={\lambda C_0\over\epsilon-\delta N_2},
 \quad \theta_1={\lambda C_0\over\epsilon-\delta N_1}.  \tag{RAC14}
\]

Then `0<theta_i<Lambda-lambda`; indeed (RAC13) gives
`theta_i<=(Lambda-lambda)/6`. Define the fixed even rows

\[
 q_0=\lambda+\theta_0 1_{A_2},\qquad
 q_1=\lambda+\theta_1 1_{A_1}.                          \tag{RAC15}
\]

The remote term is disjoint from both annuli. Since
`integral b dnu=0`, direct substitution gives

\[
 \int q_0 a_R\,d\nu
 =\lambda C_0+\theta_0(\delta N_2-\epsilon)=0,
 \qquad
 \int q_1 c_R\,d\nu
 =\lambda C_0+\theta_1(\delta N_1-\epsilon)=0.           \tag{RAC16}
\]

These identities prove (RAC3), with no principal-value ambiguity
because the fiber data are constant near the anchors. They also
show explicitly why a strict amount of row contrast suffices: the
moderate common mode has size `epsilon`, while the cross-deficit
cushion costs only `epsilon^(8/7)`. No row or structural tuple is
changed when the remote annulus is moved outward.

## 4. Exact slack accounting and the scope of the obstruction

The anchor cases of (RAC12) imply
`a_R(v)>=-L(v)` and `c_R(v)>=-L(v)`. Therefore (RAC4) is
nonnegative because `exp(alpha L)-1>=alpha L`.
By (RAC16),

\[
 \int q_i r_i\,d\nu
       =\int q_i(v)[e^{\alpha L(v)}-1]\nu(dv)
       \le C\alpha.                                  \tag{RAC17}
\]

The bound is uniform for `0<alpha<=alpha_0<sigma`: near zero the
integrand is at most `C alpha |v|^8`, and at infinity at most
`C alpha log(2+|v|)(1+|v|)^alpha_0`. Both full radial integrals
converge. The unweighted full slack integral has the same bound,
either by ellipticity or by direct use of `integral a_R dnu =
integral c_R dnu=C_0`.

On the smaller annulus where `psi(v/R)>=1`, all moderate terms
vanish and both rows equal `lambda`. Thus
`r_i>=alpha gamma R^sigma`, and scaling gives (RAC6).
Sending `R` to infinity, with `alpha` made small after each `R`,
defeats any proposed universal `C alpha(1+log R)` conditional
bound based on the listed static information.

The missing dynamical premise is explicit. These fiber data are
not shown to extend to an ancient classical profile for the chosen
rows; their globally extended field is not shown to obey either
kinetic source inequality away from the anchors. Their static
slacks are not asserted to remain nonnegative submartingales on a
positive time interval. Nor does this note produce a genuine
accepted record with the large deficit. It isolates the point at
which an early-tail proof must use more than sharp geometry, the
entire initial receiving budget, and the two instantaneous anchor
equations. MAP's actual-law estimates remain intact.
