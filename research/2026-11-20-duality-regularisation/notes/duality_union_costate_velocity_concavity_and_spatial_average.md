# Pointwise velocity concavity and a kinetic spatial average for the union costate

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **UVC34**.
Status: exact dynamic costate consequences at a fixed classical
stage, followed by a quantitative large-box estimate under the
stated uniform sublinear bounds. No native communication or
pointwise upper trace theorem is asserted.

Complete inputs: UCO34
**c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**, independently
audited at **67861dbc2ab043243cf3670ebed2a846a44b3d55**;
GOC34 **e31942b2b0dc01ff1dc2ca2e84f7cd4bf1d92f97**;
DMC34 **cfc4389ba53194cf308f75f9b524cd23f92099f4**;
FPO34 **2c3836d0ad624be0b9ef620e2a00d2d6e000b9a0** and audit
**522cdea8c23422f3c3f1c6f45b1a37c2a0f9daf5**; CHR34
**4adc29c90fbab037f825ed741000e789417ba582**. The single
fast-split concavity observation was independently supplied by
`/root/kinetic_mollification` during the UCO audit.

## 1. Fix one reward and use genuine union values

Fix UCO's actual first variation f_i, its multiplier tau, its
classical full field F_i, and its true source box. Suppress i.
Let v^infinity be the supremum over all finite-upper, finite-mark
control values for THESE fixed data, and put

    psi=v^infinity-tau chi F,      chi=T_*-t.

Its exact running gauge is

    g=f+tau chi A_F-tau F,
    A_F=(partial_t+v.grad_x+L_k)F.                 (V1)

The true killed exterior value is -tau chi F. The same reward
and same source field are used in every comparison. A control
may retain a private finite-stage history and then be Markovized
within its cohort, as in DCC.

The finite-continuation values used below have their ordinary
interior continuity. At a fixed smooth source box this follows
from the killed constant-baseline mild construction: discard an
initial time interval of length eta at a bounded-reward cost,
use the positive-age additive stable kernel on an interior compact,
and pay its probability of leaving the compact before eta.
The finite annular Hamiltonian is bounded and Lipschitz on bounded
values, so the same argument applies along its mild iteration.
This continuity is a finite-experiment property; no uniform
modulus in the finite upper row is required below.

## 2. One fast symmetric split gives pointwise midpoint concavity

Fix (t,x,v) and w such that both (x,v+w) and (x,v-w) lie in
the interior of the same source box. Start a symmetric pair of
small bump channels around +/-w and make its finite rate large.
Stop that operation at its first accepted bump or a deterministic
timeout. The constant baseline, time and position changes vanish
in the DMC order. Genuine exceptional exits retain their true
values and vanish by the local stable subcritical tail estimate.

After the plus and minus outcomes use two FIXED finite-control
continuations, chosen independently for their two starting
receivers. Their maximum upper rate and finite annulus, together
with the split, still define one admissible finite experiment.
Interior continuity of those fixed continuations permits the
bump and time limits. The literal source cost tends to
tau chi times the mean receiving F minus its starting value;
it cancels exactly after gauging. Therefore

    psi(t,x,v)>=
        [psi_Nplus(t,x,v+w)+psi_Nminus(t,x,v-w)]/2.

Increase the two finite continuations only AFTER this comparison.
It follows that

    psi(t,x,v)>=
                  [psi(t,x,v+w)+psi(t,x,v-w)]/2.    (V2)

This is pointwise, not an almost-everywhere Lebesgue limit.
Local boundedness of the value turns midpoint concavity into
ordinary continuity and concavity on each convex velocity fibre.
Only interior receivers were used; no boundary value was dropped.

## 3. A quantitative velocity modulus on large boxes

Assume the source boxes contain B_R^x times B_R^v throughout
the time interval under consideration, and that the actual gauge
and full receiving data have the bounds

    |psi(t,x,v)|+|g(t,x,v)|<=C(1+|x|^beta+|v|^beta),
    tau F(t,x,v)<=C(1+|x|^beta+|v|^beta),
    0<beta<min(1,sigma).                            (V3)

The first bound on psi is understood with its prescribed exterior
extension. CHR supplies this type of bound from the fine objective
and tau=O(alpha); here V3 is retained as the exact premise.

A concave function on B_R with magnitude at most C(1+R^beta)
has all interior directional slopes bounded by its two endpoint
secants. Consequently, for |x|<=R/2 and |v|,|v'|<=R/2,

    |psi(t,x,v)-psi(t,x,v')|
                           <=C R^(beta-1)|v-v'|.    (V4)

The same statement on a fixed compact has a constant independent
of R. This gives a strong pointwise velocity modulus, rather
than only CHR's weak velocity-independence conclusion. No
spatial derivative of the native height is used.

## 4. Keep the actual kinetic flight and its source price

Starting from (t,x,v), use the constant ell baseline for physical
duration h, stopping at its true box exit, then use finite
approximations to the same union value. Its velocity noise is
an additive symmetric sigma-stable process L_s, and

    V_h=v+L_h,
    X_h=x+h v+I_h,       I_h=int_0^h L_s ds.

The dynamic inequality with V1 is exact. Using V3 and the
stable beta moment bounds gives the lower running-price estimate

    E int_0^h g(t+s,Z_s)ds
                 >=-C h(1+|x|^beta+|v|^beta),       (V5)

for 0<h<=h_0, with h_0 fixed. True early exits and a free baseline
endpoint can be compared at cost C_h R^(beta-sigma), when the
starting phase is in a fixed compact and R is sufficiently large.
Indeed stable maximal tails give

    E sup_(s<=h)(1+|Z_s|^beta) 1_(exit before h)
                                      <=C_h R^(beta-sigma).

The same estimate pays the genuine unbounded receiving exterior
value. Thus the comparison never replaces killing by a free
flight without a price.

At the endpoint use V4 to replace the velocity by a fixed v_0,
on the event that the phase remains in B_(R/2). The complement
has the same subcritical stable tail price. The remaining error
is bounded by

    C R^(beta-1)[|v-v_0|+E(|L_h| wedge R)]
                                     +C_h R^(beta-sigma). (V6)

For sigma>1 the truncated moment is O(h^(1/sigma)); for sigma=1
it is O(h[1+log(R/h)]); for sigma<1 it is
O(h^(1/sigma)+h R^(1-sigma)). Hence V6 tends to zero for every
fixed h and bounded v,v_0, precisely because beta<min(1,sigma).
The start velocity can also be replaced by v_0 using V4.

## 5. A one-sided spatial regularization estimate

Let p_h^x be the density of I_h. It is a symmetric sigma-stable
density at spatial scale h^(1+1/sigma): its exponent is the
velocity exponent multiplied by h^(sigma+1)/(sigma+1).
Combine V4--6 and set v=(x'-x)/h. For each fixed h>0 and fixed
x,x',v_0, as the source box radius grows,

    psi(t,x,v_0)
      >=int p_h^x(y-x') psi(t+h,y,v_0)dy
        -C[h(1+|x|^beta)+|x'-x|^beta h^(1-beta)]
        -epsilon_R(h,x,x',v_0),                    (V7)

where epsilon_R tends to zero as R tends to infinity. The
dependence on h is explicit in the preceding tail and truncated
moment bounds; R is sent to infinity at fixed h, not conversely.

One may average V7 over h in [delta,2delta], choosing the cruise
velocity (x'-x)/h separately in each allowed finite comparison.
This gives an actual space-time average with a positive baseline
kernel and a deterministic source cost O(delta^(1-beta)) on
fixed source/target compacts. It is a legitimate route from
weak space-time costate convergence to a LOWER value bound.

V7 does not give a pointwise upper trace at an anchor, nor does
it identify a changing actual cohort measure with the additive
baseline law. It acts on the global dual value, where the
reference comparison is authorized by dynamic optimality.
The original source and true exit prices remain visible in V5--7.

## 6. Scope of the improvement

The fixed-data union program removes the U-changing-test problem.
Its one-split comparison gives actual velocity concavity, and
the genuine kinetic flight gives V7 with the sublinear cost
h^(1-beta). These are source-preserving costate regularization
statements, not a claim that convexifying F preserves its PDE.

The quantitative native anchor/communication step is still open.
In particular the inequalities do not show tau/alpha tends to
zero, reverse the one-sided value bound, or eliminate a remaining
height-price parallel mode. All comparisons remain on the same
fixed reward and its complete full-height source.
