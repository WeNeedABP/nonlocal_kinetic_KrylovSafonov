# All-dimensional flatness rigidity with an explicit logarithmic derivative loss

Date: 2026-10-26. Author: `/root/flatness_all_dimensions`.
Status: written auxiliary proof, author checked; separate review requested.
This is not the unrestricted target estimate. It extends the scalar flatness
argument in a quantified, weaker form and records why a tempting loss-free
doubling argument does not yet work.

Write sigma=2s in (0,2). Work in the same local C1(t,x)/C2(v) classical
domain with compact-continuous derivatives, bounded measurable exterior
values, and essential norms used in `compactness_rigidity_20261025.md`.
No coefficient regularity or pair symmetry is added. Constants below depend
only on d,sigma,Lambda and the displayed fixed interior geometry.

## ADF1. Exact statement

Let M=||f||_(L-infinity(D)), H=||h||_(L-infinity(Q)), and N=M+H.
Assume, in addition to the target hypotheses, that

    osc_(v in B_(3/4)) f(t,x,v) <= epsilon

for every (t,x) in (1/4,1) times B_(3/4). We may replace epsilon by
min(epsilon,2M), so suppose 0<epsilon<=2M. Put g(t,x)=f(t,x,0).
For a fixed b in (1/2,1), define the finite, nonstructural quantity

    D_b = 1 + sup {|D_x g(t,x)| : 1/4<=t<=b, |x|<=5/8}.

Then, for t,t' in (1/2,b], x,x' in B_(1/2), and v,v' in B_(3/4),
with r=|t-t'|+|x-x'|,

    |f(t,x,v)-f(t',x',v')|
      <= C epsilon + C N r
         + C epsilon log(1 + D_b r/epsilon).                 (ADF1.1)

At r=0 the logarithmic and linear terms vanish. The remaining C epsilon
allows the specified velocity-fiber oscillation.

Consequently, for a sequence with bounded N_n, epsilon_n->0, and

    epsilon_n log(2+D_(n,b)) -> 0                             (ADF1.2)

on each compact time interval b<1, the sequence is asymptotically
equicontinuous in the interior and every locally uniform subsequential
limit is velocity independent and locally Lipschitz in (t,x). Existence
of such subsequences follows from the estimate and boundedness. Condition
ADF1.2 is an extra hypothesis; the target does not supply it.

When epsilon=0, the same conclusion without the logarithmic term follows
directly: the local velocity second differences vanish, the tail operator
is bounded by CM, and evaluating transport at v=0 and v=+/-a e bounds
both g_t and each directional derivative of g by C N.

## ADF2. Essential-norm and velocity-contact interface

The essential-norm reduction in CR2 is dimension independent. For
|v|<=5/8 and a fixed small m>0, define

    P_m^+ f = (Lambda/2) int_(|z|<m) (delta_z^2 f)_+
                                     |z|^(-d-sigma) dz,
    P_m^- f = (Lambda/2) int_(|z|<m) (delta_z^2 f)_-
                                     |z|^(-d-sigma) dz.

These are continuous on comparison compacts, by compact-continuous
velocity Hessians and sigma<2. The equation and the essential exterior
bound give almost everywhere

    -P_m^- f-H-CM <= T f <= P_m^+ f+H+CM.

All remaining expressions are continuous, so these inequalities hold at
every comparison base. In particular, at a velocity maximum of
f(t,x,v)-kappa|v-c|^2 whose fixed m-neighborhood is admitted, the
positive second difference is at most 2 kappa |z|^2. Thus

    T f(t,x,v) <= H+C(M+kappa).

At a velocity minimum of f+kappa|v-c|^2 the reverse lower bound holds.
All constants in this step are structural. The far velocity values are
never differentiated and no representative of h is evaluated at contact.

## ADF3. Exact angular term and the missing loss-free absorption

Fix a=1/2, r_v=1/8, kappa=epsilon/r_v^2=64 epsilon.
For distinct x,y put rho=|x-y| and e=(x-y)/rho, and define

    P(x,y,v,w)=kappa (|v-a e|^2+|w+a e|^2).

At a maximum in v,w of f(t,x,v)-f(t,y,w)-P, comparison with v=a e
and w=-a e gives

    |v-a e|<=r_v,       |w+a e|<=r_v.                       (ADF3.1)

Therefore, for W=v-w,

    W dot e >= 2a-2r_v =: b0 = 3/4,
    kappa |W-(W dot e)e|^2 <= 4 epsilon.                    (ADF3.2)

Direct differentiation, with v,w held fixed, gives the exact identity

    (v dot D_x+w dot D_y)P
      = - (2 kappa a/rho) |W-(W dot e)e|^2
      >= -8a epsilon/rho.                                (ADF3.3)

For a linear spatial penalty L rho this negative term is not controlled
solely by a value gap greater than C epsilon. Such a gap need not imply
L rho>=c epsilon: a narrow steep transition has a large value gap with
arbitrarily small L rho. Thus simply discarding or asserting absorption
of ADF3.3 would leave a gap in a purported loss-free all-dimensional
extension of CR1.

The logarithmic penalty in the next section absorbs this term exactly.
It is not claimed to be necessary for the actual PDE estimate.

## ADF4. Spatial estimate by a logarithmic doubling penalty

Fix b<1 and write D=D_b and delta=epsilon/D. Set R=5/8 and

    q(t)=1/(t-1/4),        w_R(x)=1/(R^2-|x|^2),
    A0(t,x,y)=1+q(t)+w_R(x)+w_R(y),
    L(t,x,y)=K N A0(t,x,y),

where K is a sufficiently large structural constant to be fixed below.
For A=16 define

    Phi = rho L(t,x,y)
          + A epsilon log(1+rho/delta) + P(x,y,v,w).        (ADF4.1)

We claim

    f(t,x,v)-f(t,y,w)-Phi <= 4 epsilon                      (ADF4.2)

for 1/4<t<=b, x,y in B_R, x!=y, and v,w in the closed ball B_(3/4).
All velocity-fiber flatness assertions extend to this closed ball by
continuity.

Suppose the supremum in ADF4.2 exceeds 4 epsilon. It is attained away
from the spatial boundary, the bottom time, and the diagonal. Indeed,
positivity implies rho L<=2M. If a boundary is approached, L diverges,
so rho->0. But flatness and the definition of D give

    f(t,x,v)-f(t,y,w) <= D rho+2 epsilon.                   (ADF4.3)

Hence the limiting excess is at most 2 epsilon. The same estimate
excludes the diagonal. Compactness then gives a maximizing tuple. The
velocity maximizers are interior by ADF3.1: their norms are at most
a+r_v=5/8<3/4. The small fixed velocity neighborhoods required in ADF2
are therefore available.

At this tuple the spatial derivatives agree with those of Phi, and the
time derivative of f(t,x,v)-f(t,y,w) is at least Phi_t. At an interior
time there is equality; at the terminal time b the one-sided maximum
gives the stated inequality. ADF2 yields

    Phi_t+v dot D_x Phi+w dot D_y Phi <= C N,               (ADF4.4)

where epsilon<=2M absorbs kappa into the structural right side.

On the other hand the left side is exactly

    (W dot e)[L+A epsilon/(rho+delta)]
    + rho[L_t+v dot D_x L+w dot D_y L]
    - (2 kappa a/rho)|W-(W dot e)e|^2.                     (ADF4.5)

Since the excess exceeds 4 epsilon, ADF4.3 implies rho>2epsilon/D=2delta.
Using ADF3.2-3 and A=16, the logarithmic part of ADF4.5 is at least

    b0 A epsilon/(rho+delta)-8a epsilon/rho
      >= ((2/3)b0 A-8a)epsilon/rho >=0.                    (ADF4.6)

The boundary weight has

    |L_t|+|D_xL|+|D_yL| <= C K N A0^2.

Since |v|,|w|<=3/4 and rho L<=2M,

    rho |L_t+v dot D_xL+w dot D_yL|
      <= C rho A0 L <= (C M/(K N))L.                      (ADF4.7)

Choose K first so large that this is at most (b0/2)L. Then ADF4.5
is at least (b0/2)L> C N after increasing K once more. This contradicts
ADF4.4 and proves ADF4.2. There is no coefficient differentiation.

For t in (1/2,b] and x,y in B_(9/16), A0 is bounded by a fixed constant.
In ADF4.2 choose v=a e and w=-a e, so P=0, and use flatness to replace
these two velocities by zero. Reverse x,y for the other sign. We obtain

    |g(t,x)-g(t,y)|
      <=6 epsilon+C N |x-y|
          +16 epsilon log(1+D|x-y|/epsilon).               (ADF4.8)

## ADF5. Time increments

Use the fixed c=0 upper and lower velocity envelopes of CR3, now with
balls in R^d:

    G(t,x)=max_(|v|<=r_v) [f(t,x,v)-4epsilon|v|^2/r_v^2],
    F(t,x)=min_(|v|<=r_v) [f(t,x,v)+4epsilon|v|^2/r_v^2].

They satisfy |G-g|,|F-g|<=epsilon and, in viscosity sense,

    G_t-r_v|D_xG|<=B,       F_t+r_v|D_xF|>=-B,
    B<=C N.                                                (ADF5.1)

The proof is precisely the velocity-contact argument ADF2; it does not
use an ordering of points in physical space. The radial cone comparison
for ADF5.1 gives

    G(t+h,x)<=max_(|y-x|<=r_v h)G(t,y)+Bh,
    F(t+h,x)>=min_(|y-x|<=r_v h)F(t,y)-Bh.                  (ADF5.2)

One may prove this with a smooth nondecreasing barrier
psi(|y-x|-r_v(t+h-tau)) on a slightly enlarged backward cone, exactly as
in CR4. The varying part has time derivative minus r_v times its spatial
gradient norm equal to zero; adding a positive small time slope makes
the comparison strict. This radial calculation holds in every d.

For x in B_(1/2), t,t+h in (1/2,b], and 0<h<=1/8, the cone fits the
comparison region and its bottom lies in B_(9/16). Apply ADF4.8 at the
bottom points in ADF5.2 to get

    |g(t+h,x)-g(t,x)|
      <=C epsilon+C N h+C epsilon log(1+D h/epsilon).      (ADF5.3)

For h>1/8 the bound 2M<=16N h suffices. A spatial/time triangle
inequality, monotonicity of the logarithm, and two velocity-flatness
errors give ADF1.1.

## ADF6. Compactness consequence and precise limitations

For r<=2,

    epsilon log(1+D r/epsilon)
      <=epsilon log(1+2D/epsilon).

Under ADF1.2 this tends to zero, since epsilon log(1/epsilon)->0.
Consequently ADF1.1 gives a common limiting Lipschitz modulus in t,x
plus an error tending to zero. The usual finite-net/diagonal argument
gives locally uniformly convergent subsequences; the limit is independent
of v and has the asserted structural local Lipschitz bound.

The scalar theorem CR1 has no D_b loss and is stronger when d=1. This
note does not replace it. For d>=2, removal of the derivative dependence
remains open. ADF3 only refutes one unproved absorption step, not the
loss-free statement itself. The extra logarithmic-growth premise is
not supplied by boundedness, classical regularity, or the target kernel
hypotheses. No target Holder theorem follows from this auxiliary result.

## ADF7. Two exact cases in which the logarithmic loss vanishes

In d=1, the tangential component in ADF3.3 is identically zero. The
whole proof ADF4 then works with A=0, without delta or D in its constants.
Individual classical continuity is enough to exclude the diagonal and
boundary when the excess exceeds 4epsilon. Thus the doubling argument
also recovers the loss-free scalar estimate CR1 by a different proof.

In any d, the same loss-free conclusion holds under the additional
solution hypothesis

    f(t,x,v)=F(t,x,|v|) for v in B_(3/4).                  (ADF7.1)

Indeed, for a fixed radius |v|, maximizing
f(t,x,v)-kappa|v-ae|^2 selects v parallel to +e; for a fixed radius |w|,
minimizing f(t,y,w)+kappa|w+ae|^2 selects w parallel to -e. At a positive
maximum of the doubled expression one may therefore choose such aligned
velocity optimizers. The quadratic contacts still occur in the interior
by ADF3.1, and the angular term is exactly zero. ADF4-5 with A=0 yield

    |f(t,x,v)-f(t',x',v')| <= Cepsilon+CNr.                (ADF7.2)

No radial assumption on the kernel is used in this corollary; the added
hypothesis is radiality of the solution in the displayed velocity ball.
It is not automatic under the target assumptions. ADF7 identifies the
precise tangential contact mismatch responsible for the logarithmic loss
in this proof, without claiming that the loss is intrinsic to the PDE.

Dependencies inspected: complete `compactness_rigidity_20261025.md`
(Git blob 628bba883f666f40e5646874a589cdd99139be3c), especially CR2-4.
The new spatial proof ADF3-4 is self-contained apart from the elementary
classical-contact and essential-norm interface reconstructed above.
