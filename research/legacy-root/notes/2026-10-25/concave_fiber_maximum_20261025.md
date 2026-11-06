# A projected maximum estimate for nonnegative concave velocity fibers

Version CFM1, 2026-10-25. **Complete restricted auxiliary proof, self-checked
only.** This is a positive benchmark for the direct contact route. Velocity
concavity, zero exterior velocity values, and zero initial/inflow data are
additional hypotheses of the auxiliary maximum problem. They are not
hypotheses of the original Holder target.

## CFM1 — Statement

Let d>=1, sigma in (0,2), 0<lambda<=Lambda, and R>0. Let Omega be an
open spatial domain and 0<T<infinity. Suppose u is bounded,
nonnegative, continuous on the relevant initial/inflow boundary and
locally C1 in (t,x), C2 in v for |v|<R. Assume:

* for each (t,x), u(t,x,.) is concave on B_R;
* u(t,x,v)=0 for |v|>=R;
* u=0 initially and at every spatial boundary point reached by a
  backward free characteristic with |v|<R;
* in (0,T] times Omega times B_R,

\[
 Tu-L_Ku\le g(t,x),\qquad T=\partial_t+v\cdot\nabla_x,
                                                               \tag{CFM1.1}
\]

where g>=0 belongs to L1(dt dx) and L-infinity(dt dx), and K is any
of the full increment-even kernels with the stated ellipticity bounds.

The differential inequality may hold only almost everywhere, and
both source norms may be essential norms. The projected-source
structure makes the exceptional-set repair particularly simple;
it is given in CFM4. No continuity of g or of the kernel is assumed.

Put G=||g||_infinity and m=||g||_L1(dt dx). There is C depending only
on d,sigma,lambda,Lambda such that

\[
 \sup_{(0,T]\times\Omega\times B_R}u
 \le C R^{-d/(d+1)}
             G^{d/(d+1)}m^{1/(d+1)}.             \tag{CFM1.2}
\]

There is also the direct bound sup u<=4 T G. The exponent and
R-power in CFM1.2 come from averaging free characteristics, not from
a forward-law density estimate. The conclusion holds in every
dimension, including d=2,3.

## CFM2 — Concavity gives a fixed central region with negative collision

Fix a fiber and write U(v)=u(t,x,v). Put

\[
 \kappa=\frac18\sqrt{\lambda/\Lambda}\le\frac18.
\]

We prove, for |v|<=kappa R,

\[
 L_KU(v)\le-c_0 R^{-\sigma}U(v),\qquad
 c_0=\frac{\lambda|S^{d-1}|}{2\sigma}
                         (1+\kappa)^{-\sigma}.  \tag{CFM2.1}
\]

If U(v)=0, nonnegative concavity and v interior imply U identically
zero on B_R: for any y in B_R, continue the segment from y through v
to a further point in B_R and apply concavity at v. The zero exterior
then gives L_KU(v)=0. Hence assume U(v)>0.

Let p=grad U(v). The tangent plane of a concave function lies above
the function, and nonnegativity gives

\[
 U(v)+p\cdot(y-v)\ge0\quad(y\in B_R),
 \qquad |p|\le\frac{U(v)}{R-|v|}.
                                                               \tag{CFM2.2}
\]

For the centered difference delta_w^2 U:

* if both receiving velocities lie in B_R, concavity gives
  delta_w^2 U<=0;
* if both lie outside B_R, delta_w^2 U=-2U(v);
* if exactly one lies inside, the tangent-plane bound gives
  delta_w^2 U<=|p||w|-U(v).

The third case can occur only when
R-|v|<=|w|<=R+|v|. For a central v its positive part is therefore
bounded by

\[
 (\delta_w^2U)_+
 \le\frac{2\kappa}{1-\kappa}U(v)
   1_{\{(1-\kappa)R\le|w|\le(1+\kappa)R\}}.     \tag{CFM2.3}
\]

All |w|>(1+kappa)R belong to the second case. Using the symmetric
second-difference form of L_K, the positive annular contribution is
at most

\[
 P=\frac{\Lambda\kappa}{1-\kappa}U(v)
   \frac{|S^{d-1}|}{\sigma}R^{-\sigma}
       [(1-\kappa)^{-\sigma}-(1+\kappa)^{-\sigma}],
\]

whereas the magnitude of the negative far contribution is at least

\[
 N=\lambda U(v)\frac{|S^{d-1}|}{\sigma}
                       R^{-\sigma}(1+\kappa)^{-\sigma}.
\]

Since sigma<2,

\[
 \frac PN\le\frac\Lambda\lambda\frac\kappa{1-\kappa}
       \left[\left(\frac{1+\kappa}{1-\kappa}\right)^2-1\right]
 =4\frac\Lambda\lambda\frac{\kappa^2}{(1-\kappa)^3}
 \le\frac{32}{343}<\frac12.
\]

All other centered differences are nonpositive and may be discarded
for an upper bound. Hence L_KU<=P-N<=-N/2, proving CFM2.1. No pair
symmetry, coefficient continuity, or radial regularity is used.

## CFM3 — Every high fiber value gives a whole central velocity chunk

Let v_0 in B_R. For any |v|<kappa R, write

\[
 v=\tfrac14v_0+\tfrac34y,
 \qquad y=(4v-v_0)/3.
\]

Because kappa<=1/8, |y|<R/2. Nonnegative concavity gives

\[
 u(t,x,v)\ge\tfrac14u(t,x,v_0).                  \tag{CFM3.1}
\]

Thus a high value at an arbitrary velocity is represented on all of
the central ball B_(kappa R), whose size is fixed by the structural
parameters. This is the precise shape property absent for arbitrary
target solutions.

## CFM4 — Free-characteristic averaging proves the estimate

By CFM1.1 and CFM2.1, initially almost everywhere,

\[
 Tu+c_0R^{-\sigma}u\le g(t,x)
 \quad\hbox{for }|v|<\kappa R.                   \tag{CFM4.1}
\]

Here is the exceptional-set detail. For almost every (t,x), the
continuous function of v on the left of CFM4.1 is at most the same
number g(t,x) for almost every central v. It is therefore at most
that number for every central v. Thus only a single projected
time-position null set N remains exceptional. Choose a bounded
Borel representative of g equal to its original representative
almost everywhere.

Fix an arbitrary endpoint (t,x). The map

    (r,v) -> (t-r,x-rv)

has absolute Jacobian r^d for r>0. Consequently the preimage of N
has (d+1)-dimensional measure zero. For almost every central v,
CFM4.1 therefore holds for almost every backward time r along its
line. Follow that line until time zero or its first spatial exit.
The initial/inflow value is zero, so the ordinary integrating-factor
inequality gives, for almost every central v,

\[
 u(t,x,v)\le\int_0^t g(t-r,x-rv)\,dr,            \tag{CFM4.2}
\]

where g is extended by zero outside its original time-position domain.
One can first stop at the boundary; adding further nonnegative
integrand only increases the right side. Consequently no spatial
re-entry claim is required for a general Omega.

For any 0<delta<=t, averaging CFM4.2 over B_(kappa R), and using
CFM3.1, yields

\[
 \begin{aligned}
 \tfrac14u(t,x,v_0)
 &\le\delta G
  +\frac1{|B_{\kappa R}|}
       \int_\delta^t\int_{B_{\kappa R}}
              g(t-r,x-rv)\,dv\,dr\\
 &\le\delta G+|B_{\kappa R}|^{-1}\delta^{-d}m.
 \end{aligned}                                  \tag{CFM4.3}
\]

The second inequality is just y=x-rv, whose Jacobian is r^d. If
G,m>0, choose delta=(m/(|B_(kappa R)|G))^(1/(d+1)) when that number
is at most t. This gives CFM1.2. If that number exceeds t, use the
direct bound u<=4tG, which is smaller than the same right side up to
the displayed fixed constant. The cases G=0 or m=0 follow from the
same argument, taking delta down to zero where necessary.

## CFM5 — Exact relation to the unresolved contact route

This proof shows what a successful envelope construction would need:
a nonnegative velocity-concave comparison object with a projected
source and enough one-sided control of its transport derivative to
use CFM4.1. No general target solution has been replaced by such an
object here.

The velocity concave envelope does not inherit the necessary
transport inequality for free. On a scalar flat face its defect is

    -Gamma_xv sum_i theta_i(v_i-v)^2,

as proved in KABP4 of kinetic_abp_20261025.md. The collision gap at
the contacts alone cannot bound this defect pointwise: keep a fixed
velocity profile U with two exposed equal peaks, and prescribe at
one time-position fiber

    u_x=A v,     u_t=-A v^2+L_K U+g_0.

Then the equation Tu-L_Ku=g_0 holds at every velocity of that fiber,
while the envelope's mixed derivative is proportional to A. Its
velocity collision gaps depend only on the fixed U and stay bounded.
Choosing A with either sign makes the transport defect arbitrarily
large with either sign. These compatible local jets can be realized
by a smooth function on a sufficiently small neighborhood; this is
a pointwise algebra obstruction, not a bounded solution on the full
target cylinder and not a target counterexample.

Therefore a bridge from the original solution to CFM must use more
than instantaneous contact-gap control. Time-integrated information,
an additional spatial structure, or a different comparison object
would be necessary. This benchmark supplies neither that bridge nor
the unrestricted Holder estimate.
