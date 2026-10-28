# Critical graph exclusion transverse to an affine spacetime clock

Date: 2026-10-28. Multidimensional inverse-clock extension proposed by `/root`;
local projective formulation and proof written by `/root/label_rigidity`.
Status: complete auxiliary candidate, awaiting independent audit.
The additional transverse regularity below is not asserted for arbitrary
Borel conditional hyperplanes.

## ACT1. Coordinate-free proper-class statement

Let the actual kinetic law in dimension d have the original predictable,
increment-even, stable-comparable jump characteristics, with sigma in (0,2).
Fix an invertible real (d+1)-by-(d+1) matrix

    L = [[a,b^T],[C,D]],
    (r,y)=L(t,x),
    q(v)=a+b.v,
    F(v)=(C+Dv)/q(v).                                        (ACT1.1)

Work locally in a compact velocity patch on which q has one sign and is
bounded away from zero. Reverse the clock sign if necessary so q>0 there.

Let n(t,x) be a Borel unit vector field and c(t,x) a finite Borel field, and
put the spacetime covector ell=(-c,n). Define the transformed covector by

    ell'(r,y)=L^(-T) ell(L^(-1)(r,y)) =(-c'(r,y),n'(r,y)).      (ACT1.2)

Assume ell' has a locally uniform critical spatial modulus in y,

    |ell'(r,y)-ell'(r,y')|<=H |y-y'|^(1/(1+sigma)),            (ACT1.3)

on the transformed compact base patches under study. There is no regularity
assumption in the new clock r. Then the original occupation of

    n(t,X_t).V_t=c(t,X_t)

vanishes on these patches and velocity regions. Countable localization is
allowed. This includes CHX when L is the identity, and ICG in dimension one
when the physical spatial coordinate is used as clock.

For example, taking r=x_i and y=(t,x_perp) requires critical regularity only
in (physical time, the other spatial coordinates), with arbitrary Borel
dependence on x_i. This criterion is not an assertion that every measurable
field admits such an affine clock.

## ACT2. Local projective velocity coordinates have global usable extensions

The projective map F is a smooth local diffeomorphism wherever q!=0. Its
local inverse is obtained by applying L^(-1) to (1,u) and dividing by the
first component. Fix v_0 in the velocity patch and write, near it,

    F(v_0+h)=F(v_0)+A h+R(h),
    A=DF(v_0) invertible,  R(h)=O(|h|^2), DR(h)=O(|h|).

Choose a smooth cutoff chi equal to one on the unit ball and zero outside
the ball of radius two. For sufficiently small rho>0 the map

    F_ext(v_0+h)=F(v_0)+A h+chi(h/rho) R(h)                    (ACT2.1)

is a global C^2 bi-Lipschitz diffeomorphism, agrees with F on |h|<rho, and
is affine outside |h|<2rho. To check the global assertion, choose rho so that

    ||A^(-1) D[chi(h/rho)R(h)]||<=1/2.

Its perturbation of the affine map has global Lipschitz norm at most one
half after applying A^(-1), so injectivity and lower/upper distance bounds
follow directly. For each target point, solving for h is a contraction on
R^d, giving surjectivity. The extension has bounded first and second
derivatives and a bounded inverse derivative. No global projective map
across q=0 is used.

Stop the original law on leaving |V-v_0|<rho and the chosen compact base
patch. Before that stop, the elapsed new clock is r-r_start, its inverse
has dt/dr=1/q(V), and the new position has derivative

    dY/dr=(C+DV)/q(V)=F(V)=U.                                 (ACT2.2)

Set U=F_ext(V), keeping the actual transformed jump at the stopping endpoint.
Afterward one may attach an independent symmetric stable kinetic process
without inserting an additional jump. The initial offset r_start is known
at the initial time of this localized law.

For complete localization, start at a deterministic physical time on an
event known in its initial filtration, and choose a product box I x B in
transformed coordinates with a slightly larger spatial ball still inside
the regularity patch. Stop before leaving that box. Extend the clock-variable
argument of ell' outside I by clamping it to I; no continuity in that argument
is needed. The field used at elapsed clock u is ell'(r_start+u,y), with this
clamping. Its initial random shift is measurable at new-clock time zero and
does not alter its uniform Hölder modulus in y.
Outside the larger spatial ball define the covector arbitrarily, for example
as zero. The target and retained ballistic centers lie strictly inside that
ball; CHX uses only its local modulus there.

## ACT3. Stable comparison and the transformed cutoff drift

At a live pre-jump velocity v, the new jump density is

    J_r(z)=q(v)^(-1)
      K_(T_r)(F_ext^(-1)(F_ext(v)+z)-v)
      |det D F_ext^(-1)(F_ext(v)+z)|.                          (ACT3.1)

Bi-Lipschitzness, determinant bounds, and the positive bounded clock factor
give stable lower and upper bounds in z, uniformly on the localized law.
Evenness is generally lost, but the compensated small-cutoff drift is

    B^h_r=q(v)^(-1) PV integral_{|F_ext(v+w)-F_ext(v)|<=h}
                           [F_ext(v+w)-F_ext(v)] K_(T_r)(w)dw.

It obeys

    |B^h_r|<=C h^(2-sigma).                                  (ACT3.2)

Here is the multidimensional cancellation check. Replace the cutoff domain
by the centered ellipsoid {|DF_ext(v)w|<=h}. The linear Taylor term has
zero integral on that ellipsoid because the original K is even. The
quadratic remainder integrates to O(h^(2-sigma)). The symmetric difference
between the actual domain and this ellipsoid lies in an ellipsoidal annulus
of thickness O(h^2), radius comparable to h, and volume O(h^(d+1)). Its
linear contribution is bounded by

    C h * h^(-d-sigma) * h^(d+1)=C h^(2-sigma).

All constants are uniform on the chosen velocity patch. This is the same
change-of-truncation identity as ICG3, with a symmetric ellipsoid replacing
the symmetric interval. Large jumps remain actual finite sums; no absolute
first velocity moment is imposed.

Consequently the extended new-clock law satisfies the modified CHX escape
lemma from ICG2. The error accumulated from (ACT3.2) on an interval delta,
at cutoff h=epsilon M delta^(1/sigma), is o(M delta^(1/sigma)).

## ACT4. Hyperplanes transform without losing a nonzero normal on the graph

For a live velocity, the homogeneous vectors satisfy

    (1,F(v))=L(1,v)/q(v).

Thus the original graph identity is exactly

    n'(r,Y).U=c'(r,Y).                                      (ACT4.1)

The new normal need not be nonzero at every base point. It is, however,
uniformly bounded away from zero on the constrained compact phase region.
Indeed the original unit normal gives |ell|>=1, so |ell'|>=s_L>0, where
s_L is the smallest singular value of L^(-T). On (ACT4.1) with |U|<=B_U,

    |c'|<=B_U |n'|,
    |n'|>=s_L/(1+B_U^2)^(1/2)=kappa>0.                       (ACT4.2)

CHX also applies to raw Hölder normal/center fields on the event |n'|>=kappa,
without assuming they are unit fields everywhere. In its last-interval proof,
freeze the raw normal at the ballistic center, and normalize it there whenever
its norm is at least kappa/2. On the target event and the retained small-position
excursion, its norm must satisfy that lower bound once delta is sufficiently
small, by the modulus (ACT1.3). The normalized endpoint graph error is bounded
by

    (2/kappa)(B_U+1)H |Y_endpoint-Y_center|^(1/(1+sigma)).

Choose the rare-jump amplitude M using this constant. The conditional escape
gap and upward martingale convergence exclude (ACT4.1) on |U|<=B_U and
|n'|>=kappa. This argument avoids an unproved global unit-normal extension
through zeros of n'.

Finally convert new-clock occupation back to physical occupation using
dr=q(V)dt and the fixed positive lower clock bound. A countable family of
small velocity and base patches covers the stated region. As in ICG, all
initial clock offsets are known initial random parameters of the field,
which the CHX proof permits.

## ACT5. Scope

The theorem adds an affine-clock invariance principle to critical graph
exclusion. It neither makes an arbitrary Borel hyperplane regular nor
provides a general absolute-continuity estimate. Its use for PSH requires
the stated transverse regularity of the ACTUAL conditional hyperplane fields.

The conclusion is zero PHYSICAL-TIME OCCUPATION after converting clocks.
The path-dependent new clock does not, by itself, imply graph avoidance at
every fixed original physical terminal time. CHX's fixed-terminal conclusion
is used only at deterministic times of the extended new-clock process and
is then integrated before returning to physical time.

The modified jump characteristics, time change, actual exit overshoot,
normal lower bound, and normalization at the ballistic center have all been
written explicitly because treating the transformed operator as even would
be incorrect. An independent audit of these new interfaces remains required.
