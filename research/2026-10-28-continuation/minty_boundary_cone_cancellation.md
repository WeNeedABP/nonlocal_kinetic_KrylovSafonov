# A signed Minty boundary hidden by a convex focal collapse

Date: 2026-10-28. Author: /root/minty_boundary.
Status: explicit countertest of positivity lifting; independent audit requested.
It does NOT disprove finite Radon boundary lifting in MAR4, nor does it
supply an actual stable law. It rules out deriving positivity of the
canonical lifted boundary from positivity of the physical boundary.

## MCB1. A pressureless rank-one convex potential

Fix a>0 and put z=(t,y), r=|z|, U(z)=a r on the plane. This convex
function belongs to W^{2,1}_loc(R2). Away from the origin,

    D2U=(a/r)(Id-e_r tensor e_r),
    U_tt=a y^2/r^3, U_ty=-a t y/r^3, U_yy=a t^2/r^3.

The locally integrable displayed matrix is its entire distributional
Hessian: integrating by parts on the complement of a radius-epsilon
ball leaves a boundary term bounded by a constant times epsilon.
Thus there is no Hessian atom at the origin, and the matrix has rank
one almost everywhere. With rho=U_yy and b=y/t for t!=0,

    U_ty=-rho b,        U_tt=rho b^2.

All three quantities are locally integrable in spacetime. The origin
is the only nondifferentiability point of U.

For H=U_t, use exactly MAR/HHE's positive hinge current

    C=((H_y)_+, -H_t 1_{H_y>0}).

Writing z=r(cos theta,sin theta), one obtains the purely radial field

    C(z)=g(theta) e_r/r,
    g(theta)=-a sin theta 1_{sin theta cos theta<0}.       (MCB1.1)

The two active angular sectors are (pi/2,pi) and (3pi/2,2pi).
In particular C is locally L1. Its divergence is zero away from the
origin, including across the four sector rays: the field is radial,
so it has no normal flux across those rays. For a smooth compactly
supported test phi, polar integration gives

    -integral C dot grad phi dz
      = integral g(theta) phi(0) dtheta = 0,             (MCB1.2)

because the integrals of g on the two active sectors are -a and +a.
Consequently div C=0 on the entire plane, a finite nonnegative measure.

## MCB2. Its canonical Minty current has a signed boundary

The resolvent and complementary map are explicit:

    G(s)=(1-a/|s|)_+ s,
    P(s)=s-G(s)=s                    if |s|<=a,
                 a s/|s|           if |s|>a.

The open disk E={|s|<a} is collapsed by G to the origin, and DP=Id
there. On R={|s|>a}, DP=(a/|s|)(Id-e_r tensor e_r), a rank-one matrix.
These are precisely the two alternatives in MAR2. Set Htilde=P_1 and
form the canonical current from MAR3. Direct differentiation yields

    Ctilde(s)=0                         if |s|<a,
                g(theta)e_r/|s|        if |s|>a.          (MCB2.1)

There is no interior or ray divergence. The inner circle contributes

    div Ctilde = -sin theta 1_{sin theta cos theta<0}
                         H1 restricted to {|s|=a}.      (MCB2.2)

For clarity about its sign, integration of (MCB2.1) against -grad phi
is integral g(theta) phi(a e_r)dtheta, giving exactly (MCB2.2).
The positive and negative masses are each a, and the total variation
is 2a. Both signs are nonzero. Nevertheless the whole boundary circle
is sent by G to the origin, so

    G_#(div Ctilde)=0=div C.

This is also consistent with the exact current pushforward MAR3.2.
The hidden lifted boundary is on the interface of the collapsed
parameter region; the physical source does not detect it.

## MCB3. Consequence and precise limitations

Even for a convex W^{2,1} potential with rank-one Hessian and the exact
hinge sign selection, the implication

    div C>=0  implies  div Ctilde>=0

is false. Hence a normal-current lifting proof cannot obtain an
uncontrolled-boundary estimate merely by declaring the lifted source
positive. Cancellation above a physical null set is real, not only
a possible formal defect.

This example has a perfectly finite lifted boundary and therefore
neither disproves MAR4's finite-Radon claim nor disproves its proposed
regular-part identity on R. Its physical source is zero; it cannot
meet the positive annular source required by an actual stable law.
At t=0 the corresponding free pressureless density focuses to an
atom, another feature excluded by the actual stable projection bounds.
No claim about a full actual-law counterexample is made.

The remaining MAR4 task is still to control the total lifted boundary
(or establish its regular part) despite signed cancellation over the
collapsed set. Any argument doing this must use more than physical
boundary positivity and the MAR matrix/current identities.
