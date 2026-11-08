# Instantaneous source and receiving work do not pay cross transport

Date: 2026-11-08. Author: `/root/reselection_trace`.

Claim status: **WRITTEN AUXILIARY CALIBRATION; audit requested.**
This refutes a specified instantaneous bound for the debit in
`reselection_two_envelope_cross_transport_trace.md`. It does not
construct a fixed-horizon native failure family and does not refute
the target Hölder estimate. The explicitly constructed future strip
shrinks to zero.

## 1. Statement of the calibration

Fix `d=1`, any `sigma in (0,2)`, `b>0`, and the single constant even row
`k=1`. Write `p=1+sigma` and

    rho_0((x,v),(y,w))=(|v-w|^8+|x-y|^(8/p))^(1/8).

There are bounded smooth fields `W_alpha` on positive strips
`[0,epsilon_alpha] x R^2`, with `epsilon_alpha -> 0`, such that

    (T+L)W_alpha=g_alpha,           ||g_alpha||_infinity<=alpha^2,
    dist(W_alpha,[0,1])<=2alpha,
    [W_alpha(t)]_(C^alpha(rho_0))<=1                     (IC1)

for all sufficiently small alpha and every time in the strip. Here
the collision operator retains all receiving velocities. With the
ordinary positive deficits

    h_0=W_alpha/alpha+KQ_alpha,
    h_1=(1-W_alpha)/alpha+KQ_alpha,

one fixed `K>=4` makes both fields positive. At `t=x=0` there is one
fixed center c for which both proximal envelope heights are uniformly
bounded. If their winning velocities are `v_0,v_1`, then

    v_0 -> 0,             v_1 -> L_0>0,

while for EVERY common physical flight velocity V,

    sum_i (V-v_i) partial_x h_i
                    =(v_1-v_0) alpha^(-2).             (IC2)

At this same fiber the original source is exactly zero, the normalized
receiving curvature and color-energy terms are `O(alpha^(-1))`, and
all instantaneous center-envelope geometry is independent of the
spatial frequency producing (IC2). The two separate center envelopes
can in addition have uniformly bounded pointwise center Hessians near
the stated center. Thus no pointwise bound by a fixed constant times
the SUM of the displayed receiving terms, source cap, and these
center-Hessian or fixed-scale Bregman quantities holds for this class.

The assumptions in (IC1) have a shrinking time domain. A uniform
positive native future strip, the exact sharp failure anchors, and
the whole native limiting construction are not claimed.

## 2. Initial field and the sharp same-time seminorm

Choose a fixed smooth nondecreasing step `F_*` with values in `[0,1]`,
equal to zero on `(-infinity,0]`, equal to one on `[1,infinity)`, and
strictly between zero and one in `(0,1)`, with positive second
derivative in `(0,1/2)` and negative second derivative in `(1/2,1)`.
For example normalize the integral of
`exp[-1/(z(1-z))] 1_{0<z<1}`. Put `C_F=||F_*'||_infinity`.
Choose a fixed long interval length `L_0` so that

    log(L_0/C_F)>5,

Increase `L_0` further, if needed, so the negative part of
`K partial_vv Q_0(0,0,v)` is at most `b/2` on a neighborhood of
`v=L_0`; this is possible since that derivative is `O(L_0^(-2))`.
Then set `F(v)=F_*(v/L_0)`. Choose a smooth cutoff `chi` between zero and
one, equal to one on `[-1,L_0+1]`, with compact support in a fixed
slightly larger interval. Its derivative bound is fixed before alpha.

Let `N_alpha=alpha^(-2)` and define

    W_alpha^0(x,v)=F(v)+alpha sin(N_alpha x) chi(v).      (IC3)

This field is bounded between `-alpha` and `1+alpha`. For the exact
gauge above, `rho_0>=|v-w|` and `rho_0>=|x-y|^(1/p)`. The elementary
interpolation inequality

    sup_{r>0} min(A,Br)/r^theta=A^(1-theta)B^theta

therefore gives

    [F]_(C^alpha(rho_0))<=(C_F/L_0)^alpha,

and, by splitting the product difference into its spatial and velocity
parts,

    [alpha sin(N_alpha x)chi(v)]_(C^alpha(rho_0))
      <=alpha[2^(1-alpha/p)N_alpha^(alpha/p)
                                      +||chi'||_infinity^alpha]. (IC4)

The bracket in (IC4) tends to 3 because
`alpha log N_alpha=2alpha log(1/alpha)->0`. Consequently

    [W_alpha^0]_(C^alpha(rho_0))
       <=1+[3-log(L_0/C_F)]alpha+o(alpha)
       <=1-alpha                                             (IC5)

for all sufficiently small alpha. This is a genuine sharp-coefficient
bound, not a fixed Hölder constant greater than one.

## 3. A bounded classical realization with a small source

Let `L` be the literal full stable operator in velocity and set

    J_alpha(x,v)=-v partial_x W_alpha^0(x,v)-L W_alpha^0(x,v),
    W_alpha(t,x,v)=W_alpha^0(x,v)+t J_alpha(x,v).          (IC6)

For each fixed alpha the functions `J_alpha` and

    R_alpha=v partial_x J_alpha+L J_alpha

are smooth and bounded. Here is the only tail point requiring care.
The factor `v chi(v)` is compactly supported. Outside that support,
`L chi(v)=O(|v|^(-1-sigma))`, so `v L chi(v)` is bounded. The remaining
step contribution `LF` is smooth and bounded and is independent of x.
Bounded velocity derivatives and the standard direct split at
`|q|=1` show that `LJ_alpha` is bounded as well. No compact truncation
of the collision operator has been made.

The same-time `C^alpha(rho_0)` seminorm of `J_alpha` is finite for each
alpha: combine its bounded supremum, spatial Lipschitz norm and
velocity Lipschitz norm using the same elementary interpolation as
in (IC4). No uniform bound for this seminorm is asserted.

Choose the positive number

    epsilon_alpha=min{
       alpha,
       alpha^2/(1+||J_alpha||_infinity),
       alpha^2/(1+||R_alpha||_infinity),
       alpha^2/(1+[J_alpha]_(C^alpha(rho_0))) }.
                                                               (IC7)

The exact equation for (IC6) is

    (T+L)W_alpha=t R_alpha.                              (IC8)

Thus its source is bounded by `alpha^2` on the whole positive strip,
and is exactly zero at `t=0`. The total change from (IC3) is at most
`alpha^2`, both in supremum norm and same-time seminorm. Equations
(IC5)--(IC8) prove every assertion in (IC1). In particular this is an
actual bounded classical solution with a specified bounded source on
its stated shrinking domain, rather than a formal source jet only.

## 4. Positive deficits and bounded simultaneous envelopes

Use the explicit MTP/NUP log-power barrier

    r_t=(2+t)^(1/sigma),       y=(x-tv)/(1+t),
    R_t=(r_t^2+y^2+v^2)^(1/2),
    Q_alpha=1+(R_t^(4alpha)-1)/(4alpha),

with `0<alpha<min(1/4,sigma/16)`. It satisfies `Q_alpha>=1` and the
uniform absolute collision and upper transport estimates recorded in
NUP5, source blob `41c531a50b51b66026e944c381dbc97957c41284` at
`../../2026-11-05-native-overlap/notes/native_overlap_union_profile_energy_ledger.md`.
Since (IC1) gives a normalized overshoot of at most 2, one fixed
`K>=4` makes `h_0,h_1>=1` globally on the strip. Their literal source
inequalities have the same uniformly bounded barrier source, plus
`|g_alpha|/alpha<=alpha`.

Fix `c=L_0/2` and define

    D_i(0,0,c)=inf_v [h_i(0,0,v)+b|v-c|^2].              (IC9)

At this fiber `sin(N_alpha x)=0`, so the full profiles, their
minimizers, and their center envelopes are independent of N for each
fixed alpha. The competitors `v=0` for color zero and `v=L_0` for color
one give a common finite bound `D_i<=H`, independent of small alpha.
All minimizers stay in a fixed compact by positivity and the quadratic
penalty.

For a color-zero minimizer, `F(v_0)<=alpha H`, so any limiting winner
lies in `(-infinity,0]`. On that half-line the limiting objective is

    K Q_0(0,0,v)+b|v-c|^2,

which has its unique minimum at zero: both terms strictly decrease as
v increases towards zero. Comparison with the competitor zero proves
`v_0->0`. The identical argument for color one gives `v_1->L_0`, since
its limiting winners lie in `[L_0,infinity)` and both terms increase
there. This argument covers all choices of a nonunique prelimit
minimizer.

For small alpha both winning velocities belong to the region where
`chi=1`. Moreover `partial_x Q_alpha(0,0,v)=0`. Hence exactly

    partial_x h_0(0,0,v_0)=N_alpha,
    partial_x h_1(0,0,v_1)=-N_alpha.                    (IC10)

Summing the two mismatch terms cancels V and proves (IC2). Changing
the common physical velocity cannot reduce this instantaneous sum.

## 5. Comparison with the available instantaneous work

At `t=x=0`, all velocity receiving values of W are exactly F. Therefore

    int |delta_q^2 h_i| nu(dq)<=C/alpha+C,
    Gamma W<=C,              Gamma W/alpha<=C/alpha,   (IC11)

uniformly for the bounded winning velocities. The first estimate
uses the smooth bounded step, the direct small/large mark split, and
the full absolute log-power barrier estimate. The second uses
`|F(v+q)-F(v)|^2<=C min(|q|^2,1)`. Both are full receiving estimates.

For every fixed alpha the center convex potentials and their Bregman
increments at this fiber are exactly independent of N. On any fixed
center ball their winning velocities remain uniformly bounded, so
the total positive center-Hessian mass has the usual uniform bound
from the bounded convex gradient. No N-dependent center geometry is
being hidden.

There is also a pointwise version on a small fixed center interval
around `c=L_0/2`. The preceding convergence of winners to 0 and `L_0`
is uniform on this interval. The chosen step has `F''>=0` near the
left winners and `F''<=0` near the right winners. Near zero the
barrier is convex; near `L_0` its possible negative curvature is at
most b for sufficiently small alpha, by the choice of `L_0` and
smooth convergence of `Q_alpha` on fixed compacts. Each relevant
proximal objective therefore has second derivative at least b.
It has a unique smooth winner there, and

    partial_c v_i=2b/(partial_vv h_i+2b)<=2.

For the individual convex center potentials
`phi_i=(b c^2-D_i)/(2b)`, this says `0<=phi_i''<=2` near the stated
center. Thus an unbounded pointwise center Hessian is not responsible
for the example.

On the other hand, (IC2) gives

    B_alpha=(L_0+o(1))alpha^(-2),

which dominates every constant multiple of the right sides of (IC11).
The full original source is zero at the displayed instant, and the
own-characteristic derivatives satisfy `T W_alpha=-LF` there; they
also do not contain the N-sized spatial mismatch.

Thus a proof of the common-law estimate in the companion note cannot
replace the cross-transport debit by an instantaneous absolute
receiving/Bregman/source estimate. The fixed future horizon, signed
cancellations, or an additional genuinely spatial argument must enter.

## 6. Scope and next executable question

This construction leaves the permitted constant tuple fixed and uses
an actual full-tail classical equation, but its admissible future
time shrinks with alpha and it is not the exact normalized native
failure sequence. It therefore invalidates only the pointwise method
bound stated above. It is not a counterexample to uniform interior
Hölder regularity on the original fixed cylinder.

The next useful test is a time-integrated bound for the SIGNED
cross-transport sum over a fixed native future block, keeping the
true common-state law. The shrinking-strip calculation explains why
the fixed-block premise cannot be replaced by a pointwise source
calculation at a tie.
